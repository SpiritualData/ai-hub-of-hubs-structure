"""Arms of Choose who answers a pending input: ``by_what_only_a_person_holds`` (the rules that follow) and ``ask_every_person`` (the bound it has to beat). Standard library only.

A pending input is settled in one of four ways, taken in this order:
  never-ask        the answer is already known (on record, derivable, a standing answer of the person covers it, a declared default, no person can answer, or the input is
                   a technical setting, or one nobody asks an end user): an AI representative applies it and no one is asked
  only-a-person    what only a person holds (money, a credential, a calibration verdict, an open reflection, a policy preference) and the solution names no alternatives: the person answers
  offer-buttons    the solution names two or more alternatives (or a person-held kind comes with alternatives): the person is offered one button each, the AI default preselected, and a pass
  confirm-default  the AI can state a default: it is confirmed (by the AI representative when it is reversible, free and touches nothing the person owns or sees, else by one tap of the person)
What nobody holds yet and the AI has no default for is an open question to the person."""
from typing import Any, Dict, Mapping, Optional

from esoi import implementation

from hubofhubs.consciousness.ai_session_experience.who_answers.interface import CONFIRM_DEFAULT, HUMAN, NEVER_ASK, OFFER_BUTTONS, ONLY_A_PERSON, REPRESENTATIVE

HELD_BY_A_PERSON = frozenset({"money", "credential", "verdict", "reflection", "policy"})      # what no default of the AI can stand for
SETTLED_WITHOUT_ASKING = (("on_record", "the answer is already on record"), ("derivable", "the AI can read it from what it holds"), ("standing", "a standing answer of the person covers it"))


def flag(pending: Mapping[str, Any], name: str) -> bool:
    return bool(pending.get(name))


def count_of(pending: Mapping[str, Any]) -> int:
    try:
        return max(int(pending.get("candidates") or 0), 0)
    except (TypeError, ValueError):
        return 0


def settled_without_asking(pending: Mapping[str, Any], context: Optional[Mapping[str, Any]]) -> str:
    """The reason no one is asked, or an empty string."""
    held = {str(n) for n in ((context or {}).get("standing") or ())}
    if str(pending.get("name") or "") in held:
        return "a standing answer of the person covers it"
    if pending.get("can_answer") is False:
        return "no person is in a position to answer it"
    if count_of(pending) == 1 and str(pending.get("kind") or "") == "choice":
        return "only one alternative exists, so the AI names it"
    return next((why for key, why in SETTLED_WITHOUT_ASKING if flag(pending, key)), "")


def answer(way: str, answerer: str, mode: str, reason: str, pending: Mapping[str, Any], buttons: int = 0) -> Dict[str, Any]:
    return {"way": way, "answerer": answerer, "ask": way != NEVER_ASK and not (way == CONFIRM_DEFAULT and answerer == REPRESENTATIVE), "mode": mode, "buttons": buttons,
            "reason": reason, "default": bool(pending.get("default") or pending.get("declared_default"))}


@implementation("choose-who-answers-a-pending-input", "by_what_only_a_person_holds")
class ByWhatOnlyAPersonHolds:
    """Decides from what is stated of the input, with no model call: what no default can stand for goes to the person, a short list of alternatives becomes buttons, an AI default is
    confirmed, and what is already known or is nobody's to answer is not asked at all."""
    REQUIRES = ()     # rules only

    def choose(self, pending: Mapping[str, Any], person: str = "", context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        kind, many = str(pending.get("kind") or ""), count_of(pending)
        known = settled_without_asking(pending, context)
        if known:
            return answer(NEVER_ASK, REPRESENTATIVE, "apply-and-note", known, pending)
        if kind in HELD_BY_A_PERSON:
            if many >= 2:
                return answer(OFFER_BUTTONS, HUMAN, "buttons", f"a {kind} the person holds, with {many} named alternatives", pending, many + (1 if flag(pending, "default") else 0))
            return answer(ONLY_A_PERSON, HUMAN, "open-question", f"a {kind} only the person holds", pending)
        if kind == "setting":
            return answer(NEVER_ASK, REPRESENTATIVE, "apply-and-note", "a technical setting nobody has to think about", pending)
        if flag(pending, "declared_default") or pending.get("person_supplied") is False:
            return answer(NEVER_ASK, REPRESENTATIVE, "apply-and-note", "the solution declares a default or nobody asks an end user", pending)
        if many >= 2:
            return answer(OFFER_BUTTONS, HUMAN, "buttons", f"{many} alternatives the solution names", pending, many + (1 if flag(pending, "default") else 0))
        if flag(pending, "default"):
            quiet = flag(pending, "reversible") and flag(pending, "free") and flag(pending, "internal")
            return answer(CONFIRM_DEFAULT, REPRESENTATIVE if quiet else HUMAN, "notice" if quiet else "confirm-card",
                          "an AI default can be stated" + (", reversible, free and internal" if quiet else ", and it touches money or something the person owns or sees"), pending, 2)
        return answer(ONLY_A_PERSON, HUMAN, "open-question", "nothing is known to offer", pending)

    def decide(self, signal: Any, person: str = "", context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        """The same decision in the shape of Decide when to ask a person: ``ask`` of a person or ``proceed`` by the representative."""
        chosen = self.choose(signal if isinstance(signal, Mapping) else {}, person, context)
        return {"decision": "ask" if chosen["ask"] else "proceed", "to": chosen["answerer"] if chosen["ask"] else "", "reason": chosen["reason"], "way": chosen["way"]}


@implementation("choose-who-answers-a-pending-input", "ask_every_person")
class AskEveryPerson:
    """Puts every pending input to the person as an open question: the fixed rule that the one with judgment has to beat."""
    REQUIRES = ()     # nothing

    def choose(self, pending: Mapping[str, Any], person: str = "", context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        return answer(ONLY_A_PERSON, HUMAN, "open-question", "every pending input is put to the person", pending)

    def decide(self, signal: Any, person: str = "", context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        return {"decision": "ask", "to": HUMAN, "reason": "every pending input is put to the person", "way": ONLY_A_PERSON}
