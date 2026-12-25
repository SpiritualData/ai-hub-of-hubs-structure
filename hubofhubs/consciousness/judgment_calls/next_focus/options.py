"""Gather: the options of an ESOI act, and other ways and new ideas that differ in kind. ESOI finds what is written down (lines, planned steps, solutions of a library);
what nobody has written is asked of the model one at a time, each new idea through a lens of its own."""
import hashlib
from typing import Any, Callable, List, Mapping, Sequence, Tuple

from hubofhubs.consciousness.judgment_calls.next_focus.types import Option
from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

SOURCES = ("planned", "drafted", "library", "another_way", "new")
ANOTHER_WAYS = 2      # for how many of the leading options another way is asked
LIBRARY = 5           # how many of the solutions ESOI finds are compared
LENS_COUNT = 5            # one lens for each kind of answer a plan tends to leave out (the recorded parts next_focus_lens_1 and on)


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
    listed = "\n".join(f"- {o.text}" for o in known[:12]) or brief_text("next_focus_nothing_listed")
    lead = [o for o in known if o.source in ("planned", "drafted")][:ANOTHER_WAYS]
    prompts = [("another_way", brief_text("next_focus_way", {"context": context, "text": o.text})) for o in lead]
    prompts += [("new", brief_text("next_focus_idea", {"context": context, "listed": listed, "lens": brief_text(f"next_focus_lens_{n}")})) for n in range(1, LENS_COUNT + 1)]
    replies = map_ask([p for _, p in prompts])
    return tuple(o for (source, _), reply in zip(prompts, replies) for o in one_said(reply, source))


def merged(found: Sequence[Option]) -> Tuple[Option, ...]:
    """One of each wording, the first given kept."""
    by_words = {}
    for one in found:
        by_words.setdefault(words(one.text), one)
    return tuple(by_words.values())
