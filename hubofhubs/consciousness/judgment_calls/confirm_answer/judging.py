"""Arms of Confirm or proceed on an AI answer. ``expected_loss``: ask when being wrong is expected to cost more than asking. ``certainty_line``: ask below one certainty, whatever is at stake.
``ask_every_answer``: always ask. Standard library only, no model call.

The unit is one interruption. ``HARM`` says how many interruptions a wrong answer is worth through a step: they are assumptions, stated here once and corrected by the metric, not measurements.
A stated certainty is not a chance: ``calibration.csv`` holds, per stated level, how many answers of a labelled set a person would have kept, and the chance used is the share kept, drawn
toward the stated number while there are few cases (``PRIOR_CASES``)."""
import csv
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

from hubofhubs.consciousness.judgment_calls.confirm_answer.interface import AFTER, BEFORE, PROCEED
from hubofhubs.consciousness.judgment_calls.confirm_answer.stakes import SETTLE, WAIT, held_by

INTERRUPTION = 1.0                 # stopping a person once
LINE_IN_A_LIST = 0.2               # one more line in a list the person reads when it suits them
HARM = {"none": 0.0, "redo": 0.5, "noticed": 3.0, "lasting": 10.0}      # a step that can never be undone is not on the scale: see NEVER
NEVER = "never"
UNKNOWN_HARM = "noticed"           # a step that does not say what a wrong answer does through it
UNSTATED = 0.5                     # an AI that does not say how sure it is may as well be wrong as right
PRIOR_CASES = 4.0                  # how many cases the stated number itself counts for
SUREST = 0.95                      # what a stated certainty of 1 counts for: no answer an AI gives in a person's place is certain
CERTAINTY_LINE = 0.75
SETTLES_AFTER_DAYS = 3             # how long a question that needn't stop the work is shown with its drafted answer before that answer stands
CALIBRATION = Path(__file__).resolve().parent / "calibration.csv"


@lru_cache(maxsize=1)
def measured() -> Tuple[Tuple[float, int, int], ...]:
    """The rows of ``calibration.csv``: (stated certainty, answers given at it, answers a person would have kept)."""
    if not CALIBRATION.is_file():
        return ()
    with CALIBRATION.open(encoding="utf-8", newline="") as held:
        return tuple((float(r["stated"]), int(r["answers"]), int(r["kept"])) for r in csv.DictReader(held))


def number(value: Any) -> Optional[float]:
    if isinstance(value, bool):
        return None
    try:
        found = float(value)
    except (TypeError, ValueError):
        return None
    return min(max(found, 0.0), 1.0) if found == found else None


def chance_kept(sure: Any, table: Optional[Sequence[Tuple[float, int, int]]] = None) -> float:
    """The chance a person would keep an answer stated with this certainty: the measured share at the nearest stated level, with the stated number counted as ``PRIOR_CASES`` cases."""
    stated = number(sure)
    if stated is None:
        stated = UNSTATED
    prior = min(stated, SUREST)
    rows = measured() if table is None else table
    near = min(rows, key=lambda r: abs(r[0] - stated), default=None)
    if near is None or abs(near[0] - stated) > 0.125 or not near[1]:      # half the distance between two levels of the scale: further away nothing was measured
        return prior
    return (near[2] + PRIOR_CASES * prior) / (near[1] + PRIOR_CASES)


def harm_of(dependent: Mapping[str, Any]) -> str:
    named = str(dependent.get("harm") or "")
    return named if named in HARM or named == NEVER else UNKNOWN_HARM


def verdict(decision: str, holds: List[str], wrong: float, loss: float, reason: str) -> Dict[str, Any]:
    return {"decision": decision, "holds": holds, "chance_wrong": round(wrong, 4), "loss": round(loss, 4), "reason": reason}


