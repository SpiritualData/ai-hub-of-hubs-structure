"""The Mind as one request flow: ``respond_to_request`` with one worker, over the hub's own operations.

A model that takes native tool calls (``tool_turn``) is what the one worker needs. With none, the request is answered by ``MindComposition``, which needs no model."""
from datetime import datetime
from typing import Any, Callable, Collection, Dict, List, Mapping, Optional

from esoi import Lazy, implementation

from hubofhubs.body.hands.system_operations.hub_operations import HubOperations
from hubofhubs.body.hands.system_operations.words import READS, REFUSED
from hubofhubs.intelligence.mind.context_intake.interface import ContextTaking
from hubofhubs.intelligence.mind.delegation.delegation import WRITING
from hubofhubs.intelligence.mind.delegation.interface import Delegating, PieceGating
from hubofhubs.intelligence.mind.flow import MindComposition
from hubofhubs.intelligence.mind.one_worker import parts_for_tiers
from hubofhubs.intelligence.mind.planner.interface import Planning, Replanning
from hubofhubs.intelligence.mind.reference_resolver.interface import ReferenceResolving
from hubofhubs.intelligence.mind.request_flow import STOPPED_BY_PERSON, Asked, QuietHost, respond_to_request
from hubofhubs.intelligence.mind.request_router.interface import RequestRouting
from hubofhubs.intelligence.mind.response_writer.interface import ResponseWriting
from hubofhubs.self.steps import DONE, SKIPPED, UNAVAILABLE, Step, listing
from hubofhubs.world.model_plumbing.model_tier_chooser.interface import TierSelection
from hubofhubs.world.model_plumbing.vendor_model_caller.interface import ModelCalling
from hubofhubs.world.tools.interface import Tooling

TIER = "fast"
MODEL_SETUP = "log in to the Claude CLI (run claude once), or set a model key such as ANTHROPIC_API_KEY"
STOPPED_REPLY = "I stopped because the request was cancelled."


class Watched(QuietHost):
    """The front door shows no steps while it works; it can only be told to stop."""

    def __init__(self, cancelled: Optional[Callable[[], bool]]):
        self.cancelled = cancelled

    def stopped(self) -> bool:
        return bool(self.cancelled and self.cancelled())


