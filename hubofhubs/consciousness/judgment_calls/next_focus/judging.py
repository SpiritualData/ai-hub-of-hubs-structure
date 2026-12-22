"""The arm of Understand next focus that adds judgement to ESOI's rules, and nothing else.

ESOI finds what could come next and puts it in order. Two things its rules leave open are settled here. Whether a candidate is worth interrupting this person for is Ask the question that matters most,
asked about one candidate at a time in ESOI's order, so it can keep quiet but never reorder. Which comes first when the rules put several in the same place is a reading of what they mean to the person:
one model call when the caller gives one, else ESOI's own first."""
import dataclasses
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

import esoi
from esoi import Lazy, implementation

from hubofhubs.consciousness.judgment_calls.next_question.interface import QuestionChoosing
from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json

TIE_SHOWN = 6
TIE_PROMPT = """Several things could come next for a person, and the rules cannot tell which should be first. Say which one, done first, would help them most with what they are working toward.

What they are working toward first: {priority}

What could come next:
{lines}

Reply with JSON only: {{"number": <the number of the one to put first, or 0 when it makes no difference>}}"""


def facts(one: Any) -> Dict[str, Any]:
    """A candidate as Ask the question that matters most reads it."""
    return {"id": one.candidate_id, "kind": one.kind, "certainty": one.certainty, "age_days": one.age_days, "changed_since": one.changed, "unblocks": list(one.unblocks), "rank": one.rank,
            "moves_milestone": one.kind in ("look_back", "take_on"), "effort": one.effort}


def said(one: Any, held: Any) -> str:
    """One candidate in words, from the names the situation gives."""
    intent = next((i for i in held.intents if i.intent_id == one.intent_id), None)
    solution = next((s for s in [*(intent.solutions if intent else ()), *held.offers] if s.solution_id == one.solution_id), None)
    asked = next((i.question for i in (solution.inputs if solution else ()) if i.name in one.waits_on[:1]), "") or (solution.question if solution else "")
    reach = next((m.sentence for m in (solution.milestones if solution else ()) if m.key == one.milestone), "")
    what = {"specify": f"its specification lacks: {one.lack.replace('_', ' ')}", "look_back": f"say whether this was reached: {reach}", "take_on": f"take on this solution, toward: {reach}",
            "do": "carry on with the work planned"}.get(one.kind) or f"answer: {asked}"
    return f"{(solution.name or solution.solution_id) if solution else ''} ({(intent.name or intent.intent_id) if intent else ''}): {what}".strip()


@implementation("understand-next-focus", "rules_then_judgement")
class RulesThenJudgement:
    """ESOI's order, one model call only for a tie at the top, and the interruption weighed for one candidate at a time."""
    REQUIRES = ()     # the seat it is handed; the model call is the one it is given

    def __init__(self, questions: Lazy[QuestionChoosing]) -> None:
        self.questions = questions

    def first_of(self, tied: Sequence[Any], found: Any, held: Any, ask: Callable[[str], str]) -> Optional[Any]:
        """The one of the tied candidates a model puts first; None when it says it makes no difference or cannot be read."""
        shown = list(tied)[:TIE_SHOWN]
        lines = "\n".join(f"{n}. {said(c, held)}" for n, c in enumerate(shown, 1))
        number = parse_json(ask(TIE_PROMPT.format(priority=found.priority.text if found.priority else "nothing is set yet", lines=lines)) or "").get("number")
        return shown[number - 1] if isinstance(number, int) and not isinstance(number, bool) and 1 <= number <= len(shown) else None

    def focus(self, situation: Any, history: Mapping[str, Any] = {}, now: str = "", invited: bool = False, ask: Optional[Callable[[str], str]] = None) -> Mapping[str, Any]:
        rules = esoi.next_focus
        held = rules.situation(situation)
        held = dataclasses.replace(held, now=held.now or now)
        found = rules.next_focus(held)
        tied = rules.tied(found.candidates)
        if ask is not None and len(tied) > 1:
            first = self.first_of(tied, found, held, ask)
            if first is not None:
                found = dataclasses.replace(found, candidates=(first, *(c for c in found.candidates if c is not first)))
        pool: List[Any] = [c for c in found.candidates if c.kind != "do" and not c.set_aside] if invited else found.interrupting
        silent: List[Mapping[str, Any]] = []
        for one in pool:
            verdict = self.questions.choose([facts(one)], history or {}, now or held.now, invited)
            if verdict.get("question"):
                return {"found": found, "candidate": one, "why": [*([one.needed] if one.needed in ("holds_up", "serves_next") else []), *verdict.get("why", [])], "quiet": "", "next_at": ""}
            silent.append(verdict)
        return {"found": found, "candidate": None, "why": [], **quiet_of(silent, bool(found.candidates))}

    def learned(self, history: Mapping[str, Any], candidate_id: str, kind: str, outcome: str, now: str) -> Mapping[str, Any]:
        return self.questions.learned(history, candidate_id, kind, outcome, now)


def quiet_of(silent: Sequence[Mapping[str, Any]], anything: bool) -> Dict[str, str]:
    """Why nothing asks, from what was said of each candidate: an answer given today stands for all; it is a rest only when everything rests."""
    if not silent:
        return {"quiet": "not_worth_it" if anything else "nothing_open", "next_at": ""}
    reasons = [str(s.get("quiet") or "") for s in silent]
    chosen = "answered_today" if "answered_today" in reasons else "resting" if set(reasons) == {"resting"} else "not_worth_it"
    return {"quiet": chosen, "next_at": min((str(s["next_at"]) for s in silent if s.get("quiet") == chosen and s.get("next_at")), default="")}
