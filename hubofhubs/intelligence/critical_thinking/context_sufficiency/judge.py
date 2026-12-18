"""Scored Against a Line: the hub's implementation of Judge whether context is sufficient.

The scoring is the consumer's: for each item of its interface it gives a scorer (a value in, a score from 0 to 100 out, as Quest's Concept AI domains for current state, preferences and
goal do, from categorical answers a model gives and weights fixed in code). This arm turns a score into a verdict and the score into the 0 to 1 number that orders what to ask first.
The line is not a constant here: it is a parameter, fixed from labelled cases by ``line_from_cases`` (the lowest score at which the verdict agrees with the label as often as it can), and
a scorer that states its own verdict (a mapping with ``sufficient``) is believed over a line. With neither a line nor a verdict the arm raises: an invented line would be a guess presented
as a measurement. Standard library only; the model, if any, is inside the consumer's scorer."""
from typing import Any, Callable, Iterable, Mapping, Optional, Tuple

from esoi import implementation

Scorer = Callable[[str], Any]


def line_from_cases(scored: Iterable[Tuple[float, bool]]) -> float:
    """The line the labelled cases support: over ``(score, sufficient as labelled)`` pairs, the lowest score at which calling every case at or above it sufficient agrees with the
    labels on the most cases (``float("inf")`` for no cases). It is read from the cases, so it moves when the scorer or its data does, and is fixed again by the same rule. On cases
    where every score is separable it falls inside the gap, at the lowest score of a sufficient case; the cases that cannot be separated show as the accuracy left over."""
    points = [(float(s), bool(label)) for s, label in scored]
    if not points:
        return float("inf")
    best, line = -1, float("inf")
    for cut in sorted({s for s, _ in points}):
        right = sum((s >= cut) == label for s, label in points)
        if right > best:
            best, line = right, cut
    return line


def agreement(scored: Iterable[Tuple[float, bool]], line: float) -> Tuple[int, int]:
    """``(cases where the verdict at the line equals the label, cases)``."""
    points = [(float(s), bool(label)) for s, label in scored]
    return sum((s >= line) == label for s, label in points), len(points)


def read(result: Any) -> Tuple[float, Optional[bool]]:
    """``(score 0 to 100, the scorer's own verdict or None)`` from what a scorer returned: a number, or a mapping with ``score`` and optionally ``sufficient``."""
    if isinstance(result, Mapping):
        verdict = result.get("sufficient")
        return float(result["score"]), (bool(verdict) if verdict is not None else None)
    return float(result), None


@implementation("judge-whether-context-is-sufficient", "scored_against_a_line")
class ScoredAgainstALine:
    """A scorer for each item name of the interface, and the line a score must reach."""
    REQUIRES = ()     # the model, if any, is inside the consumer's scorers

    def __init__(self, scorers: Mapping[str, Scorer], line: Optional[float] = None) -> None:
        self.scorers, self.line = dict(scorers), line

    def judge(self, item: Mapping[str, Any], value: str) -> Mapping[str, Any]:
        scorer = self.scorers.get(str(item.get("name") or ""))
        if scorer is None:
            return {"sufficient": True, "score": None}
        score, own = read(scorer(value))
        if own is None and self.line is None:
            raise ValueError("no line: fix one from labelled cases with line_from_cases, or use a scorer that states its own verdict")
        return {"sufficient": own if own is not None else score >= float(self.line), "score": max(0.0, min(1.0, score / 100.0))}
