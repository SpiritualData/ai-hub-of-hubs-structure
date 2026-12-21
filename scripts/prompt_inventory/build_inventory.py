#!/usr/bin/env python3
"""Merge scanner output (JSON lines, one object per prompt found) into prompts.csv, re-reading each template and its variables from the code.

  python3 scripts/prompt_inventory/build_inventory.py SCAN.jsonl [SCAN2.jsonl ...]   # add or refresh rows, then run prompt_status.py
  python3 scripts/prompt_inventory/build_inventory.py --refresh                      # re-read templates, variables and line ranges for the rows already there

A scan row holds: repo, file, line_start, line_end, symbol, kind, purpose, approach, solution_name, model_tier. The row key is the Call site id
(repo:file::symbol). A row already in the CSV keeps its curated cells (Purpose, Approach, Solution name, Model tier, Solution id) and gets fresh
Prompt template, Variables and File and line; a scan row whose file or lines do not exist is rejected and listed. Duplicates (the same
repo, file and line range, or the same key) are merged to one. Status is never set here: run prompt_status.py after.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory_lib as lib  # noqa: E402
import prompt_status  # noqa: E402

CELL_LIMIT = 49000   # Google Sheets holds 50000 characters in a cell


def row_from_scan(config: dict, scan: dict) -> tuple[dict, str]:
    repo, file = scan["repo"], scan["file"]
    if f"{repo}:{file}" in config.get("exclude_files", []):
        return {}, ""
    root = lib.repo_root(config, repo)
    path = root / file
    if not path.is_file():
        return {}, f"missing file {repo}:{file}"
    count = len(path.read_text(encoding="utf-8", errors="replace").splitlines())
    start, end = int(scan["line_start"]), int(scan["line_end"])
    if not (1 <= start <= end <= count):
        return {}, f"bad lines {repo}:{file}:{start}-{end} (file has {count})"
    template, _ = lib.extract_template(root, file, start, end)
    if not template.strip():
        return {}, f"empty template {repo}:{file}:{start}-{end}"
    return {
        "Repository": repo,
        "Solution name": scan.get("solution_name", ""),
        "Purpose": scan.get("purpose", ""),
        "Approach": scan.get("approach", ""),
        "Prompt template": template,
        "Variables": ", ".join(lib.extract_variables(template)),
        "Data sources": lib.data_sources(root, file, start, end, lib.extract_variables(template)),
        "Model tier": scan.get("model_tier", ""),
        "File and line": f"{file}:{start}-{end}",
        "Call site id": lib.call_site_id(repo, file, scan["symbol"]),
        "Kind": scan.get("kind", ""),
    }, ""


def refresh_row(config: dict, row: dict) -> str:
    file, start, end = lib.parse_location(row["File and line"])
    root = lib.repo_root(config, row["Repository"])
    if not (root / file).is_file():
        return "file gone"
    template, _ = lib.extract_template(root, file, start, end)
    row["Prompt template"] = template
    row["Variables"] = ", ".join(lib.extract_variables(template))
    row["Data sources"] = lib.data_sources(root, file, start, end, lib.extract_variables(template))
    return ""


def clip(row: dict) -> None:
    text = row["Prompt template"]
    if len(text) > CELL_LIMIT:
        row["Prompt template"] = text[:CELL_LIMIT] + f"\n[cell limit of the sheet reached; the full text is at {row['File and line']}]"


def main(argv: list[str]) -> int:
    config = lib.load_config()
    rows = {r["Call site id"]: r for r in lib.read_rows()}
    rejected, merged = [], 0
    if argv == ["--refresh"]:
        for row in rows.values():
            problem = refresh_row(config, row)
            if problem:
                rejected.append(f"{row['Call site id']}: {problem}")
    else:
        seen_ranges = {(r["Repository"], r["File and line"]): k for k, r in rows.items()}
        for name in argv:
            for line in Path(name).read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                try:
                    scan = json.loads(line)
                    new, problem = row_from_scan(config, scan)
                except (ValueError, KeyError) as err:
                    rejected.append(f"{name}: unreadable line ({err})")
                    continue
                if problem:
                    rejected.append(problem)
                    continue
                if not new:
                    continue
                key = new["Call site id"]
                same_range = seen_ranges.get((new["Repository"], new["File and line"]))
                if same_range and same_range != key:
                    merged += 1
                    continue
                if key in rows:
                    merged += 1
                    old = rows[key]
                    for cell in ("Prompt template", "Variables", "Data sources", "File and line", "Kind"):
                        old[cell] = new[cell]
                    for cell in ("Purpose", "Approach", "Solution name", "Model tier"):
                        old[cell] = old.get(cell) or new[cell]
                else:
                    rows[key] = new
                    seen_ranges[(new["Repository"], new["File and line"])] = key
    for row in rows.values():
        clip(row)
    ordered = sorted(rows.values(), key=lambda r: (r["Repository"], r["File and line"].rpartition(":")[0], int(r["File and line"].rpartition(":")[2].split("-")[0])))
    for row in ordered:
        row.setdefault("Status", "")
    lib.write_rows(ordered)
    print(f"{len(ordered)} rows in prompts.csv ({merged} duplicates merged, {len(rejected)} rejected)")
    for item in rejected[:200]:
        print("  rejected:", item)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