@implementation("plan-and-respond-to-a-request", "one_request_flow")
class OneRequestFlow:
    """One record of the request, one worker with the hub's operations as its tools, and a check of the reply (``request_flow`` with ``one_worker``). What Intelligence
    prepared is offered to the worker as something to read. On another attempt the changes already made are not made again. Without a model that takes tool calls,
    ``MindComposition`` answers."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, vendor: Lazy[ModelCalling], chooser: Lazy[TierSelection], delegation: Lazy[Delegating], gate: Lazy[PieceGating], tools: Lazy[Tooling],
                 intake: Lazy[ContextTaking], planner: Lazy[Planning], writer: Lazy[ResponseWriting], replanner: Lazy[Replanning],
                 resolver: Lazy[ReferenceResolving] = None, router: Lazy[RequestRouting] = None):
        self.vendor, self.chooser, self.delegation, self.gate, self.tools, self.intake = vendor, chooser, delegation, gate, tools, intake
        self.without_model = MindComposition(intake, planner, delegation, writer, gate, replanner, resolver, router)

    def worker_model(self) -> Any:
        """The vendor's model caller when it can take tool calls, else None."""
        try:
            return self.vendor if callable(getattr(self.vendor, "tool_turn", None)) else None
        except Exception:      # noqa: BLE001  no model can be built here
            return None

    def model_of(self, tier: str) -> str:
        chosen = (self.chooser.choose().get(tier) or {}).get("arm")
        return chosen[1] if chosen else tier

    def think(self, request: str, authority: Optional[Mapping[str, Any]] = None, target: Optional[Mapping[str, Any]] = None,
              guidance: Optional[Mapping[str, Any]] = None, profile: Optional[Any] = None, prepared: Optional[Mapping[str, Any]] = None,
              unmet: Optional[Mapping[str, Any]] = None, outside: Optional[Mapping[str, Any]] = None, budget: Optional[Any] = None,
              cancelled: Optional[Callable[[], bool]] = None, considered: Optional[Mapping[str, Any]] = None, handled: Collection[str] = (),
              evidence: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        vendor = self.worker_model()
        if vendor is None:
            return self.without_model.think(request, authority=authority, target=target, guidance=guidance, profile=profile, prepared=prepared, unmet=unmet,
                                            outside=outside, budget=budget, cancelled=cancelled, considered=considered, handled=handled, evidence=evidence)
        if cancelled is not None and cancelled():      # nothing is asked of a model for a request that was already called off
            return {"text": STOPPED_REPLY, "results": [{"piece": request, "tool": "", "refused": "cancelled", "items": [], "text": ""}], "pieces": [], "references": [],
                    "route": None, "handled": list(handled or ()), "steps": listing([Step("call-a-vendors-model", SKIPPED, reason="cancelled")]),
                    "stopped": STOPPED_BY_PERSON, "unsettled": []}
        authority = authority or {}
        answered = list(dict.fromkeys(str(name) for name in handled or ()))
        view = self.intake.take(request=request, prepared=prepared, outside=outside) if prepared or outside else {}
        system = HubOperations(self.delegation, self.gate, self.tools, authority=authority, budget=budget if isinstance(budget, Mapping) else None, cancelled=cancelled,
                               handled=answered, evidence=evidence, request=request, view=view, solutions=(considered or {}).get("prompts"))
        earlier = list((unmet or {}).get("results") or ())
        said = str((outside or {}).get("answer") or "")
        asked = Asked(request, person=str(authority.get("person", "")), now=datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M%z (%A)"), specified=str((view or {}).get("specified") or ""),
                      conversation=({"by": "assistant", "text": said},) if said else (),
                      already_done=tuple((str(r["operation"]), dict(r["inputs"])) for r in earlier if r.get("operation")))
        try:
            response = respond_to_request(asked, system, parts_for_tiers(vendor, self.model_of, worker=TIER, checker=TIER), host=Watched(cancelled))
        except Exception as error:      # noqa: BLE001  the front door ends with a message, never a traceback
            return self.failed(error, system, answered)
        results = list(system.results)
        for receipt in response.record.receipts:
            if receipt.effect != READS and receipt.state == DONE and receipt.operation:
                results.append({"piece": receipt.said, "tool": receipt.operation, "text": "", "items": [], "met": True, "operation": receipt.operation, "inputs": dict(receipt.inputs)})
        text = response.text
        if response.stopped == STOPPED_BY_PERSON:
            text = STOPPED_REPLY
            results.append({"piece": request, "tool": "", "refused": "cancelled", "items": [], "text": ""})
        if not results:
            results = [{"piece": request, "tool": "", "text": text, "items": [], "met": True}]
        steps = list(system.taken) + [Step(r.operation, UNAVAILABLE if r.state == REFUSED else DONE, reason=r.why) for r in response.record.receipts]
        steps.append(Step("write-the-response", DONE if response.text else SKIPPED, reason=response.stopped))
        unsettled = [finding.why for finding in response.unsettled]
        return {"text": text, "results": results, "pieces": [{"piece": r["piece"], "tool": r["tool"]} for r in results], "references": [], "route": None,
                "handled": answered, "steps": listing(steps), "stopped": response.stopped, "unsettled": unsettled}

    def failed(self, error: Exception, system: HubOperations, answered: List[str]) -> Dict[str, Any]:
        """The result when the model could not be asked: what was already changed is still told, and how to set a model up."""
        made = " ".join(str(r.get("text") or "") for r in system.results if r.get("tool") in WRITING and not r.get("refused"))
        results = list(system.results) + [{"piece": "the reply", "tool": "", "items": [], "text": "", "unavailable": "the model", "how": MODEL_SETUP,
                                           "detail": f"{type(error).__name__}: {error}"}]
        return {"text": f"The model could not be reached after this was done: {made}" if made else "", "results": results, "pieces": [], "references": [], "route": None,
                "handled": answered, "steps": listing([Step("call-a-vendors-model", UNAVAILABLE, reason=f"{type(error).__name__}: {error}")]),
                "stopped": "unavailable", "unsettled": []}
