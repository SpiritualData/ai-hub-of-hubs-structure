"""Steps 4 and 6 of the flow: what is recommended with its reason and at most one question, and what stands when it is asked again."""
import dataclasses
from typing import Any, Callable, Mapping, Optional, Sequence, Tuple

from hubofhubs.consciousness.judgment_calls.next_focus import compare, record as records
from hubofhubs.consciousness.judgment_calls.next_focus.types import Focus, Option, Question, Recommendation, Record, Standing
from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json

Ask = Callable[[str], str]
BEST_SHOWN = 3
CLOSE = 0.5      # a second within this many comparisons of the first is near enough for one answer to change the choice

REASON_PROMPT = """{context}

Recommended to do next: {first}
Second: {second}

Using only what is written above, say in one plain sentence each, to the person as "you": why the recommended one is better to do now than the second, and why the second came second; then what, if it were true, would make the second come first. Invent nothing.
Reply with JSON only: {{"why": "...", "why_second": "...", "second_first_if": "<a short clause, or empty>"}}"""

QUESTION_PROMPT = """{context}

Two things are nearly equal:
1. {first}
2. {second}

Is there ONE thing about this person or situation that is NOT written above and whose answer would decide between them? Ask it as a short yes or no question to the person.
Reply with JSON only: {{"question": "<the question, or empty when no answer would change which is better>", "if_yes": <1 or 2>, "if_no": <1 or 2>}}"""

HOLDS_PROMPT = """A person chose to do this: {chosen}

What was known then:
{before}

What is known now:
{now}

Does the change mean that choice no longer holds (it can no longer be done, it is already done, or what it was for is gone)? A new possibility alone does not.
Reply with JSON only: {{"holds": true or false, "what": "<what changed, in a few words>"}}"""

BACK_PROMPT = """A way was dropped: {text}
What would bring it back: {brings_back}

What is known now:
{now}

Has what would bring it back happened, according to what is written?
Reply with JSON only: {{"happened": true or false}}"""


def reasons_for(context: str, first: Option, second: Option, ask: Ask) -> Tuple[str, str, str]:
    """Why the first, why the second came second and when it would come first, in the model's words; "" where it says nothing."""
    got = parse_json(ask(REASON_PROMPT.format(context=context, first=first.text, second=second.text)))
    why, why_second, first_if = (" ".join(str(got.get(k) or "").replace("\u2014", ", ").split()) for k in ("why", "why_second", "second_first_if"))
    return why, why_second, first_if


def question_for(context: str, first: Option, second: Option, ask: Ask) -> Optional[Question]:
    """One question, only when the two are close and its two answers lead to different choices."""
    if not (second.can and first.points - second.points <= CLOSE):
        return None
    got = parse_json(ask(QUESTION_PROMPT.format(context=context, first=first.text, second=second.text)))
    text = str(got.get("question") or "").strip()
    if not text.endswith("?") or {got.get("if_yes"), got.get("if_no")} != {1, 2}:
        return None
    pick = {1: first.id, 2: second.id}
    return Question(text, pick[got["if_yes"]], pick[got["if_no"]])


def recommendation_of(context: str, ranking: compare.Ranking, beyond: Sequence[Option], ask: Optional[Ask]) -> Recommendation:
    """The first of a ranking with its reason, the second, the counts, the best few and how many more. With no model the order was not compared, and it says so."""
    first, second = ranking.options[0], ranking.options[1]
    won = sum(1 for winner in ranking.results.values() if winner == first.id)
    compared = sum(1 for pair in ranking.results if first.id in pair)
    why, why_second, first_if = reasons_for(context, first, second, ask) if ask else ("", "", "")
    why = why or (f"It came first: better in {won} of {compared} comparisons." if ask else "It comes first in ESOI's order of what is open.")
    everything = (*ranking.options, *beyond)
    return Recommendation(first, why, second, why_second or "It came second in the same comparisons.", compared, everything[:BEST_SHOWN], max(0, len(everything) - BEST_SHOWN),
                          question_for(context, first, second, ask) if ask else None, "model" if ask else "not compared: no model call was given", first_if)


def kept_with(record: Record, found: Recommendation, options: Sequence[Option], context: str) -> Record:
    """The record that holds a fresh recommendation, with nothing chosen yet."""
    return dataclasses.replace(record, options=tuple(options), recommended=found.option.id, reason=found.reason, runner_up=found.runner_up.id,
                               runner_up_reason=found.runner_up_reason, compared=found.compared, about=context, choice=None)


def no_longer_holds(record: Record, known: str, ask: Optional[Ask]) -> str:
    """Why what stands no longer can, from the record or from what changed; "" when it holds."""
    ended = records.ended_because(record)
    current = records.current_of(record)
    if ended or ask is None or current is None or not record.about or known == record.about:
        return ended
    got = parse_json(ask(HOLDS_PROMPT.format(chosen=current.text, before=record.about, now=known)))
    return (str(got.get("what") or "").strip() or "what it rested on has changed") if got.get("holds") is False else ""


def beating(context: str, current: Option, fresh: Sequence[Option], map_ask: compare.MapAsk) -> Tuple[Tuple[Option, ...], Tuple[Option, ...]]:
    """``(judged, would_beat)`` of the new options: each compared with what stands, and only a winner both ways round would beat it."""
    standing, *judged = compare.assumptions(context, compare.appraised(context, [current, *fresh], map_ask), map_ask)
    winners = compare.duels(context, [(standing, o) for o in judged], map_ask)
    return tuple(judged), tuple(o for o, winner in zip(judged, winners) if o.can and not o.assumes and winner == o.id)


def standing_of(result: Focus, have: Sequence[Option], known: str, context: str, map_ask: Optional[compare.MapAsk], ask: Optional[Ask]) -> Tuple[Focus, bool]:
    """``(result, holds)``: what stands, with why and only the new options that would beat it; or, when it no longer holds, the result says why it is asked again."""
    record = result.record
    current = records.current_of(record)
    ended = no_longer_holds(record, known, ask)
    if current is None or ended:
        again = f"Your choice from {records.day(record.choice.at)} no longer holds: {ended}." if record.choice and ended else (f"Asking again because {ended}." if ended else "")
        return dataclasses.replace(result, again=again, record=dataclasses.replace(record, choice=None, recommended="")), False
    fresh = [o for o in have if o.id not in records.options_known(record)]
    judged, would_beat = beating(context, current, fresh, map_ask) if fresh and map_ask else ((), ())
    record = dataclasses.replace(record, options=(*record.options, *judged), about=known)
    return dataclasses.replace(result, record=record, standing=Standing(current, record.choice, records.why_of(record), would_beat)), True


def without_dropped(within: Sequence[Option], record: Record, context: str, ask: Optional[Ask]) -> Tuple[Option, ...]:
    """The options without the dropped ways, unless what would bring one back has happened."""
    out = {d.option_id for d in record.dropped if ask is None or parse_json(ask(BACK_PROMPT.format(text=d.text, brings_back=d.brings_back, now=context))).get("happened") is not True}
    return tuple(o for o in within if o.id not in out)
