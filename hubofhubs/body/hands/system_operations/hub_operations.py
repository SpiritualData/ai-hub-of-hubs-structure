"""What the hub itself lets the AI do, as a system's operations: everything Delegation can hand on, and what was prepared for the request.

The list is Delegation's own (``HANDS``), and what each does to the world is the step its interface declares (``step_action``): a search or a read reads, an update
changes, and anything else hands work to another worker. Carrying one out is one piece through Delegation, with the Representative's authority, the budget and the
cancel, and a change passes Gate a Piece first. No change can be kept for a later yes here, so there is no ``hold``. Standard library plus the hub."""
from __future__ import annotations

from typing import Any, Callable, Collection, Dict, List, Mapping, Optional, Sequence

from hubofhubs.body.hands.system_operations.words import DONE, FAILED, HANDS_ON, CHANGES, READS, REFUSED, WAITING, Operation, Passage, Receipt
from hubofhubs.intelligence.mind.delegation.delegation import HANDS, ROLE, allowed
from hubofhubs.intelligence.mind.response_writer.writer import GO_AHEAD, REFUSALS
from hubofhubs.self.steps import step_action_of
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text
from hubofhubs.world.tools.file_reading.read_files import names_in

EFFECT_OF_STEP = {"answer": READS, "read": READS, "search": READS, "update": CHANGES}      # every other step is work another worker carries out
PREPARED, SOLUTIONS = "merge-context-into-one-view", "find-relevant-solutions"      # what Intelligence prepared, read by the worker like any record
READ_FILES = "read-files-within-a-folder"
TEXT = {"type": "string"}
GOAL_INPUTS = {"properties": {"goal": TEXT, "brief": TEXT}, "required": ["goal", "brief"]}
INPUTS: Mapping[str, Mapping[str, Any]] = {
    READ_FILES: {"properties": {"paths": {"type": "array", "items": TEXT}}, "required": ["paths"]},
    "search-the-web": {"properties": {"query": TEXT}, "required": ["query"]},
    "bring-in-public-science": {"properties": {"query": TEXT}, "required": ["query"]},
    ROLE: {"properties": {}},
}


def effect_of(category: str) -> str:
    return EFFECT_OF_STEP.get(step_action_of(category), HANDS_ON)


def not_set_up(tools: Any, category: str) -> str:
    """Why the worker of a category cannot be built here, empty when it can (or when the tools don't say which worker they hold)."""
    part = (getattr(tools, "parts", None) or {}).get(category)
    build = getattr(part, "resolved", None)
    try:
        if build is not None:
            build()
    except Exception as error:      # noqa: BLE001  whatever keeps it from being built, the person is told
        return f"it is not set up here ({str(error).strip().splitlines()[0]})"
    return ""


