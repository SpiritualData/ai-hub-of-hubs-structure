"""Choose first, apply second: the order of the steps, the seat's implementation and what a person is shown.

Who does each step: AI gathers and compares, code (an automation) lays out what is shown, the owner chooses unless they handed over the choice within limits they stated, and AI
drafts the answers of applying, which stay drafts until the owner confirms them. Every model call is small and separate, and none is given a whole collection. Without a model call
ESOI's own order stands and the result says it was not compared."""
import dataclasses
from typing import Any, Callable, Mapping, Optional, Sequence, Tuple

from esoi import Lazy, implementation

from hubofhubs.consciousness.judgment_calls.next_focus import apply as applies, compare, decide, options as sources, record as records
from hubofhubs.consciousness.judgment_calls.next_focus.types import Asked, Done, Focus, Interruption, Option, Record
from hubofhubs.consciousness.judgment_calls.next_question.interface import QuestionChoosing

OPERATORS = {"gather": "ai", "compare": "ai", "show": "automation", "choose": "owner", "apply": "ai drafts, the owner confirms"}
Ask = Callable[[str], str]


def facts(one: Any) -> Mapping[str, Any]:
    """An ESOI candidate as Ask the question that matters most reads it."""
    return {"id": one.candidate_id, "kind": one.kind, "certainty": one.certainty, "age_days": one.age_days, "changed_since": one.changed, "unblocks": list(one.unblocks), "rank": one.rank,
            "moves_milestone": one.kind in ("look_back", "take_on"), "effort": one.effort}


def quiet_of(silent: Sequence[Mapping[str, Any]], anything: bool) -> Interruption:
    """Why nothing asks: an answer given today stands for all; it is a rest only when everything rests."""
    if not silent:
        return Interruption(quiet="not_worth_it" if anything else "nothing_open")
    reasons = [str(s.get("quiet") or "") for s in silent]
    why = "answered_today" if "answered_today" in reasons else "resting" if set(reasons) == {"resting"} else "not_worth_it"
    return Interruption(quiet=why, next_at=min((str(s["next_at"]) for s in silent if s.get("quiet") == why and s.get("next_at")), default=""))


def interruption(questions: QuestionChoosing, found: Any, history: Mapping[str, Any], asked: Asked, order: Mapping[str, int] = {}) -> Interruption:
    """The open step ESOI may ask about now, weighed one at a time in the order of the comparison (ESOI's before there is one)."""
    pool = [c for c in found.candidates if c.kind != "do" and not c.set_aside] if asked.invited else list(found.interrupting)
    silent = []
    for one in sorted(pool, key=lambda c: order.get(c.candidate_id, 0)):
        verdict = questions.choose([facts(one)], history, asked.now, asked.invited)
        if verdict.get("question"):
            return Interruption(one, (*([one.needed] if one.needed in ("holds_up", "serves_next") else []), *verdict.get("why", [])))
        silent.append(verdict)
    return quiet_of(silent, bool(found.candidates))


def intents_of(held: Any) -> str:
    """The intents by name, in an order of their own."""
    return "; ".join(sorted(i.name or i.intent_id for i in held.intents))


def facts_of(about: str, held: Any, found: Any) -> str:
    """What is known of the person and the situation: what a choice rests on."""
    lines = [f"What they want: {intents_of(held)}"] if held.intents else []
    if found.priority:
        lines.append(f"Their next priority: {found.priority.text}")
    if about.strip():
        lines.append(f"About the person and their situation: {about.strip()}")
    return "\n".join(lines) or "Nothing is known about the person or the situation beyond the options themselves."


def context_of(known: str, record: Record, reasons: Sequence[str] = (), now: str = "") -> str:
    """What every question is told: the day, the facts, why choices were made here and on their other intents, and what was dropped."""
    elsewhere = [f"Why they chose as they did elsewhere: {r}" for r in sorted(reasons) if str(r).strip()]
    today = [f"Today is {now[:10]}."] if now else []
    return "\n".join((*today, known, *records.line_of_reason(record), *elsewhere, *records.lines_of_dropped(record)))


def known_of(held: Any, found: Any, asked: Asked, record: Record) -> str:
    """What is known when there is no option: the intent, and what each source holds."""
    return (f"What is held: {intents_of(held) or 'no intent is written down'}. ESOI's open steps: {sum(1 for c in found.candidates if not c.set_aside)}. "
            f"Drafted or handed over: {len(asked.options)}. Library solutions searched: {len(asked.library)}. Ways dropped: {len(record.dropped)}. "
            "Say what you want or what is in the way, and it can be compared.")


