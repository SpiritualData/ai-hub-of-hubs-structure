"""Gather: the options of an ESOI act, and other ways and new ideas that differ in kind. ESOI finds what is written down (lines, planned steps, solutions of a library);
what nobody has written is asked of the model one at a time, each new idea through a lens of its own."""
import hashlib
from typing import Any, Callable, List, Mapping, Sequence, Tuple

from hubofhubs.consciousness.judgment_calls.next_focus.types import Option
from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json

SOURCES = ("planned", "drafted", "library", "another_way", "new")
ANOTHER_WAYS = 2      # for how many of the leading options another way is asked
LIBRARY = 5           # how many of the solutions ESOI finds are compared

#: One lens for each kind of answer a plan tends to leave out.
LENSES = (
    "making the problem or the need go away, so that less has to be done at all",
    "getting another person, a service or a tool to do it or part of it",
    "a very small version that can be done today and shows whether the rest is worth doing",
    "changing the surroundings, the time or the order of the day, so that it happens with less effort",
    "dealing first with what is most likely getting in the way",
)

IDEA_PROMPT = """{context}

Already listed (do not repeat any of these in other words):
{listed}

Name ONE thing this person could do now that works by {lens}. It must be concrete, something they can start in their situation, and said in one short sentence that begins with a verb.
Reply with JSON only: {{"option": "<the sentence, or empty when nothing of this kind makes sense here>"}}"""

WAY_PROMPT = """{context}

One thing already considered: {text}

Name ONE other way of getting what that is for, which works differently and not only in a detail such as the time or the amount. One short sentence that begins with a verb.
Reply with JSON only: {{"option": "<the sentence, or empty when there is no other way here>"}}"""


def words(text: Any) -> str:
    """The words of a text without case or punctuation."""
    return " ".join("".join(c if c.isalnum() else " " for c in str(text or "").casefold()).split())


def option(text: str, source: str = "drafted", **more: Any) -> Option:
    """A new option from its words, so that the same words are the same option."""
    text = " ".join(str(text or "").replace("\u2014", ", ").replace("\u2013", ", ").split())
    more.setdefault("new", True)
    return Option(more.pop("id", "") or hashlib.sha1(words(text).encode()).hexdigest()[:10], text, source, **more)


def held(act: Mapping[str, Any]) -> Tuple[Option, ...]:
    """The options ESOI holds, under its ids."""
    return tuple(option(str(i.get("value")), "planned" if i.get("kind") == "planned" else "drafted", id=str(i["id"]), new=False)
                 for i in act.get("options") or [] if isinstance(i, Mapping) and i.get("id") and words(i.get("value")))


def found_by_esoi(act: Mapping[str, Any]) -> Tuple[Option, ...]:
    """The solutions ESOI found that may serve, each as something to do."""
    here = act.get("solutions_here")
    rows = list(here.values())[:LIBRARY] if isinstance(here, Mapping) else []
    return tuple(option(str(s["name"]), "library", note=str(s.get("purpose") or "")) for s in rows if isinstance(s, Mapping) and words(s.get("name")))


def one_said(reply: str, source: str) -> Tuple[Option, ...]:
    """The option a reply names, if it names one."""
    text = str(parse_json(reply).get("option") or "").strip()
    return (option(text, source),) if len(words(text).split()) >= 2 else ()


def invented(context: str, known: Sequence[Option], map_ask: Callable[[Sequence[str]], List[str]]) -> Tuple[Option, ...]:
    """Other ways of the leading options and new ideas, one small question each."""
    listed = "\n".join(f"- {o.text}" for o in known[:12]) or "- nothing yet"
    lead = [o for o in known if o.source in ("planned", "drafted")][:ANOTHER_WAYS]
    prompts = [("another_way", WAY_PROMPT.format(context=context, text=o.text)) for o in lead]
    prompts += [("new", IDEA_PROMPT.format(context=context, listed=listed, lens=lens)) for lens in LENSES]
    replies = map_ask([p for _, p in prompts])
    return tuple(o for (source, _), reply in zip(prompts, replies) for o in one_said(reply, source))


def merged(found: Sequence[Option]) -> Tuple[Option, ...]:
    """One of each wording, the first given kept."""
    by_words = {}
    for one in found:
        by_words.setdefault(words(one.text), one)
    return tuple(by_words.values())
