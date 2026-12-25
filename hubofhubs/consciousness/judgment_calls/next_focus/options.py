"""Step 1, gather: options from every source. It is also the one seam to ESOI.

ESOI (0.20) holds no definition of an option yet. Until it does, everything this flow takes from ESOI is read here and only here: the steps already open (``esoi.next_focus``) and
the solutions of a library (Find an applicable solution). Lines already drafted, work planned elsewhere and ways the caller knows are handed over as ``options``. Other ways and new
ideas are asked of the model one at a time, each new idea through a lens of its own, so they differ in kind and not only in detail."""
import dataclasses
import hashlib
from typing import Any, Callable, Dict, List, Mapping, Sequence, Tuple

import esoi

from hubofhubs.consciousness.judgment_calls.next_focus.types import Choice, Option
from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json

SOURCES = ("planned", "drafted", "library", "another_way", "new")
PER_SOURCE = {"planned": 8, "drafted": 6, "library": 4, "another_way": 2, "new": 5}
FILLED = ("question", "solution_id", "intent_id", "note")
ON_A_SOLUTION = ("do", "answer", "confirm", "revisit", "take_on")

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
    """An option from its words."""
    text = " ".join(str(text or "").replace("\u2014", ", ").replace("\u2013", ", ").split())
    named = {f.name for f in dataclasses.fields(Option)} - {"id", "text", "source"}
    return Option(hashlib.sha1(words(text).encode()).hexdigest()[:10], text, source if source in SOURCES else "drafted", **{k: v for k, v in more.items() if k in named and v not in (None, "")})


def joined(held: Option, other: Option) -> Option:
    """One option that keeps what either of two with the same words knew."""
    more = {k: getattr(other, k) for k in FILLED if not getattr(held, k) and getattr(other, k)}
    if held.minutes is None and other.minutes is not None:
        more["minutes"] = other.minutes
    return dataclasses.replace(held, **more)


def merged(found: Sequence[Option]) -> Tuple[Tuple[Option, ...], Tuple[Option, ...]]:
    """``(within, beyond)``: one of each, ordered by source and words alone and cut to what each source may bring; what is beyond is kept, never lost."""
    by_id: Dict[str, Option] = {}
    for one in sorted(found, key=lambda o: (SOURCES.index(o.source), o.id, o.text)):
        if words(one.text):
            by_id[one.id] = joined(by_id[one.id], one) if one.id in by_id else one
    within: List[Option] = []
    beyond: List[Option] = []
    count: Dict[str, int] = {}
    for one in by_id.values():
        count[one.source] = count.get(one.source, 0) + 1
        (within if count[one.source] <= PER_SOURCE[one.source] else beyond).append(one)
    return tuple(within), tuple(dataclasses.replace(o, compared=False) for o in beyond)


def given(rows: Sequence[Any]) -> Tuple[Option, ...]:
    """What the caller hands over: text, or ``{"text", "source", ...}``; with no source it is a drafted line."""
    out = []
    for row in rows or ():
        row = {"text": row} if isinstance(row, str) else dict(row)
        out.append(option(row.pop("text", ""), row.pop("source", "drafted"), **row))
    return tuple(out)


def next_focus_of(situation: Any, now: str = "") -> Tuple[Any, Any]:
    """ESOI's situation and what it finds open, as ``(held, found)``."""
    held = esoi.next_focus.situation(situation)
    held = dataclasses.replace(held, now=held.now or now)
    return held, esoi.next_focus.next_focus(held)


def solution_of(one: Any, held: Any) -> Tuple[Any, Any]:
    """The intent and the solution an open step of ESOI is about."""
    intent = next((i for i in held.intents if i.intent_id == one.intent_id), None)
    return intent, next((s for s in [*(intent.solutions if intent else ()), *held.offers] if s.solution_id == one.solution_id), None)


