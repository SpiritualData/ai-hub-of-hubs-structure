"""One narrow call that reads a drafted reply as the person would, beside what it was written from: is every part of the message answered, and is each claim what the material says?

A writer holding thirty rules drops one now and then, a different one each time, and no rule added to it changes that. A reader with two questions finds the dropped part, and the
writer is told only that (``short_reply``). It names faults and never writes the reply. A claim is wrong only by words that stand in what the reply was written from: code looks the quoted
words up, so "nothing in the records says so" is no fault. A reading that fails or cannot be read finds nothing: the draft stands."""
import logging
import re
from typing import Any, Callable, List, Optional

from hubofhubs.intelligence.critical_thinking.goal_completion.critical_data import parsed

log = logging.getLogger("hubofhubs.second_reading")
MATERIAL_CHARS = 120000        # what the writer was given, whole: a reader shown part of it takes the rest for made up
CONVERSATION_CHARS = 2500
MOST_FAULTS = 4
LEAST_QUOTED = 8

READ_PROMPT = """You check a reply before a person reads it. You do not write it. Most replies are right: report only a fault you can show with words from below.

What the reply was written from:

{material}

{conversation}Today: {today}

The person's message:
{message}

The reply:
{reply}

1. "asks": each separate thing the message asks for. "answered" is false only when the reply leaves it out and does not say why. Asked for help to choose, the reply says which one it would take and why. Asked to answer,
tell or write to someone, the reply is the words to that person. A form asked for (a language, only a number, one line) is kept by the whole reply. Something the reply says is not recorded, or cannot be done here, is answered.
2. "wrong": each claim in the reply that what it was written from contradicts, or says of something else: a date that moved for one thing told as the date of another (a delivery that moved is not a launch that moved), a number aimed for told
as a number reached, a count of days or weeks that the two dates do not give (count them), something reported as done, saved or answered that nothing shows. Copy the
words of both sides exactly as they stand. A claim you only cannot find is not a fault. General knowledge
and advice offered as advice are not claims about the records. A shorter wording, a rounded figure or a date written another way is not a fault, nor is what the reply calls the person
or a thing (part of a name, a short name) when it is clear who or what is meant.

3. "looked": each sentence of the reply that says a look at their calendar, records or messages found nothing (no conflict, nothing planned, nothing waiting), with the words above that show that very thing was read; "" when it was not read.

Reply with JSON only: {{"asks": [{{"part": "<it, in a few words>", "answered": true or false}}], "looked": [{{"reply_says": "<the sentence>", "read_shows": "<words copied from above, or empty>"}}], "wrong": [{{"reply_says": "<its words>", "material_says": "<the words that show it is wrong, copied word for word>"}}]}}"""


class Fault(str):
    """One fault, in words the writer can act on. ``quoted``: the words of the reply it lies in, "" when it lies in what the reply leaves out.
    ``unread``: the words tell of a look nobody made, so the reply is right without them."""
    quoted = ""
    unread = False

    @classmethod
    def in_words(cls, said: str, quoted: str, unread: bool = False) -> "Fault":
        fault = cls(said)
        fault.quoted, fault.unread = quoted, unread
        return fault


def plain_words(text: Any) -> str:
    return " ".join(re.findall(r"\w+", str(text or "").lower()))


def stands_in(quoted: Any, source: str) -> bool:
    """Whether every part of a quotation (parts are joined by "...") stands in ``source``, whatever its punctuation and case."""
    parts = [plain_words(p) for p in re.split(r"\.{3}|\u2026", str(quoted or ""))]
    parts = [p for p in parts if p]
    return sum(map(len, parts)) >= LEAST_QUOTED and all(p in source for p in parts)


STEP_PROMPT = """What the assistant knows of the person:

{material}

It is about to tell them: "{step}"

Does what it knows name the thing it tells them to do (as a goal, a practice, a booking or meeting that exists or is regularly made, or something someone told them to do or that they may do)? A thing that only follows from it, such as seeing someone who once
gave advice, is not named.
Reply with JSON only: {{"tells": "<what it tells them to do, in a few words>", "words": "<the words above that name that thing, copied, or empty>", "named": true or false}}"""


def step_not_theirs(ask: Optional[Callable[[str], str]], *, step: str, material: str) -> List[str]:
    """[] when the records name the step a reply tells the person to take (or there is no ``ask``, or no readable answer); else the fault, in words its writer can act on."""
    if ask is None or not str(step or "").strip():
        return []
    try:
        said: Any = parsed(ask(STEP_PROMPT.format(material=str(material or "").strip()[:MATERIAL_CHARS], step=str(step).strip())))
    except Exception as error:  # noqa: BLE001 -- a check that fails never costs the person their reply
        log.info("step reading skipped: %s: %s", type(error).__name__, error)
        return []
    if not isinstance(said, dict) or said.get("named") is not False:
        return []
    return [f"nothing in their records says to do this: {said.get('tells') or step}. Tell them to do something the records name as a goal, a practice or what they may still do"]


def faults_in(ask: Optional[Callable[[str], str]], *, message: str, reply: str, material: str, today: str, conversation: str = "") -> List[str]:
    """The faults of ``reply``, each in words its writer can act on; [] when there is none, no ``ask`` (a prompt to text), or no readable answer."""
    if ask is None or not str(reply or "").strip():
        return []
    before = str(conversation or "").strip()[-CONVERSATION_CHARS:]
    try:
        said: Any = parsed(ask(READ_PROMPT.format(material=str(material or "").strip()[:MATERIAL_CHARS] or "(nothing but the conversation)", message=str(message or "").strip(), reply=str(reply).strip(), today=today,
                                                  conversation=f"The conversation before it:\n{before}\n\n" if before else "")))
    except Exception as error:  # noqa: BLE001 -- a check that fails never costs the person their reply
        log.info("second reading skipped: %s: %s", type(error).__name__, error)
        return []
    if not isinstance(said, dict):
        return []
    asks, wrong, looked = said.get("asks"), said.get("wrong"), said.get("looked")
    source = plain_words(f"{material} {before} {message} {today}")
    found = [f"it does not answer this part of the message: {row['part']}" for row in (asks if isinstance(asks, list) else []) if isinstance(row, dict) and row.get("answered") is False and row.get("part")]
    found += [Fault.in_words(f"it says \"{row['reply_says']}\", and nothing it was written from looked there: leave that out", str(row["reply_says"]), unread=True) for row in (looked if isinstance(looked, list) else [])
              if isinstance(row, dict) and row.get("reply_says") and row.get("read_shows") == "" and stands_in(row["reply_says"], plain_words(reply))]
    found += [Fault.in_words(f"it says \"{row['reply_says']}\", but the material says \"{row['material_says']}\"", str(row["reply_says"])) for row in (wrong if isinstance(wrong, list) else [])
              if isinstance(row, dict) and row.get("reply_says") and stands_in(row.get("material_says"), source)]
    return found[:MOST_FAULTS]