def gathered(steps: Sequence[Tuple[Any, Option]], held: Any, found: Any, asked: Asked) -> Tuple[Tuple[Option, ...], Tuple[Option, ...]]:
    """Step 1 from what is already held: open steps, what was handed over and the library."""
    purposes = (found.priority.text if found.priority else "", intents_of(held), asked.about)
    return sources.merged((*(o for _, o in steps), *sources.given(asked.options), *sources.from_library(asked.library, purposes)))


def said_will(result: Focus, will: str, steps: Sequence[Tuple[Any, Option]], asked: Asked, context: str, ask: Optional[Ask]) -> Focus:
    """A person who has said what they will do goes straight to apply."""
    one = sources.option(will)
    one = next((o for o in (*(o for _, o in steps), *sources.given(asked.options)) if o.id == one.id), one)
    record = dataclasses.replace(result.record, options=(*(o for o in result.record.options if o.id != one.id), one), about=context)
    done = applies.chosen(record, one.id, asked.said_words or will, asked.now, "owner", ask, asked.about)
    return dataclasses.replace(result, record=done.record, apply=done.apply)


def compared(result: Focus, within: Tuple[Option, ...], beyond: Tuple[Option, ...], context: str, steps: Sequence[Tuple[Any, Option]], map_ask: Optional[compare.MapAsk],
             ask: Optional[Ask]) -> Focus:
    """Steps 3 and 4: compare and recommend; with no model ESOI's order stands."""
    if map_ask is None:
        place = {o.id: n for n, (_, o) in enumerate(steps)}
        ranking = compare.Ranking(tuple(sorted(within, key=lambda o: (place.get(o.id, len(place)), o.id))), {})
    else:
        ranking = compare.ranked(context, compare.assumptions(context, compare.appraised(context, within, map_ask), map_ask), map_ask)
    found = decide.recommendation_of(context, ranking, beyond, ask)
    return dataclasses.replace(result, recommendation=found, record=decide.kept_with(result.record, found, (*ranking.options, *beyond), context))


def chosen_by_ai(result: Focus, asked: Asked, ask: Optional[Ask]) -> Focus:
    """AI chooses only when the owner handed over the choice and the recommendation keeps within their limits."""
    if not (asked.handed and result.recommendation and applies.within_limits(result.recommendation.option, asked.handed, ask)):
        return result
    done = applies.chosen(result.record, result.recommendation.option.id, str(asked.handed.get("words", "")), asked.now, "ai", ask, asked.about)
    return dataclasses.replace(result, record=done.record, apply=done.apply)


def choose_first(questions: QuestionChoosing, situation: Any, history: Mapping[str, Any], record: Record, asked: Asked, ask: Optional[Ask], width: int = compare.WIDTH) -> Focus:
    """The flow: gather, remove repeats, compare, recommend, leave the choice to its owner and hand the chosen one alone to apply."""
    held, found = sources.next_focus_of(situation, asked.now)
    asked = dataclasses.replace(asked, now=asked.now or held.now)
    now_asks = interruption(questions, found, history, asked)
    result = Focus(found=found, candidate=now_asks.candidate, why=now_asks.why, quiet=now_asks.quiet, next_at=now_asks.next_at, record=record)
    if not asked.invited and now_asks.candidate is None:
        return result
    steps = sources.planned(found, held)
    known = facts_of(asked.about, held, found)
    context = context_of(known, record, asked.reasons, asked.now)
    map_ask = compare.parallel(ask, width) if ask else None
    will = asked.will or applies.decided(asked.said_words, ask)
    if will:
        return said_will(result, will, steps, asked, known, ask)
    within, beyond = gathered(steps, held, found, asked)
    if record.choice or record.recommended:
        result, holds = decide.standing_of(result, within, known, context, map_ask, ask)
        if holds:
            return result
    if map_ask and asked.ideas:
        within, more = sources.merged((*within, *sources.invented(context, within, map_ask)))
        beyond = (*beyond, *more)
    within = decide.without_dropped(within, result.record, context, ask)
    if map_ask:
        within = compare.deduplicated(within, map_ask)
    if not within:
        return dataclasses.replace(result, known=known_of(held, found, asked, result.record))
    if len(within) == 1:
        return dataclasses.replace(result, record=dataclasses.replace(result.record, options=within), apply=applies.applying(within[0], "", asked.about, ask),
                                   known="This is the only option there is, so there is nothing to compare it with.")
    result = compared(result, within, beyond, context, steps, map_ask, ask)
    result = dataclasses.replace(result, record=dataclasses.replace(result.record, about=known))
    place = {o.id: n for n, o in enumerate(result.record.options)}
    again = interruption(questions, found, history, asked, {c.candidate_id: place.get(o.id, len(place)) for c, o in steps})
    result = dataclasses.replace(result, candidate=again.candidate, why=again.why, quiet=again.quiet, next_at=again.next_at)
    return chosen_by_ai(result, asked, ask)


