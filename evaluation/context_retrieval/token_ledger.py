"""Where the shown tokens of passing cases go, read before a token arm is built (stage 1 of the seat's cascade for the token lever, free, no model call).

An arm shows full units (the cap's pick) and, in the room left, outlines of code units. On every case that needs context and passes, this check
splits the shown tokens by form (full or outline) and by label of the unit's file (needed, helpful, irrelevant), per case kind. Tokens on an
irrelevant file never add recall, so their share is the most a token cut can save without losing a pass; tokens in a form that holds almost
nothing (a small share) mark a lever not worth building.

    PYTHONPATH=.:evaluation:../evolvable-structure/implementations/python ESOI_OFFLINE=1 python3 evaluation/context_retrieval/token_ledger.py [case kind ...]
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path
from typing import Dict, Iterable, Mapping, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from context_retrieval import mix  # noqa: E402
from context_retrieval.score import labels, load_cases, needs_nothing, place, request_of, utility, world_for  # noqa: E402
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare  # noqa: E402


def ledger(shown: Iterable[Tuple[str, str, str, int]]) -> Dict[str, object]:
    """``shown`` are (kind, form, label, tokens) of the hits of passing cases. Returns the tokens per (form, label), per (kind, form, label), the
    total, and the share a cut of every irrelevant full unit could save (the token lever's ceiling, passes unchanged)."""
    by, per_kind, total = Counter(), Counter(), 0
    for kind, form, label, tokens in shown:
        by[(form, label)] += tokens
        per_kind[(kind, form, label)] += tokens
        total += tokens
    return dict(by=dict(by), per_kind=dict(per_kind), total=total,
                outline_share=sum(v for (form, _), v in by.items() if form == "outline") / total if total else 0.0,
                irrelevant_full_share=by.get(("full", "irrelevant"), 0) / total if total else 0.0)


def label_of(file: str, needed: set, helpful: set) -> str:
    return "needed" if file in needed else "helpful" if file in helpful else "irrelevant"


def main(kinds: Sequence[str] = ()) -> None:
    arm, current, rows, passed = Bm25CappedOutlineFloorPathRare(), None, [], Counter()
    for case in load_cases():
        if kinds and case["kind"] not in kinds:
            continue
        state = world_for(case)
        if current != state["key"]:
            arm.prepare(state["files"], state["history"], state["meta"])
            current = state["key"]
        hits = arm.retrieve(case["task"], budget_tokens=mix.BUDGET_TOKENS, request=request_of(case))
        shown = [dict(file=h.file, tokens=h.tokens, id=h.id, text=h.text) for h in hits]
        value, _ = utility(case, shown, state["links"])
        if needs_nothing(case) or not value > place(case["id"]):
            continue
        passed[case["kind"]] += 1
        needed, helpful = labels(case, state["links"])
        units: Mapping[str, object] = {unit.id: unit for unit in arm.corpus.units}
        rows += [(case["kind"], "full" if units[h.id].text == h.text else "outline", label_of(h.file, needed, helpful), h.tokens) for h in hits]
    out = ledger(rows)
    count = sum(passed.values())
    print(f"passing cases that need context: {count} {dict(passed)}")
    print(f"shown tokens {out['total']}, {out['total'] / max(count, 1):.0f} per passing case; outline share {out['outline_share']:.3f}; "
          f"irrelevant full share {out['irrelevant_full_share']:.3f} (the most a cut could save with passes unchanged)")
    for key, value in sorted(out["by"].items()):
        print("  " + " ".join(key), value)
    for key, value in sorted(out["per_kind"].items()):
        print("    " + " ".join(key), value)


if __name__ == "__main__":
    main(sys.argv[1:])