def said(one: Any, held: Any) -> str:
    """One of ESOI's open steps in words, from the names the situation gives."""
    intent, solution = solution_of(one, held)
    asked = next((i.question for i in (solution.inputs if solution else ()) if i.name in one.waits_on[:1]), "") or (solution.question if solution else "")
    reach = next((m.sentence for m in (solution.milestones if solution else ()) if m.key == one.milestone), "")
    what = {"specify": f"its specification lacks: {one.lack.replace('_', ' ')}", "look_back": f"say whether this was reached: {reach}", "take_on": f"take on this solution, toward: {reach}",
            "do": "carry on with the work planned"}.get(one.kind) or f"answer: {asked}"
    return f"{(solution.name or solution.solution_id) if solution else ''} ({(intent.name or intent.intent_id) if intent else ''}): {what}".strip()


def planned(found: Any, held: Any) -> Tuple[Tuple[Any, Option], ...]:
    """Each open step ESOI finds and its owner did not put aside, with its option. A step on a named solution reads as that solution: what it waits on is a note."""
    out = []
    for one in found.candidates:
        if not one.set_aside:
            _, solution = solution_of(one, held)
            named = solution.name if solution is not None and one.kind in ON_A_SOLUTION else ""
            out.append((one, option(named or said(one, held), "planned", question=solution.question if solution is not None else "", solution_id=one.solution_id,
                                    intent_id=one.intent_id, note=said(one, held) if named else "")))
    return tuple(out)


def found_in_library(by_id: Mapping[str, Mapping[str, Any]], purposes: Sequence[str]) -> Tuple[str, ...]:
    """The ids Find an applicable solution ranks best for each purpose, taken in turn until the cap: what one wording misses another finds."""
    from esoi.understanding.find_applicable_solution import find_applicable
    from hubofhubs.intelligence.subconscious.find_applicable_solution.adopt import adopt_finder
    adopt_finder()
    rows = [{"kind": "solution", "title": e.get("name", ""), **e, "id": i} for i, e in by_id.items()]
    ranked = [[c["id"] for c in find_applicable.find(rows, p, count=PER_SOURCE["library"])] for p in purposes if p.strip()]
    turns = [i for place in range(PER_SOURCE["library"]) for one in ranked for i in one[place:place + 1]]
    return tuple(dict.fromkeys(i for i in turns if i in by_id))[:PER_SOURCE["library"]]


def from_library(entries: Sequence[Mapping[str, Any]], purposes: Sequence[str]) -> Tuple[Option, ...]:
    """The few solutions of a library most likely to apply; a whole library is never shown to a model, and one no larger than the cap needs no search."""
    by_id = {str(e["id"]): e for e in sorted(entries, key=lambda e: str(e.get("id")))}
    ids = tuple(by_id) if len(by_id) <= PER_SOURCE["library"] else found_in_library(by_id, purposes)
    return tuple(option(e.get("name") or e.get("title") or str(e["id"]), "library", question=e.get("application_question", ""), solution_id=str(e["id"]), note=e.get("purpose", ""))
                 for e in (by_id[i] for i in ids))


def one_said(reply: str, source: str) -> Tuple[Option, ...]:
    """The option a reply names, if it names one."""
    text = str(parse_json(reply).get("option") or "").strip()
    return (option(text, source),) if len(words(text).split()) >= 2 else ()


def invented(context: str, known: Sequence[Option], map_ask: Callable[[Sequence[str]], List[str]]) -> Tuple[Option, ...]:
    """Other ways of the leading steps and new ideas, one small question each."""
    listed = "\n".join(f"- {o.text}" for o in sorted(known, key=lambda o: o.id)[:12]) or "- nothing yet"
    lead = [o for o in known if o.source in ("planned", "drafted")][:PER_SOURCE["another_way"]]
    prompts = [("another_way", WAY_PROMPT.format(context=context, text=o.text)) for o in lead]
    prompts += [("new", IDEA_PROMPT.format(context=context, listed=listed, lens=lens)) for lens in LENSES]
    replies = map_ask([p for _, p in prompts])
    return tuple(o for (source, _), reply in zip(prompts, replies) for o in one_said(reply, source))


def reason_for_esoi(choice: Choice) -> Dict[str, str]:
    """Why this solution was chosen instead of the others, for the connection between the solution and the intent: ``reason`` in ``applied_solutions.csv``. That column is not on
    ESOI's main yet, so nothing writes it: this is the one place that will. A reason worked out by AI is left marked as AI's and is never passed off as the owner's."""
    return {"reason": choice.reason, "by": choice.reason_by}
