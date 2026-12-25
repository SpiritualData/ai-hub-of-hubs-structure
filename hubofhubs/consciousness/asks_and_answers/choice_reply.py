"""A reply to what is to be chosen: a number or "show all" is read by code; anything else by one small question whose every part has to stand in their words."""
import json
import re
from dataclasses import dataclass
from typing import Any, Callable, Mapping, Sequence, Tuple

from hubofhubs.consciousness.asks_and_answers import quoting
from hubofhubs.consciousness.asks_and_answers.open_words import Unusable, json_object

NUMBERS = re.compile(r"^\W*(?:(?:option|number|no)\b\.?\s*)?(\d+(?:\s*(?:,|and|&|\+)\s*\d+)*)\W*$", re.I)
SHOW_ALL = re.compile(r"^\W*(?:please\s+)?(?:(?:show|list)(?:\s+me)?\s+(?:all|everything|the\s+(?:rest|others?)|(?:the\s+)?other\s+\d+)(?:\s+(?:of\s+them|the\s+options|options))?|all\s+(?:the\s+)?options)(?:\s+please)?\W*$", re.I)
ORDINALS = ("first", "second", "third", "fourth", "fifth")
COUNTS = ("one", "two", "three", "four", "five")
LITTLE = {"the", "a", "an", "to", "and", "or", "of", "in", "on", "at", "by", "for", "with", "my", "i", "it", "that", "this", "do", "will"}

PROMPT = """A person was shown these options, numbered, and asked what they will do.
{listed}

They reply: "{words}"

Reply with JSON only:
{{"choose": [<the numbers of the options they say they will do>],
"own": "<when they will do something that is not listed: their words for it, copied exactly; else empty>",
"rest": "<whatever else they say beyond which one, such as a time, an amount or a change to it, copied exactly; else empty>",
"reason": "<their words that say why they choose it, copied exactly; empty when they give no reason>"}}
A question, or no decision, leaves "choose" and "own" empty."""


@dataclass(frozen=True)
class Picked:
    """What they chose, by id or in their own words, what else they said, and why in their words."""
    choose: Tuple[str, ...] = ()
    rest: str = ""
    reason: str = ""


def ids_of(numbers: Sequence[int], options: Sequence[Mapping[str, Any]]) -> Tuple[str, ...]:
    """The ids of these numbers; a number that is not shown is no choice."""
    by_number = {o.get("number"): str(o["id"]) for o in options}
    return tuple(by_number[n] for n in numbers if n in by_number)


def shows_all(words: str) -> bool:
    """Whether they ask for the whole list."""
    return bool(SHOW_ALL.match(words))


def bare_numbers(words: str, options: Sequence[Mapping[str, Any]]) -> Tuple[str, ...]:
    """A reply that is only numbers."""
    found = NUMBERS.match(words)
    numbers = [int(n) for n in re.findall(r"\d+", found.group(1))] if found else []
    ids = ids_of(numbers, options)
    return ids if len(ids) == len(numbers) else ()


def named(number: int, text: str, words: str) -> bool:
    """Whether their words point at this option: its number, its place, or a word of it."""
    said = set(quoting.words_of(words).split())
    spoken = {str(number), *((ORDINALS[number - 1], COUNTS[number - 1]) if 0 < number <= len(ORDINALS) else ())}
    stems = lambda words_: {w[:4] for w in words_ - LITTLE}      # noqa: E731 -- "the swimming" means "swim at the pool"
    return bool(said & spoken or stems(said) & stems(set(quoting.words_of(text).split())))


def read(words: str, options: Sequence[Mapping[str, Any]], ask: Callable[[str], str]) -> Picked:
    """What a reply to the options says; empty ``choose`` means it chooses nothing."""
    if bare := bare_numbers(words, options):
        return Picked(bare)
    listed = "\n".join(f"{o.get('number')}. {o.get('text')}" for o in sorted(options, key=lambda o: o.get("number") or 0))
    try:
        said = json_object(ask(PROMPT.format(listed=listed, words=words)))
    except Unusable:
        return Picked()
    texts = {o.get("number"): str(o.get("text")) for o in options}
    numbers = [int(n) for n in said.get("choose") or [] if str(n).isdigit() and int(n) in texts and named(int(n), texts[int(n)], words)]
    quoted = {k: str(said.get(k) or "").strip() for k in ("own", "rest", "reason")}
    quoted = {k: v if quoting.quoted(v, [words]) else "" for k, v in quoted.items()}
    own = () if numbers or not quoted["own"] else (quoted["own"],)
    rest = quoted["rest"] if quoting.words_of(quoted["rest"]) != quoting.words_of(words) or numbers else ""
    return Picked(ids_of(numbers, options) or own, rest, quoted["reason"])
