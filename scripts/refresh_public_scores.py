#!/usr/bin/env python3
"""Refresh the Artificial Analysis rows of ``hubofhubs/registry/tier_public_scores.csv`` from the public model pages, with no model call.

Each model page carries every effort level of the model (and of the models it is compared with) as data, with the vendor's default effort.
A row is replaced only when the page holds that model and effort on the current index; a model the pages do not hold keeps its old row, which
the tier metric stops using once it is past its freshness. Rows of other sources are never touched.

    python3 scripts/refresh_public_scores.py                      # fetch and write, for every model in tier_arms.csv
    python3 scripts/refresh_public_scores.py --pages DIR --dry    # read saved pages, print what would change
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import urllib.request
from datetime import date
from pathlib import Path
from typing import Any, Dict, List, Mapping, Sequence, Tuple

DATA = Path(__file__).resolve().parents[1] / "hubofhubs" / "registry"
SOURCE = "artificial_analysis"
PAGE = "https://artificialanalysis.ai/models/{slug}"
EFFORT_DOCS = {"anthropic": "https://platform.claude.com/docs/en/build-with-claude/effort"}
Key = Tuple[str, str]


def slug(model: str) -> str:
    return model.replace(".", "-")


def page_models(html: str) -> Dict[Key, Mapping[str, Any]]:
    """``{(model slug, effort): entry}`` for every scored entry a page embeds. A model with no index on the current version is left out."""
    text = html.replace('\\\\"', "\x00").replace('\\"', '"')
    decoder, out = json.JSONDecoder(), {}
    for match in re.finditer(r'"initialModels":\[', text):
        try:
            entries, _ = decoder.raw_decode(text[match.end() - 1:])
        except ValueError:
            continue
        for entry in entries:
            release, effort = entry.get("release") or {}, entry.get("effort") or {}
            if release.get("slug") and effort.get("slug") and entry.get("intelligenceIndex") is not None:
                out[(release["slug"], effort["slug"])] = entry
    return out


def _at(entry: Mapping[str, Any], *path: str) -> Any:
    value: Any = entry
    for name in path:
        value = value.get(name) if isinstance(value, Mapping) else None
    return value


def _rounded(value: Any, places: int) -> str:
    if not isinstance(value, (int, float)):
        return ""
    return f"{round(float(value), places):.{places}f}".rstrip("0").rstrip(".") if places else str(int(round(value)))


def numbers(entry: Mapping[str, Any]) -> Dict[str, str]:
    """The table's number columns read from one page entry; a number the page does not give is blank."""
    invented = entry.get("omniscienceHallucinationRate")
    columns = [("intelligence_index", entry.get("intelligenceIndex"), 1), ("aa_briefcase", _at(entry, "briefcaseBreakdown", "overall", "elo"), 2),
               ("automationbench_aa", entry.get("automationbenchPartialScore"), 3), ("frontiercode_2", entry.get("frontiercode20"), 3),
               ("terminal_bench_4", entry.get("terminalBench41"), 3), ("critpt_v2_hard", entry.get("critptAgenticHard"), 3),
               ("terminal_bench_science", entry.get("terminalBenchScience"), 3), ("omniscience_accuracy", entry.get("omniscienceAccuracy"), 3),
               ("omniscience_non_hallucination", None if invented is None else 1 - invented, 3), ("hle_diamond", entry.get("hleDiamond"), 3),
               ("gdpval_aa", entry.get("gdpval"), 2), ("cost_per_task_usd", _at(entry, "intelligenceIndexCostPerTask", "cost", "total"), 2),
               ("time_per_task_s", entry.get("intelligenceIndexTimePerTask"), 0), ("output_speed_tps", _at(entry, "headline", "outputSpeed"), 0),
               ("time_to_first_answer_token_s", _at(entry, "headline", "timeToFirstAnswerToken"), 1),
               ("list_input_per_mtok", entry.get("price1mInputTokens"), 4), ("list_output_per_mtok", entry.get("price1mOutputTokens"), 4)]
    return {name: _rounded(value, places) for name, value, places in columns}


def merge(rows: Sequence[Mapping[str, str]], arms: Sequence[Key], found: Mapping[Key, Mapping[str, Any]], today: str) -> Tuple[List[Dict[str, str]], List[str]]:
    """``(new rows, names of the refreshed rows)``: each arm's found efforts replace its rows in place, new ones follow the last row of the model."""
    out = [dict(r) for r in rows]
    changed: List[str] = []
    for provider, model in arms:
        for effort in ("low", "medium", "high", "xhigh", "max"):
            entry = found.get((slug(model), effort))
            if entry is None:
                continue
            old = next((r for r in out if (r["provider"], r["model"], r["effort"], r["source"]) == (provider, model, effort, SOURCE)), None)
            default = _at(entry, "release", "defaultEffort", "slug") == effort
            url = PAGE.format(slug=slug(model))
            row = dict(old or {c: "" for c in rows[0]}, provider=provider, model=model, effort=effort, source=SOURCE, **numbers(entry),
                       is_default="yes" if default else "", default_source=(EFFORT_DOCS.get(provider) or url) if default else "",
                       source_url=url, source_date=today, checked_on=today)
            if old is not None:
                out[out.index(old)] = row
            else:
                last = max((i for i, r in enumerate(out) if (r["provider"], r["model"], r["source"]) == (provider, model, SOURCE)), default=len(out) - 1)
                out.insert(last + 1, row)
            changed.append(f"{model}@{effort}")
    return out, changed


def fetch(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "hubofhubs-public-scores"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode("utf-8", "replace")


def main(argv: Sequence[str] = ()) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--pages", help="read *.html model pages from this folder and fetch nothing")
    parser.add_argument("--today", default=date.today().isoformat())
    parser.add_argument("--dry", action="store_true")
    args = parser.parse_args(argv or None)
    arms: List[Key] = []
    with (DATA / "tier_arms.csv").open(newline="", encoding="utf-8") as handle:
        for r in csv.DictReader(handle):
            if (r["provider"], r["model"]) not in arms:
                arms.append((r["provider"], r["model"]))
    found: Dict[Key, Mapping[str, Any]] = {}
    if args.pages:
        for path in sorted(Path(args.pages).glob("*.html")):
            found.update(page_models(path.read_text(encoding="utf-8")))
    else:
        for _, model in arms:
            if any(k[0] == slug(model) for k in found):
                continue
            try:
                found.update(page_models(fetch(PAGE.format(slug=slug(model)))))
            except OSError as error:
                print(f"not fetched: {model}: {error}")
    table = DATA / "tier_public_scores.csv"
    with table.open(newline="", encoding="utf-8") as handle:
        raw = handle.read()
    rows = list(csv.DictReader(raw.splitlines()))
    new, changed = merge(rows, arms, found, args.today)
    missing = [model for _, model in arms if not any(c.startswith(model + "@") for c in changed)]
    print(f"{len(changed)} rows refreshed; no current numbers for: {', '.join(missing) or 'none'}")
    if changed and not args.dry:
        with table.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\r\n" if "\r\n" in raw else "\n")
            writer.writeheader()
            writer.writerows(new)
    return 0 if changed else 1


if __name__ == "__main__":
    raise SystemExit(main())