class HubOperations:
    """The operations of the hub for ONE request. ``results`` holds what Delegation returned for each call, in the shape the flow above reads."""

    def __init__(self, delegation: Any, gate: Any, tools: Any = None, *, authority: Optional[Mapping[str, Any]] = None, budget: Optional[Mapping[str, Any]] = None,
                 cancelled: Optional[Callable[[], bool]] = None, handled: Collection[str] = (), evidence: Optional[Mapping[str, Any]] = None,
                 request: str = "", view: Optional[Mapping[str, Any]] = None, solutions: Optional[Mapping[str, str]] = None):
        self.delegation, self.gate, self.tools = delegation, gate, tools
        self.authority, self.budget, self.cancelled = dict(authority or {}), dict(budget or {}), cancelled
        self.handled, self.evidence, self.request = list(handled or ()), evidence, request
        self.view, self.solutions = dict(view or {}), {k: v for k, v in (solutions or {}).items() if v}
        self.results: List[Dict[str, Any]] = []
        self.taken: List[Any] = []      # the steps of the gate, for the record above
        self.spent = 0.0
        self.files = names_in()      # of the folder the person works in, which the reads are made in

    def offered(self, request: str = "", person: str = "", subject: str = "") -> Sequence[Operation]:
        offered = []
        if str(self.view.get("view") or "").strip():
            offered.append(Operation(PREPARED, brief_text("hub_operation_prepared")))
        if self.solutions:
            offered.append(Operation(SOLUTIONS, brief_text("hub_operation_solutions")))
        for category in HANDS:
            effect = effect_of(category)
            # A change they haven't allowed stays open, so that asking for one ends in a recorded refusal that says how to allow it; no worker is built for it.
            why = not_set_up(self.tools, category) if allowed(category, self.authority) else REFUSALS["authority"] if effect == READS else ""
            does = brief_text("hub_operation_" + category.replace("-", "_"))
            if category == READ_FILES and not why and self.files:
                does += f" It holds: {self.files}."
            offered.append(Operation(category, does, inputs=INPUTS.get(category, GOAL_INPUTS),
                                     effect=effect, open=not why, closed_because=why))
        return offered

    def carry_out(self, name: str, inputs: Mapping[str, Any], person: str = "", subject: str = "") -> Receipt:
        effect = READS if name in (PREPARED, SOLUTIONS) else effect_of(name)
        try:
            if name == PREPARED:
                return self.read_prepared()
            if name == SOLUTIONS:
                return Receipt(name, DONE, passages=tuple(Passage(text, where=sid) for sid, text in self.solutions.items()))
            return self.hand_on(name, inputs, effect)
        except Exception as error:      # noqa: BLE001  the contract is a receipt, never an exception
            return Receipt(name, FAILED, effect, why=f"{type(error).__name__}: {error}")

    def read_prepared(self) -> Receipt:
        items = [{"title": s.get("title") or s["url"], "url": s["url"]} for s in self.view.get("sources") or () if s.get("url")]
        self.results.append({"piece": "what was prepared for the request", "tool": "", "text": str(self.view["view"]), "items": items, "met": True})
        return Receipt(PREPARED, DONE, passages=(Passage(str(self.view["view"])),) + tuple(Passage(i["title"], reference=i["url"]) for i in items))

    def hand_on(self, name: str, inputs: Mapping[str, Any], effect: str) -> Receipt:
        words = str(inputs.get("goal") or inputs.get("query") or ", ".join(map(str, inputs.get("paths") or ())) or self.request)
        piece: Dict[str, Any] = {"piece": words, "tool": name}
        if name == READ_FILES:
            piece["request"] = {"root": ".", "paths": [str(p) for p in inputs.get("paths") or ()]}
        elif effect != READS:
            piece["request"] = {"goal": words, "brief": str(inputs.get("brief") or words)}
            refused = self.gated(piece, name, effect)
            if refused is not None:
                return refused
        budget = dict(self.budget)
        if budget.get("pieces") is not None:
            budget["pieces"] = budget["pieces"] - sum(1 for r in self.results if r.get("tool") and not r.get("refused"))
        if budget.get("usd") is not None:
            budget["usd"] = budget["usd"] - self.spent
        result = dict(self.delegation.delegate(pieces=[piece], authority=self.authority, budget=budget, cancelled=self.cancelled, context=self.view or None)[0])
        self.results.append(result)
        receipt = receipt_of(name, effect, result)
        if name == READ_FILES and result.get("met") is False and self.files:      # a name that is not there is answered with those that are
            return Receipt(name, DONE, passages=(*receipt.passages, Passage(f"The folder holds: {self.files}")))
        return receipt

    def gated(self, piece: Mapping[str, Any], name: str, effect: str) -> Optional[Receipt]:
        """The receipt that says why a change is not handed on, None when it may be."""
        gate = self.gate.gate(piece=piece, request=self.request, person=str(self.authority.get("person", "")), weights=self.authority.get("risk_weights") or {},
                              handled=self.handled, evidence=self.evidence)
        self.taken += list(gate.get("taken") or ())
        refused = gate.get("refused")
        if not refused and allowed(name, self.authority):
            return None
        refused = refused or "authority"
        self.results.append({**piece, "items": [], "text": "", "met": None, "refused": refused, **({"decision": gate["decided"]} if refused == "asked" else {})})
        if not allowed(name, self.authority):
            why = f"changing things needs their go-ahead first. {GO_AHEAD}"
        elif refused == "asked":
            why = "this is their decision to make: " + str((gate.get("decided") or {}).get("reason") or "it needs their yes")
        else:
            why = str(refused)
        return Receipt(name, WAITING if refused == "asked" else REFUSED, effect, why=why)


def receipt_of(name: str, effect: str, result: Mapping[str, Any]) -> Receipt:
    """What Delegation returned for one piece, as the account of one call."""
    if result.get("refused"):
        return Receipt(name, REFUSED, effect, why=REFUSALS.get(result["refused"], str(result["refused"])))
    if result.get("unavailable"):
        return Receipt(name, FAILED, effect, why=f"{result['unavailable']} could not run here. To enable it, {result.get('how', '')}.")
    if result.get("error"):
        return Receipt(name, FAILED, effect, why=str(result["error"]))
    text = str(result.get("text") or "")
    if effect != READS:
        if result.get("met") is False:
            return Receipt(name, FAILED, effect, why=text or "the worker did not meet the goal")
        return Receipt(name, DONE, effect, said=text or "The worker finished and reported nothing.")
    items = [i for i in result.get("items") or () if i.get("url")]
    passages = (Passage(text, open_to_all=bool(items)),) if text else ()
    passages += tuple(Passage(f"{i.get('title', '')}: {i.get('snippet', '')}".strip(": "), reference=str(i["url"]), open_to_all=True) for i in items)
    return Receipt(name, DONE, passages=passages)
