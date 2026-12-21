"""The arm of Replan the pieces that did not deliver: which pieces failed is read from the results, and the Planner plans those again. Standard library plus the hub and ``esoi``."""
from typing import Any, List, Mapping, Optional, Sequence

from esoi import Lazy, implementation

from hubofhubs.intelligence.mind.planner.interface import Planning


def failed_pieces(results: Sequence[Mapping[str, Any]]) -> List[Mapping[str, Any]]:
    """The results of pieces that did not deliver: refused, failed, or a worker that said it did not meet its sub-goal."""
    return [r for r in results if r.get("refused") or r.get("error") or r.get("met") is False]


@implementation("replan-the-pieces-that-did-not-deliver", "plan_again_what_failed")
class PlanAgainWhatFailed:
    """Names the pieces of the last attempt that did not deliver (a failed result, or a piece short of its own target) with why, and has the Planner plan them again; a piece that met its
    sub-goal is not planned again."""
    REQUIRES = ()     # the seat it is handed

    def __init__(self, planner: Lazy[Planning]):
        self.planner = planner

    def replan(self, request: str, results: Sequence[Mapping[str, Any]] = (), short: Sequence[Mapping[str, Any]] = (), reason: str = "", context: Optional[Mapping[str, Any]] = None,
               target: Optional[Mapping[str, Any]] = None, guidance: Optional[Mapping[str, Any]] = None) -> Sequence[Mapping[str, Any]]:
        unmet = {"failed_pieces": [str(r.get("piece", "")) for r in failed_pieces(results)] + [str(p.get("piece", "")) for p in short], "reason": reason}
        return self.planner.plan(request, context=context, target=target, guidance=guidance, unmet=unmet)

    def plan(self, request: str, context: Optional[Mapping[str, Any]] = None, target: Optional[Mapping[str, Any]] = None, guidance: Optional[Mapping[str, Any]] = None,
             unmet: Optional[Mapping[str, Any]] = None) -> Sequence[Mapping[str, Any]]:
        return self.planner.plan(request, context=context, target=target, guidance=guidance, unmet=unmet)
