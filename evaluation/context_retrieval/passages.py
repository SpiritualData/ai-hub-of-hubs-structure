"""Passage check for the context retriever: does an arm show the PART of a needed file the change touched, or only some slice of it?

The retrieval metric labels whole files, so an arm that shows one unit of many files can score a file as found while the unit shown is not the
part the request needs. This check closes that gap on the cases that carry a commit (``topic``, ``topic_open``, ``grouping``): the lines the
commit added to each needed file are its passage. A needed file is *judged* when at least one of those lines (stripped, at least ``MIN_CHARS``
long) is still in the file the arm indexes; it is *passage shown* when a unit the arm returned of that file holds one of them, and *slice only*
when the arm returned units of the file but none holds one. Free: git and the arm's own index, no model call.

    python -m context_retrieval.passages bm25_body_silent bm25_body_silent_capped      (from the hub's evaluation folder)

Prints, per arm, passage recall (passage-shown files over judged files, averaged per case) and the share of shown judged files that were slice only.
"""
from __future__ import annotations

import importlib
import json
import statistics
import subprocess
import sys
from functools import lru_cache
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cards_from_files import corpus as pinned  # noqa: E402
from context_retrieval import mix, open_code, score  # noqa: E402

MIN_CHARS = 12          # shorter added lines (a bracket, "return None", a blank) occur everywhere and prove nothing
KINDS = ("topic", "topic_open", "grouping")


def added_lines(diff: str) -> Set[str]:
    """The stripped added lines of a ``git show -U0`` diff that are long enough to identify a passage."""
    return {line[1:].strip() for line in diff.splitlines()
            if line.startswith("+") and not line.startswith("+++") and len(line[1:].strip()) >= MIN_CHARS}


@lru_cache(maxsize=None)
def repo_of(world: str, name: str) -> Path:
    """The git checkout a case's commit is read from: the consumer runner for the main corpus, the pinned public repository for open code."""
    if world == "main":
        return pinned.qar_repo(pinned.read_pin(), pinned.cache_root())
    return open_code.checkout(name, open_code.read_pin())


def passage(case: dict, file: str, repo: Path) -> Set[str]:
    """The added lines of ``file`` in the case's commit (the repository-relative path is the corpus path, less the repository prefix of open code)."""
    path = file.split("/", 1)[1] if case["kind"] in ("topic_open", "grouping") else file
    done = subprocess.run(["git", "-C", str(repo), "show", "-U0", "--format=", case["commit"], "--", path], capture_output=True)
    return added_lines(done.stdout.decode("utf-8", errors="replace")) if done.returncode == 0 else set()


def judge(case: dict, hits: Iterable, units_text: Dict[str, str], files: Dict[str, str], repo: Path) -> Optional[dict]:
    """Per case: judged files, passage-shown files and slice-only files. None when no needed file can be judged."""
    shown: Dict[str, List[str]] = {}
    for hit in hits:
        shown.setdefault(hit.file, []).append(units_text.get(hit.id, ""))
    judged = found = slice_only = 0
    for file in case["needed"]:
        text = files.get(file, "")
        lines = {line for line in passage(case, file, repo) if line in text}
        if not lines:
            continue
        judged += 1
        if file in shown:
            if any(line in unit for unit in shown[file] for line in lines):
                found += 1
            else:
                slice_only += 1
    return dict(judged=judged, found=found, slice_only=slice_only) if judged else None


def run(arm_name: str, cases: List[dict]) -> dict:
    module = importlib.import_module(f"context_retrieval.impls.{arm_name}")
    arm_class = next(v for v in vars(module).values() if isinstance(v, type) and hasattr(v, "retrieve") and v.__module__ != module.__name__)
    arm, current, rows = arm_class(), None, []
    for case in cases:
        state = score.world_for(case)
        if current != state["key"]:
            arm.prepare(state["files"], state["history"], state["meta"])
            current = state["key"]
            units_text = {u.id: u.text for u in arm.corpus.units}
        hits = arm.retrieve(case["task"], budget_tokens=mix.BUDGET_TOKENS, request=score.request_of(case))
        repo = repo_of(state["key"], case.get("repo", ""))
        row = judge(case, hits, units_text, state["files"], repo)
        if row:
            rows.append(dict(row, id=case["id"]))
    recall = statistics.mean(r["found"] / r["judged"] for r in rows) if rows else 0.0
    shown = sum(r["found"] + r["slice_only"] for r in rows)
    return dict(arm=arm_name, cases=len(rows), judged_files=sum(r["judged"] for r in rows), passage_recall=round(recall, 4),
                passage_files=sum(r["found"] for r in rows), slice_only_files=sum(r["slice_only"] for r in rows),
                slice_only_share=round(sum(r["slice_only"] for r in rows) / shown, 4) if shown else 0.0, rows=rows)


def main(argv: List[str]) -> None:
    cases = [c for c in score.load_cases() if c["kind"] in KINDS and c.get("commit")]
    results = [run(name, cases) for name in argv]
    for r in results:
        print(json.dumps({k: v for k, v in r.items() if k != "rows"}))
    if len(results) == 2:
        a = {r["id"]: r for r in results[0]["rows"]}
        b = {r["id"]: r for r in results[1]["rows"]}
        gained = sum(b[i]["found"] > a[i]["found"] for i in a if i in b)
        lost = sum(b[i]["found"] < a[i]["found"] for i in a if i in b)
        print(json.dumps(dict(second_vs_first=dict(cases_gained=gained, cases_lost=lost))))


if __name__ == "__main__":
    main(sys.argv[1:])
