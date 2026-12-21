"""The arm of Gate a piece before it is handed on: the order the Mind used to carry, moved into the solution. Standard library plus the hub and ``esoi``."""
from typing import Any, Collection, Mapping, Optional

from esoi import Lazy, implementation

from hubofhubs.consciousness.judgment_calls.interface import JudgmentCalling
from hubofhubs.intelligence.nervous_system.interface import RiskWatching
from hubofhubs.self.steps import DONE, support, step_action_of
from hubofhubs.self.steps import done

ANSWERED_BY = "write-the-response"      # a piece that names no worker is answered from the context, and answering is the step the response writer declares


@implementation("gate-a-piece-before-it-is-handed-on", "risk_then_judgment")
class RiskThenJudgment:
    """One digest of the piece, the risk report ranked for the person, then the decision on the whole report. A piece whose risk cannot be checked, or that nobody decided on, is not
    handed on: no decision is not a yes."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, watch: Lazy[RiskWatching], judgment: Lazy[JudgmentCalling]):
        self.watch, self.judgment = watch, judgment

    def gate(self, piece: Mapping[str, Any], request: str = "", person: str = "", weights: Optional[Mapping[str, Any]] = None, handled: Collection[str] = (),
             evidence: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        action = step_action_of(str(piece.get("tool") or ANSWERED_BY))
        digest = support(self.watch, "signal-risks-before-risky-steps", method="digest", user_message=request, step=1, max_steps=1, plan_action=action,
                         plan_goal=str(piece.get("piece", piece)))
        signal = (support(self.watch, "signal-risks-before-risky-steps", digest=done(digest), person=person, weights=weights or {}, handled=list(handled), evidence=evidence)
                  if digest.status == DONE else digest)
        steps = [signal]
        if signal.status != DONE:
            return {"decision": "", "refused": "risk could not be checked", "decided": None, "taken": steps}
        decision = support(self.judgment, "decide-when-to-ask-a-person", signal=done(signal), person=person, context={"handled": list(handled)})
        steps.append(decision)
        decided = done(decision) if decision.status == DONE else None
        if decided is None:
            return {"decision": "", "refused": "no decision could be made", "decided": None, "taken": steps}
        if (decided or {}).get("decision") == "proceed":
            return {"decision": "proceed", "refused": "", "decided": decided, "taken": steps}
        return {"decision": str((decided or {}).get("decision") or ""), "refused": "asked", "decided": decided, "taken": steps}

    def decide(self, signal: Any, person: str = "", context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        return self.judgment.decide(signal, person, context)
