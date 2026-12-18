"""Which of the solutions Relevant Solutions returned are worth a model pass: those scoring at or above a threshold.

The records index scores every request against some solution, so a turn that is not about any of them still gets a ranked list; a pass on
such a list costs model calls for nothing. The default threshold was fixed from the hub's 62 relevance cases before any chat run was
measured, by one rule: the lowest records-index score at which a returned solution is gold at least half the time. The score is in the records
index's own units and grows with the length of the specification text, so the value is derived data: it is fixed again by the same rule whenever
the records' text has grown or been rewritten (73 on 2026-11-08, with 55 of the 63 gold solutions kept; 88 on 2026-12-14 after the specifications
were rewritten; 10 on 2026-12-17 after the ranking behind the records index changed from ESOI's word ranking, which ESOI dropped, to the hub's banded ranking, whose scores were on another scale; 6 on 2026-12-17 after the hub's banded ranking, with its invented constants, was replaced by the finders of Find an applicable solution (the records index now calls Fused Similarity), whose likelihoods are on yet another scale). A
consumer whose records differ in size may fix its own threshold from its own cases by the same rule (``threshold_from_cases``). Standard library."""
from typing import Any, Iterable, List, Mapping, Sequence, Tuple

DEFAULT_MIN_SCORE = 6.0


def selected(found: Sequence[Mapping[str, Any]], min_score: float = DEFAULT_MIN_SCORE) -> List[Mapping[str, Any]]:
    """The solutions scoring at or above ``min_score``, best first (none means the request concerns no solution enough for a pass)."""
    return [f for f in found if float(f.get("score") or 0.0) >= min_score]


def threshold_from_cases(scored: Iterable[Tuple[float, bool]], precision: float = 0.5) -> float:
    """The rule the default came from: the lowest score at which returned solutions (``(score, was it gold)``) are gold at least
    ``precision`` of the time; infinity when no score reaches it."""
    points = list(scored)
    for cut in sorted({round(s) for s, _ in points}):
        kept = [gold for s, gold in points if s >= cut]
        if kept and sum(kept) / len(kept) >= precision:
            return float(cut)
    return float("inf")
