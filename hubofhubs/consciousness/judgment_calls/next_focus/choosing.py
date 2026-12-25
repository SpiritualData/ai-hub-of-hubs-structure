"""Understand next focus, step by step: what is there and what else there is, repeats out, compared, and why the first comes first.

Every model call is small and separate, and none is given a whole collection. Code orders, counts and fills the form; ESOI keeps the result, shows it and takes the choice."""
import dataclasses
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

from hubofhubs.consciousness.judgment_calls.next_focus import compare, options as sources
from hubofhubs.consciousness.judgment_calls.next_focus.types import Option
from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json

Ask = Callable[[str], str]
SHOWN = 4      # the best and the strongest others that are given in order

REASON_PROMPT = """{context}

Recommended to do next: {first}
Another option: {other}

Using only what is written above, say in one short plain sentence each, to the person as "you": why the recommended one is better to do now than the other, and what, if it were true, would make the other come first. Invent nothing.
Reply with JSON only: {{"why": "...", "first_if": "<a short clause>"}}"""

LIMIT_PROMPT = """Doing this: {text}

A limit the person set: {limit}

Does doing it stay within that limit? Say yes only when it clearly does.
Reply with JSON only: {{"within": "yes", "no" or "unsure"}}"""


def context_of(about: str) -> str:
    """What every question is told."""
    return about.strip() or "Nothing is known about the person or the situation beyond the options themselves."


def gathered(act: Mapping[str, Any], context: str, map_ask: compare.MapAsk) -> Tuple[Option, ...]:
    """Step 1: what is held, what ESOI found, other ways and new ideas, each action once."""
    known = sources.merged((*sources.held(act), *sources.found_by_esoi(act)))
    if act.get("closed"):
        return known      # the caller gives the whole list: nothing is thought up beside it
    return compare.deduplicated(sources.merged((*known, *sources.invented(context, known, map_ask))), map_ask)


def standing(act: Mapping[str, Any]) -> Tuple[str, ...]:
    """The ids of what was chosen, which a comparison has to place."""
    return tuple(str(i["id"]) for i in act.get("options") or [] if isinstance(i, Mapping) and i.get("chosen"))


def in_question(act: Mapping[str, Any], found: Sequence[Option]) -> Tuple[Option, ...]:
    """The options this act asks to compare: all of them, or what is new beside what was chosen."""
    asked = {str(i) for i in act.get("to_compare") or []}
    return tuple(o for o in found if o.new or o.id in asked) if standing(act) and asked else tuple(found)


def judged_alone(context: str, among: Sequence[Option], map_ask: compare.MapAsk) -> Tuple[Option, ...]:
    """Each option judged by itself and asked what it takes for granted: two questions that need nothing of each other, so both are asked at once."""
    with ThreadPoolExecutor(max_workers=2) as pool:
        appraised = pool.submit(compare.appraised, context, among, map_ask)
        doubted = pool.submit(compare.assumptions, context, among, map_ask)
        return tuple(dataclasses.replace(one, assumes=other.assumes) for one, other in zip(appraised.result(), doubted.result()))


def best(context: str, among: Sequence[Option], chosen: Sequence[str], map_ask: compare.MapAsk) -> Tuple[Option, ...]:
    """Step 3: each option judged by itself, then against the strongest others; the best few, and what was chosen wherever it stands."""
    judged = judged_alone(context, among, map_ask)
    order = compare.ranked(context, judged, map_ask).options
    top = order[:SHOWN]
    return (*top, *(o for o in order[SHOWN:] if o.id in chosen))


def reasons(context: str, order: Sequence[Option], map_ask: compare.MapAsk) -> List[Dict[str, str]]:
    """Step 4's draft of the reason: why the first comes first, and what would make each other one come first. One left without its reason is not given."""
    name = lambda o: o.text if o.new else o.id      # noqa: E731 -- ESOI knows a held one by its id and a new one by its words
    first, others = order[0], order[1:]
    replies = map_ask([REASON_PROMPT.format(context=context, first=first.text, other=o.text) for o in others])
    said = [(o, parse_json(r)) for o, r in zip(others, replies)]
    said = [(o, str(s.get("why") or "").strip(), str(s.get("first_if") or "").strip()) for o, s in said]
    why = next((w for _, w, _ in said if w), "")
    rest = [{"option": name(o), "first_if": first_if} for o, _, first_if in said if first_if]
    return [{"option": name(first), "why": why}, *rest] if why and rest else []


def compared(act: Mapping[str, Any], context: str, map_ask: compare.MapAsk) -> Mapping[str, Any]:
    """The file of a gather or compare act: the new options, and the best few in order."""
    found = gathered(act, context, map_ask)
    among = in_question(act, found)
    order = best(context, among, standing(act), map_ask) if len(among) > 1 else ()
    given = reasons(context, order, map_ask) if order else []
    new = [{"answer": o.text} for o in found if o.new]
    return {k: v for k, v in (("options", new), ("compare", given)) if v}


def within(text: str, limit: str, ask: Ask) -> bool:
    """Whether doing this clearly stays within the limit the owner stated."""
    return parse_json(ask(LIMIT_PROMPT.format(text=text, limit=limit))).get("within") == "yes"


def chosen_within(act: Mapping[str, Any], ask: Ask) -> Mapping[str, Any]:
    """A choice that was handed over: the option that comes first, when it keeps within the limits. Outside them nothing is chosen, so the owner is asked."""
    limit = str(act.get("limits") or "").strip()
    first = next(iter(sorted((i for i in act.get("options") or [] if i.get("id") and i.get("value")), key=lambda i: i.get("number") or 0)), None)
    return {"choose": str(first["id"])} if first and limit and within(str(first["value"]), limit, ask) else {}


@implementation("understand-next-focus", "compare_then_recommend")
class CompareThenRecommend:
    """Thinks of other ways, takes repeats out, compares by small questions both ways round, and drafts why the first comes first."""
    REQUIRES = ()     # the model call is the one it is given

    def __init__(self, width: int = compare.WIDTH) -> None:
        self.width = width

    def focus(self, act: Mapping[str, Any], ask: Optional[Ask] = None, about: str = "") -> Mapping[str, Any]:
        """The file for ``esoi answer``; see ``FocusJudging``."""
        if ask is None:
            return {}
        if act.get("kind") == "choose-option":
            return chosen_within(act, ask)
        return compared(act, context_of(about), compare.parallel(ask, self.width))