def lines_of_standing(result: Focus) -> list:
    """What stands, in lines."""
    standing = result.standing
    if standing is None:
        return []
    return [standing.why, *(f"New since then, and it would beat your choice: {o.text}. Your choice stays unless you change it." for o in standing.would_beat)]


def lines_of_recommendation(result: Focus) -> list:
    """The recommendation, in lines."""
    found = result.recommendation
    if found is None:
        return []
    lines = [f"Recommended: {found.option.text}", f"Why: {found.reason}", f"Second: {found.runner_up.text}. {found.runner_up_reason}",
             *([f"The second comes first if: {found.runner_up_first_if}"] if found.runner_up_first_if else []),
             *([f"It assumes {found.option.assumes}."] if found.option.assumes else []),
             f"Compared with {found.compared} other option{'' if found.compared == 1 else 's'}" + (f" ({found.compared_by})." if found.compared_by != "model" else "."),
             "The best few:", *(f"  {n}. {o.text} [{o.group}]" for n, o in enumerate(found.best, 1))]
    if found.more:
        lines.append(f"{found.more} more, shown if you ask.")
    if found.question:
        lines.append(f"One question, since the answer could change this: {found.question.question}")
    return [*lines, *([] if result.apply else ["You choose."])]


def lines_of_apply(result: Focus) -> list:
    """What happens next for the chosen one, in lines."""
    if result.apply is None:
        return []
    draft = result.apply.draft
    return [f"Next, only for what was chosen: {result.apply.option.text}", *([f"{draft.question} Suggested: {draft.answer} (a draft until you confirm it)"] if draft else [])]


def show(result: Focus) -> str:
    """What the person is shown, laid out by code."""
    return "\n".join(filter(None, [result.again, *lines_of_standing(result), *lines_of_recommendation(result), *lines_of_apply(result), result.known]))


@implementation("understand-next-focus", "compare_then_recommend")
class CompareThenRecommend:
    """Gathers options from every source, compares them by small questions and code, recommends one and leaves the choice to its owner."""
    REQUIRES = ()     # the seat it is handed; the model call is the one it is given

    def __init__(self, questions: Lazy[QuestionChoosing], width: int = compare.WIDTH) -> None:
        self.questions, self.width = questions, width

    def focus(self, situation: Any, history: Mapping[str, Any] = {}, now: str = "", invited: bool = False, ask: Optional[Ask] = None, about: str = "", options: Sequence[Any] = (),
              library: Sequence[Mapping[str, Any]] = (), record: Any = None, said_words: str = "", will: str = "", handed: Optional[Mapping[str, Any]] = None,
              ideas: bool = True, reasons: Sequence[str] = ()) -> Focus:
        """Steps 1 to 6."""
        asked = Asked(str(about or ""), tuple(options), tuple(library), said_words, will, dict(handed) if handed else None, ideas, tuple(reasons), now, invited)
        return choose_first(self.questions, situation, history or {}, records.record_of(record), asked, ask, self.width)

    def choose(self, record: Any, option_id: str, words: str, now: str = "", ask: Optional[Ask] = None, about: str = "", reason: str = "") -> Done:
        """Record the owner's choice with their words and hand that one alone to apply."""
        return applies.chosen(records.record_of(record), option_id, words, now, "owner", ask, about, reason)

    def look_back(self, record: Any, worked: Optional[bool] = None, right: Optional[bool] = None, words: str = "", now: str = "") -> Done:
        """Step 7: did it work, and was it the right choice."""
        return records.looked_back(records.record_of(record), worked, right, words, now)

    def drop_way(self, record: Any, option_id: str, tried: str, over: str, brings_back: str, now: str = "") -> Done:
        """Drop a way, with what was tried, over which range and what would bring it back."""
        return records.dropped_way(records.record_of(record), option_id, tried, over, brings_back, now)

    def show(self, result: Focus) -> str:
        """What the person is shown."""
        return show(result)

    def learned(self, history: Mapping[str, Any], candidate_id: str, kind: str, outcome: str, now: str) -> Mapping[str, Any]:
        """The history with one more outcome of a question."""
        return self.questions.learned(history, candidate_id, kind, outcome, now)
