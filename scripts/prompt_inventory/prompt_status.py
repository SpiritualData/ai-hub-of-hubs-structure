#!/usr/bin/env python3
"""Compute the Status of every prompt row from the ESOI state; never hand typed. Re-run any time (read only on the repositories).

  python3 scripts/prompt_inventory/prompt_status.py            # recompute and rewrite prompts.csv in place
  python3 scripts/prompt_inventory/prompt_status.py --check    # print the counts and what would change, write nothing

Per row, in order:
  0. Before any of these: a repository listed under ``[out_of_scope]`` gives "Out of scope for now"; one under ``[no_model_calls]`` (ESOI, which
     only specifies AI behaviour and may not call a model) gives "Move to AHOHS", or "Stays in ESOI (specification)" for a file listed in
     ``[stays_in_spec]``; a row whose "Used in production" starts with "No" gives "Unused: remove or ignore" (dead code is removed from the repository once its non-use is verified; this inventory only flags it).
     "Yes" and "Unknown" rows continue below.
  1. "Needs solution": no ESOI solution record serves the call site. A solution is found in the row's own repository (and the hub) by
     (a) an implementation whose ``artifacts`` names the row's file or a folder above it, else (b) the one solution of the nearest folder
     above the file that holds a ``solutions.csv``, else (c) the slug of the row's "Solution name" equal to a solution id, else (d) the
     id typed in the row's "Solution id" cell (the only curated input; "Solution match" says which rule matched).
  2. "Needs solution integration": a solution exists but the call site does not use the shared AHOHS prompt path (the hub's Solution Prompts core:
     the row's prompt is a solution row of a ``solutions.csv``, or the file that holds the template forms prompts through the core), or ``shared_path_ready`` in
     inventory.toml is still false (the path is not declared ready, so no row can be better than this).
  3. "Needs baseline and instruction accounting": integrated, but "Baseline captured" is not Yes or "Instruction accounting" is not Complete
     (read from the files the prompt-migration tool writes, see ``baselines_csv`` and ``instruction_accounting_csv`` in inventory.toml); no row reaches a tier before both.
  4. "Needs Tier N": the next tier ``esoi next <solution> --json`` reports for the solution's chain (the highest tier not yet passed);
     "Tiers passed" when every milestone's tier has passed.
Also fills: Measures of success, Problems and Ideals (one-liners: their names) from the matched solution (blank until one exists), Metric formula (the matched solution's authoritative metric formula), Average tokens (only from call logs listed in
inventory.toml, matched by spec id; blank otherwise), Shared prompt path (yes/no).
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import subprocess
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory_lib as lib  # noqa: E402

# The shared path is the hub's Solution Prompts core: a prompt formed from its solution's record (``run_prompt``, ``render`` of solution_prompts, ``brief_text``).
# A consumer's own spec registry (PromptSpec, PromptRegistry) is the path being migrated away from, so it does not count.
SHARED_PATH = re.compile(r"hubofhubs\.world\.model_plumbing\.solution_prompts|\bbrief_text\(")
SKIP_DIRS = {".git", "node_modules", "__pycache__", "venv", ".venv", "dist", "build", "_archive", "Downloads"}


def one_liners(config: dict, owner: str, ids: str, kind: str) -> str:
    """The names of the problems or ideals a solution lists (``kind`` is ``problems`` or ``ideals``), one per line, from the records of its repository."""
    wanted = [i.strip() for i in ids.split(";") if i.strip()]
    key = "problem_id" if kind == "problems" else "ideal_id"
    names = {}
    for rel in record_folders(str(lib.repo_root(config, owner))):
        base = lib.repo_root(config, owner) / rel
        for row in read_csv(base / f"{kind}.csv"):
            names.setdefault(row.get(key, ""), row.get("name", ""))
    return "\n".join(names[i] for i in wanted if names.get(i))


def read_csv(path: Path) -> List[Dict[str, str]]:
    try:
        with path.open(newline="", encoding="utf-8") as fh:
            return list(csv.DictReader(fh))
    except OSError:
        return []


@lru_cache(maxsize=None)
def record_folders(root: str) -> Dict[str, Dict[str, list]]:
    """``{folder (relative): {"solutions": [...], "implementations": [...], "metrics": [...]}}`` for every folder of ESOI records in a repository."""
    base, out = Path(root), {}
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        if "solutions.csv" in filenames:
            rel = str(Path(dirpath).relative_to(base))
            out[rel] = {name: read_csv(Path(dirpath) / f"{name}.csv") for name in ("solutions", "implementations", "metrics")}
    return out


def match_solution(config: dict, row: Dict[str, str]) -> Tuple[str, str, str]:
    """``(repo, solution id, rule)`` of the solution serving a row, or ``("", "", "")``."""
    repo, file = row["Repository"], lib.parse_location(row["File and line"])[0]
    for owner in dict.fromkeys([repo, "ai-hub-of-hubs-structure"]):
        root = str(lib.repo_root(config, owner))
        folders = record_folders(root)
        explicit = row.get("Solution id", "").strip()
        if explicit:
            for rel, data in folders.items():
                if any(s.get("solution_id") == explicit for s in data["solutions"]):
                    return owner, explicit, "typed"
        if owner != repo:
            continue
        for rel, data in sorted(folders.items(), key=lambda kv: -len(kv[0])):
            for impl in data["implementations"]:
                for artifact in (a.strip() for a in re.split(r"[;,\s]+", impl.get("artifacts", "")) if a.strip()):
                    if file == artifact or file.startswith(artifact.rstrip("/") + "/"):
                        return owner, impl.get("solution_id", ""), "artifact"
        parent = Path(file).parent
        while True:
            key = "." if str(parent) in ("", ".") else str(parent)
            if key in folders and len(folders[key]["solutions"]) == 1:
                return owner, folders[key]["solutions"][0].get("solution_id", ""), "folder"
            if key == ".":
                break
            parent = parent.parent
    name = lib.slug(row.get("Solution name", ""))
    for owner in dict.fromkeys([repo, "ai-hub-of-hubs-structure"]):
        for rel, data in record_folders(str(lib.repo_root(config, owner))).items():
            if any(s.get("solution_id") == name for s in data["solutions"]):
                return owner, name, "name"
    return "", "", ""


def solution_record(config: dict, owner: str, solution_id: str) -> Tuple[Dict[str, str], List[Dict[str, str]]]:
    for data in record_folders(str(lib.repo_root(config, owner))).values():
        for s in data["solutions"]:
            if s.get("solution_id") == solution_id:
                return s, data["metrics"]
    return {}, []


@lru_cache(maxsize=None)
def next_tier(esoi_path: str, root: str, solution_id: str) -> str:
    """The tier ``esoi next`` reports as not yet passed for a solution, following its chain into sub-intents; "" when none is reported, "?" on error."""
    env = dict(os.environ, PYTHONPATH=str((Path(root) / esoi_path).resolve()), ESOI_OFFLINE="1")
    try:
        done = subprocess.run([sys.executable, "-m", "esoi", "next", solution_id, "--json"], cwd=root, env=env, capture_output=True, text=True, timeout=300)
        data = json.loads(done.stdout)
    except (subprocess.SubprocessError, ValueError, OSError):
        return "?"
    deepest = ""
    def visit(node):
        nonlocal deepest
        if isinstance(node, dict):
            act = node.get("act") if isinstance(node.get("act"), dict) else None
            if act and act.get("tier"):
                deepest = str(act["tier"])
            for key in ("milestone", "entry"):
                if isinstance(node.get(key), dict):
                    visit(node[key])
            for child in node.get("down") or []:
                visit(child)
    visit(data)
    return deepest


def uses_shared_path(config: dict, row: Dict[str, str]) -> bool:
    """A row is on the shared path when its prompt is a recorded solution (its file is a records file, solutions.csv) or its file forms prompts through the core."""
    file = lib.parse_location(row["File and line"])[0]
    if file.endswith("solutions.csv"):
        return True
    try:
        text = (lib.repo_root(config, row["Repository"]) / file).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    return bool(SHARED_PATH.search(text))


def average_tokens(config: dict) -> Dict[str, str]:
    """``{spec id: mean tokens_in + tokens_out per call}`` from the call logs listed in the configuration (blank when none)."""
    total: Dict[str, List[int]] = {}
    for log in config.get("call_logs", []):
        path = (lib.HUB_ROOT / log).resolve()
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                rec = json.loads(line)
            except ValueError:
                continue
            tokens = (rec.get("tokens_in") or 0) + (rec.get("tokens_out") or 0)
            if rec.get("spec_id") and tokens:
                total.setdefault(rec["spec_id"], []).append(tokens)
    return {k: str(round(sum(v) / len(v))) for k, v in total.items()}


def migration_state(config: dict):
    """``({call site id: "Yes, date, case set"}, {call site id: "Complete" | "Incomplete"})`` from the files the prompt-migration tool writes (empty until they exist)."""
    def table(key: str):
        path = (lib.HUB_ROOT / config.get(key, "")).resolve() if config.get(key) else None
        return {r.get("call_site_id", ""): r for r in read_csv(path)} if path else {}
    return table("baselines_csv"), table("instruction_accounting_csv")


def compute(rows: List[Dict[str, str]], config: dict) -> List[Dict[str, str]]:
    tokens = average_tokens(config)
    baselines, accounting = migration_state(config)
    ready = bool(config.get("shared_path_ready"))
    out_of_scope, no_calls, stays = config.get("out_of_scope", {}), config.get("no_model_calls", {}), config.get("stays_in_spec", {})
    for row in rows:
        file = lib.parse_location(row["File and line"])[0]
        base = baselines.get(row["Call site id"])
        row["Baseline captured"] = f"Yes, {base.get('date', '')}, {base.get('case_set', '')}" if base else "No"
        row["Instruction accounting"] = (accounting.get(row["Call site id"]) or {}).get("status", "") or "Not started"
        if row["Repository"] in out_of_scope:
            row["Status"] = "Out of scope for now"
            continue
        if row["Repository"] in no_calls:
            kept = any(f"{row['Repository']}:{file}" == k for k in stays)
            row["Status"] = "Stays in ESOI (specification)" if kept else "Move to AHOHS"
            continue
        if row.get("Used in production", "").startswith("No"):
            row["Status"] = "Unused: remove or ignore"
            continue
        owner, solution_id, rule = match_solution(config, row)
        row["Solution id"], row["Solution match"] = solution_id, rule
        shared = uses_shared_path(config, row)
        row["Shared prompt path"] = "yes" if shared else "no"
        symbol = row["Call site id"].rpartition("::")[2]
        row["Average tokens"] = tokens.get(symbol, "")
        if not solution_id:
            row["Status"], row["Metric formula"] = "Needs solution", ""
            for cell in ("Measures of success", "Problems (one-liners)", "Ideals (one-liners)"):
                row[cell] = ""
            continue
        solution, metrics = solution_record(config, owner, solution_id)
        if rule != "typed" and solution.get("name") and not row.get("Solution name"):
            row["Solution name"] = solution["name"]
        wanted = solution.get("authoritative_metric_id") or (solution.get("metric_ids") or "").split(";")[0].strip()
        metric = next((m for m in metrics if m.get("metric_id") == wanted), None) or (metrics[0] if metrics else {})
        row["Metric formula"] = metric.get("formula", "")
        row["Measures of success"] = solution.get("measures_of_success", "")
        row["Problems (one-liners)"] = one_liners(config, owner, solution.get("problem_ids", ""), "problems")
        row["Ideals (one-liners)"] = one_liners(config, owner, solution.get("ideal_ids", ""), "ideals")
        if not (shared and ready):
            row["Status"] = "Needs solution integration"
            continue
        if not (base and row["Instruction accounting"] == "Complete"):   # no Tier 1 without a captured baseline and a complete instruction accounting
            row["Status"] = "Needs baseline and instruction accounting"
            continue
        tier = next_tier(config["esoi_python_path"], str(lib.repo_root(config, owner)), solution_id)
        row["Status"] = "Tiers passed" if not tier else f"Needs Tier {tier}"
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="print the counts, write nothing")
    args = parser.parse_args()
    config = lib.load_config()
    rows = lib.read_rows()
    before = {r["Call site id"]: r["Status"] for r in rows}
    rows = compute(rows, config)
    changed = sum(1 for r in rows if before.get(r["Call site id"]) != r["Status"])
    for status, n in sorted(Counter(r["Status"] for r in rows).items(), key=lambda kv: -kv[1]):
        print(f"{n:5d}  {status}")
    print(f"{len(rows)} rows, {changed} status changed" + ("" if args.check else ", prompts.csv rewritten"))
    if not args.check:
        lib.write_rows(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
