"""MindComposition, outside_of."""
from typing import Any, Callable, Collection, Dict, List, Mapping, Optional, Sequence
from esoi import implementation
from esoi import Lazy
from hubofhubs.intelligence.mind.context_intake.interface import ContextTaking
from hubofhubs.intelligence.mind.delegation.interface import Delegating, PieceGating
from hubofhubs.intelligence.mind.planner.interface import Planning, Replanning
from hubofhubs.intelligence.mind.reference_resolver.interface import ReferenceResolving
from hubofhubs.intelligence.mind.request_router.interface import RequestRouting
from hubofhubs.intelligence.mind.planner.solution_pieces import tie
from hubofhubs.intelligence.mind.response_writer.interface import ResponseWriting
from hubofhubs.self.steps import DONE, Step, listing, skipped, support, take
from hubofhubs.self.steps import done


@implementation("plan-and-respond-to-a-request", "mind")
class MindComposition:
    """The Mind for one request, in order: Context Intake, Resolve a Reference (each phrase the prepared context lists with its candidates), the Planner, Route a Request
    (what the plan asks of the system), Delegation and the Response Writer. A phrase that does not clearly name one candidate, and a request that cannot be acted on yet
    (the route is ``clarify``), mean no piece is handed on: nothing acts on a guess. Both steps are used only when handed their seats. Before a piece of work is handed on,
    Gate a Piece before it is handed on has the Nervous System report how risky it is, ranked for this person (the person and the risk weights their Representative holds, the risk classes already answered in this run, and the evidence the
    caller has: tool calls so far, waiting work) and Judgment Calls decide for this person on the whole report; a piece that is not allowed is not delegated, and
    one that is asked about waits for the answer while the others go on. On a replan, Replan the pieces that did not deliver has the Planner plan only what failed, and Context Intake takes in what the workers brought last time. Every step here is the application of a solution: the Mind only chooses which. Given
    what each relevant solution's own pass found (``considered``), each planned piece is tied to the solution it serves and held to that solution's
    target, a needing solution no piece serves gets a piece of its own, and a worker that takes a brief gets that solution's generated prompt."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, intake: Lazy[ContextTaking], planner: Lazy[Planning], delegation: Lazy[Delegating], writer: Lazy[ResponseWriting],
                 gate: Lazy[PieceGating], replanner: Lazy[Replanning], resolver: Lazy[ReferenceResolving] = None, router: Lazy[RequestRouting] = None):
        self.intake, self.planner, self.delegation, self.writer = intake, planner, delegation, writer
        self.gate, self.replanner = gate, replanner
        self.resolver, self.router = resolver, router

    def think(self, request: str, authority: Optional[Mapping[str, Any]] = None, target: Optional[Mapping[str, Any]] = None,
              guidance: Optional[Mapping[str, Any]] = None, profile: Optional[Any] = None, prepared: Optional[Mapping[str, Any]] = None,
              unmet: Optional[Mapping[str, Any]] = None, outside: Optional[Mapping[str, Any]] = None, budget: Optional[Any] = None,
              cancelled: Optional[Callable[[], bool]] = None, instructions: Optional[Mapping[str, Any]] = None,
              considered: Optional[Mapping[str, Any]] = None, handled: Collection[str] = (), evidence: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        authority = authority or {}
        person, weights = str(authority.get("person", "")), authority.get("risk_weights") or {}
        answered = list(dict.fromkeys(str(name) for name in handled or ()))      # risk classes the person already answered in this run: not raised again
        log: List[Step] = [support(self.intake, "merge-context-into-one-view", request=request, prepared=prepared, outside=outside, instructions=instructions)]
        resolved: List[Dict[str, Any]] = []
        for reference in [r for r in ((prepared or {}).get("references") or []) if isinstance(r, Mapping)] if self.resolver is not None else []:
            found = support(self.resolver, "resolve-a-reference", phrase=str(reference.get("phrase") or ""), candidates=list(reference.get("candidates") or []),
                         context=reference.get("context"))
            log.append(found)
            resolved.append({"phrase": str(reference.get("phrase") or ""), **dict(done(found) or {"outcome": "abstain", "id": "", "reason": found.reason})})
        unresolved = [r for r in resolved if r.get("outcome") != "match"]
        planned = (take(self.replanner, "replan-the-pieces-that-did-not-deliver", request=request, results=list(unmet.get("results") or ()), short=list(unmet.get("short") or ()),
                        reason=str(unmet.get("reason") or ""), context=done(log[0]), target=target, guidance=guidance) if unmet else
                   take(self.planner, "plan-a-request-into-pieces", request=request, context=done(log[0]), target=target, guidance=guidance))
        log.append(planned)
        route = support(self.router, "route-a-request", request=request, context={"view": str(done(log[0]) or "")}) if self.router is not None else None
        if route is not None:
            log.append(route)
        clarify = route is not None and (done(route) or {}).get("route") == "clarify"
        allowed: List[Mapping[str, Any]] = []
        asked: List[Mapping[str, Any]] = []
        pieces = tie(done(planned) or [], considered) if considered else list(done(planned) or [])
        placed = [t for t in ((done(log[0]) or {}).get("terms") or []) if isinstance(t, Mapping) and t.get("grounded")]
        if placed and pieces and not any(p.get("tool") in ("", None) for p in pieces):      # what the request's names stand for is read from where it is written before anything else is asked of a worker
            pieces = [{"piece": "What " + ", ".join(str(t["term"]) for t in placed) + " stand for, as the sources say", "tool": "",
                       "sub_goal": {"goal": "state what the named terms stand for from their sources", "done_standard": "the terms are stated as their sources define them"}}] + pieces
        for piece in pieces:
            if unresolved or clarify:      # nothing acts on a guess: a phrase that named no one candidate, or a request not yet understood, hands nothing on
                asked.append({**piece, "refused": "reference not found: " + ", ".join(r["phrase"] for r in unresolved) if unresolved else "request needs clarifying"})
                continue
            gated = take(self.gate, "gate-a-piece-before-it-is-handed-on", piece=piece, request=request, person=person, weights=weights, handled=answered, evidence=evidence)
            gate = done(gated) or {"refused": "no decision could be made"}      # a gate that did not run is no yes
            log += [gated] + list(gate.get("taken") or ())
            if gate.get("refused") == "asked":
                asked.append({**piece, "refused": "asked", "decision": gate.get("decided")})
            elif gate.get("refused"):      # a piece whose risk cannot be checked, or that nobody decided on, is not handed on
                asked.append({**piece, "refused": gate["refused"]})
            else:
                allowed.append(piece)
        if not done(planned):
            log += [skipped("signal-risks-before-risky-steps", "no piece to check yet"), skipped("decide-when-to-ask-a-person", "no piece to decide on yet")]
        handed = take(self.delegation, "delegate-work-with-its-authority", pieces=allowed, authority=authority, budget=budget, cancelled=cancelled, context=done(log[0]))
        results = list(done(handed) or []) + [{"piece": str(p.get("piece", "")), "tool": str(p.get("tool", "")), "refused": p["refused"], "items": [], "text": "",
                                               **({"decision": p["decision"]} if p.get("decision") else {})}      # the decision carries the risk class and what to add to ``handled`` once answered
                                              for p in asked]
        written = take(self.writer, "write-the-response", results=results, profile=profile)
        log += [handed, written]
        return {"text": done(written) or "", "results": results, "pieces": pieces, "references": resolved, "route": done(route) if route is not None else None,
                "handled": answered, "steps": listing(log)}


def outside_of(results: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    """What the workers brought, in the shape Context Intake takes for the outside: their text and their sources."""
    return {"answer": "\n".join(str(r.get("text", "")) for r in results if r.get("text")), "items": [i for r in results for i in r.get("items") or ()]}
