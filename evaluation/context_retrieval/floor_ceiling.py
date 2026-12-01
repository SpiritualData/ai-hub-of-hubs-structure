"""The most any silence floor could gain on the scored cases, read before a floor arm is built (stage 1 of the seat's cascade, free, no model call).

A silence floor returns nothing when a request's best score is under it. On the cases of one world (one corpus), the best possible floor is the
one that silences the most requests that need nothing less the answerable requests it silences; its net is the ceiling of every floor that
reads that score, however the floor is learned. A ceiling of 0 means no floor on that score can add a pass there, so no arm of that kind is
worth building or measuring. Memory cases are one corpus each, so their scores are also read relative to their own corpus (the best score over
the mean of the corpus's ten best units), which is what a floor learned per corpus can at most follow.

    PYTHONPATH=.:evaluation:../evolvable-structure/implementations/python ESOI_OFFLINE=1 python3 evaluation/context_retrieval/floor_ceiling.py [case kind ...]
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from context_retrieval.score import KINDS, load_cases, needs_nothing, world_for  # noqa: E402
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare  # noqa: E402

TOP = 10      # units whose mean a memory case's best score is read against (the shown budget holds about this many full units)


def ceiling(points: Iterable[Tuple[float, bool]]) -> Dict[str, float]:
    """``points`` are (score, needs nothing). Returns the best floor's net (needs-nothing silenced less answerable silenced), how many of each it
    silences, and the floor (the lowest score kept); a net of 0 with floor 0.0 means no floor gains anything."""
    ordered = sorted(points, key=lambda p: p[0])
    best = dict(net=0, silenced_nothing=0, silenced_answerable=0, floor=0.0)
    nothing = answerable = 0
    for i, (score, empty) in enumerate(ordered):
        nothing += empty
        answerable += not empty
        if i + 1 < len(ordered) and ordered[i + 1][0] == score:
            continue
        if nothing - answerable > best["net"]:
            above = ordered[i + 1][0] if i + 1 < len(ordered) else score + 1.0
            best = dict(net=nothing - answerable, silenced_nothing=nothing, silenced_answerable=answerable, floor=above)
    return best


def learned_net(rows: Sequence[Tuple[float, float, bool, float]]) -> Tuple[int, int]:
    """(needs-nothing silenced, answerable silenced) by the floor the arm learned for each case's own corpus."""
    return sum(1 for r in rows if r[2] and r[0] < r[3]), sum(1 for r in rows if not r[2] and r[0] < r[3])


def scores(cases: Sequence[dict]) -> Dict[str, List[Tuple[float, float, bool, float]]]:
    """Per world (``main``, ``open``, or ``memory`` for all one-user histories), each case's (best score, best over the mean of its corpus's ``TOP`` best units, needs nothing,
    the floor the arm learned for that corpus), read with the seat's
    highest passing arm's ranking (the floor and cap play no part in the best score)."""
    out: Dict[str, List[Tuple[float, float, bool]]] = {}
    arm, prepared = Bm25CappedOutlineFloorPathRare(), None
    for case in cases:
        state = world_for(case)
        if prepared != state["key"]:
            arm.prepare(state["files"], state["history"], state.get("meta"))
            prepared = state["key"]
        positive = [s for _, s in arm.ranking(case["task"]) if s > 0]
        best = positive[0] if positive else 0.0
        top = positive[:TOP]
        relative = best / (sum(top) / len(top)) if top else 0.0
        out.setdefault("memory" if case["kind"] == "memory" else state["key"], []).append((best, relative, needs_nothing(case), getattr(arm, "floor", 0.0)))
    return out


def main(kinds: Sequence[str]) -> None:
    wanted = set(kinds) or set(KINDS)
    for world, rows in scores([c for c in load_cases() if c["kind"] in wanted]).items():
        empty = sum(r[2] for r in rows)
        raw = ceiling((r[0], r[2]) for r in rows)
        rel = ceiling((r[1], r[2]) for r in rows)
        nothing, answerable = learned_net(rows)
        relative = (f"; on best relative to its own corpus net {rel['net']} ({rel['silenced_nothing']}, {rel['silenced_answerable']})"
                    if world == "memory" else "")
        print(f"{world}: {len(rows)} cases, {empty} need nothing; learned floor net {nothing - answerable} ({nothing} silenced that need nothing, "
              f"{answerable} answerable); ceiling on best score net {raw['net']} ({raw['silenced_nothing']}, {raw['silenced_answerable']}){relative}")


if __name__ == "__main__":
    main(sys.argv[1:])