@implementation("confirm-or-proceed-on-an-ai-answer", "expected_loss")
class ExpectedLoss:
    """Asks before a step only when the step cannot be undone, or when the chance of being wrong times what it would cost is more than one interruption; lists the answer for later
    when it is worth a line; else goes on. ``chance_wrong`` in the answer (what this person's own earlier answers say) is used as it is."""
    REQUIRES = ()     # rules only

    def __init__(self, table: Optional[Sequence[Tuple[float, int, int]]] = None):
        self.table = table

    def judge(self, answer: Mapping[str, Any], dependents: Sequence[Mapping[str, Any]] = ()) -> Mapping[str, Any]:
        if answer.get("source") == "stated":
            return verdict(PROCEED, [], 0.0, 0.0, "the person said it")
        if answer.get("stakes") is not None:
            return self.judge_question(answer, dependents)
        return self.weigh(answer, dependents)

    def judge_question(self, answer: Mapping[str, Any], dependents: Sequence[Mapping[str, Any]]) -> Mapping[str, Any]:
        """For a question the AI raised itself and drafted an answer to. What the person said about such questions comes first; then whatever isn't plainly free, internal, undoable and theirs
        alone waits, however sure the AI is; then the weighing, where a costly mistake is shown for some days and stops nothing, because it can be undone."""
        told, everything = answer.get("told") or {}, [str(d.get("id") or "") for d in dependents]
        weighed = self.weigh(answer, [d for d in dependents if harm_of(d) != NEVER])
        never = [str(d.get("id") or "") for d in dependents if harm_of(d) == NEVER]
        held = held_by(answer["stakes"])

        def said(decision: str, reason: str, because: Sequence[str] = ()) -> Dict[str, Any]:
            return dict(weighed, decision=decision, holds=everything if decision == BEFORE else [], reason=reason, waits_because=list(because),
                        settles_after_days=SETTLES_AFTER_DAYS if decision == AFTER else None)
        if told.get("effect") == WAIT:
            return said(BEFORE, f"they want to be asked: {told.get('rule', '')}", ["told"])
        if never:
            return said(BEFORE, "a step that cannot be undone depends on it", ["can_be_undone"])
        if told.get("effect") == SETTLE:
            return said(PROCEED, f"they said it need not wait: {told.get('rule', '')}")
        if held:
            return said(BEFORE, "it isn't plainly free, internal, undoable and theirs alone", held)
        return said(PROCEED if weighed["decision"] == PROCEED else AFTER, weighed["reason"])

    def weigh(self, answer: Mapping[str, Any], dependents: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
        given = number(answer.get("chance_wrong"))
        wrong = given if given is not None else 1.0 - chance_kept(answer.get("sure"), self.table)
        harms = [(str(d.get("id") or ""), harm_of(d)) for d in dependents]
        never = [i for i, h in harms if h == NEVER]
        costly = [i for i, h in harms if h != NEVER and wrong * HARM[h] > INTERRUPTION]
        loss = wrong * max([HARM[h] for _, h in harms if h != NEVER], default=0.0)
        if never or costly:
            why = "a step that cannot be undone depends on it" if never else f"about {wrong:.0%} likely to be wrong, which would cost more than asking"
            return verdict(BEFORE, never + costly, wrong, loss, why)
        if loss > LINE_IN_A_LIST:
            return verdict(AFTER, [], wrong, loss, f"about {wrong:.0%} likely to be wrong, and it can be put right afterwards")
        return verdict(PROCEED, [], wrong, loss, "being wrong would cost less than reading about it")


@implementation("confirm-or-proceed-on-an-ai-answer", "certainty_line")
class CertaintyLine:
    """Asks whenever the stated certainty is under one line (Leaning on ESOI's scale), whatever the answer is used for: the rule the one that weighs what is at stake has to beat."""
    REQUIRES = ()     # nothing

    def judge(self, answer: Mapping[str, Any], dependents: Sequence[Mapping[str, Any]] = ()) -> Mapping[str, Any]:
        if answer.get("source") == "stated":
            return verdict(PROCEED, [], 0.0, 0.0, "the person said it")
        sure = number(answer.get("sure"))
        sure = UNSTATED if sure is None else sure
        if sure < CERTAINTY_LINE:
            return verdict(BEFORE, [str(d.get("id") or "") for d in dependents], 1.0 - sure, 0.0, "the AI is not sure enough")
        return verdict(PROCEED, [], 1.0 - sure, 0.0, "the AI is sure enough")


@implementation("confirm-or-proceed-on-an-ai-answer", "ask_every_answer")
class AskEveryAnswer:
    """Has the person confirm every answer the AI gave before anything uses it."""
    REQUIRES = ()     # nothing

    def judge(self, answer: Mapping[str, Any], dependents: Sequence[Mapping[str, Any]] = ()) -> Mapping[str, Any]:
        return verdict(BEFORE, [str(d.get("id") or "") for d in dependents], 1.0, 0.0, "every answer is confirmed")
