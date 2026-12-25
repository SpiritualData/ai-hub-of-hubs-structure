"""Step 5, choose and hand over: what the person already decided, whether the choice was handed to AI, and the chosen option alone with AI's draft of its answer."""
import dataclasses
from typing import Any, Callable, Mapping, Optional

from hubofhubs.consciousness.judgment_calls.next_focus import record as records
from hubofhubs.consciousness.judgment_calls.next_focus.types import Apply, Choice, Done, Draft, Option, Record
from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json, quoted
from hubofhubs.intelligence.critical_thinking.esoi_application.application_drafts import input_facts

Ask = Callable[[str], str]

SAID_PROMPT = """A person said: "{said}"

Do these words say which thing the person has already decided they will do next? Wishing, wondering or listing problems is not deciding.
Reply with JSON only: {{"decided": true or false, "quote": "<the exact words that say it>", "what": "<what they will do, short, beginning with a verb>"}}"""

LIMIT_PROMPT = """Doing this: {text}

A limit the person set: {limit}

Does doing it stay within that limit? Say yes only when it clearly does.
Reply with JSON only: {{"within": "yes", "no" or "unsure"}}"""


def decided(words: str, ask: Optional[Ask]) -> str:
    """What the person has already said they will do, when their own words say it; "" otherwise."""
    if not str(words or "").strip() or ask is None:
        return ""
    got = parse_json(ask(SAID_PROMPT.format(said=words)))
    return str(got.get("what") or "").strip() if got.get("decided") is True and quoted(got.get("quote"), words) else ""


def within_limits(one: Option, handed: Mapping[str, Any], ask: Optional[Ask]) -> bool:
    """Whether the owner handed over the choice in words, with limits they stated, and this option keeps within every one."""
    limits, most = [str(x) for x in handed.get("limits") or () if str(x).strip()], handed.get("max_minutes")
    if not str(handed.get("words") or "").strip() or not (limits or most):
        return False
    if most and not (one.minutes is not None and one.minutes <= most):
        return False
    return all(ask is not None and parse_json(ask(LIMIT_PROMPT.format(text=one.text, limit=limit))).get("within") == "yes" for limit in limits)


def drafted(one: Option, words: str, about: str, ask: Ask) -> Optional[Draft]:
    """AI's draft of the answer to the option's application question, by the hub's drafting of an input."""
    row: dict = {}
    try:
        input_facts({"name": one.text, "purpose": one.note, "application_question": one.question}, "\n".join(filter(None, [about, words])), "",
                    [{"name": "application_answer", "what": one.question}], {}, ask, row)
    except ValueError:
        return None
    answer = str((row.get("application_answer") or {}).get("suggested_value") or "").strip()
    return Draft(one.question, answer) if answer else None


def applying(one: Option, words: str = "", about: str = "", ask: Optional[Ask] = None) -> Apply:
    """The chosen option alone, ready to apply."""
    return Apply(one, words, drafted(one, words, about, ask) if ask is not None and one.question else None)


def chosen(record: Record, option_id: str, words: str, now: str = "", by: str = "owner", ask: Optional[Ask] = None, about: str = "", reason: str = "") -> Done:
    """Record a choice with its words and hand that option alone to apply. An owner's choice needs their own words; they are never filled in for them."""
    one = records.option_of(record, option_id)
    if one is None:
        return Done(False, record, "that option is not in this record")
    if not str(words or "").strip():
        return Done(False, record, "a choice is recorded with the owner's own words")
    drafted_reason = record.reason if option_id == record.recommended else ""
    record = dataclasses.replace(record, choice=Choice(option_id, words, now, by, reason=reason.strip() or drafted_reason,
                                                       reason_by="owner" if reason.strip() else "ai" if drafted_reason else ""))
    return Done(True, record, apply=applying(one, words, about or record.about, ask))
