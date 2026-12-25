"""What AI does between two things a person is asked: the other options and the comparison (``FocusJudging``), a choice that was handed to it, and which solution a chosen idea applies.

ESOI says whose turn it is and keeps everything; here a model is asked and its result goes back through ``esoi answer``. A choice outside the limits it was handed over with is the
owner's again. A line that AI carries out is run at once only when the result was asked for now or its time is now."""
import contextlib
import datetime
import hashlib
import json
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from hubofhubs.consciousness.asks_and_answers import quoting
from hubofhubs.consciousness.asks_and_answers.acts import ai_does, words_ask
from hubofhubs.consciousness.asks_and_answers.open_words import Unusable, json_object

Ask = Callable[[str], str]
ROUNDS = 4       # gather or compare, choose, apply: never more in a row
KEPT = 20        # items of what is held that the comparing is told
JUDGED = 600     # replies of the comparing that are kept, the oldest given up first

DOES_IT_PROMPT = """Somebody chose to do this: {idea}

Solutions that may do it already:
{listed}

Reply with JSON only: {{"number": <the solution that does this same job, or 0 when none does>, "name": "<when 0: a short name of a solution others could use too, without their own times or amounts>", "purpose": "<when 0: what it is for, in one sentence, for anyone>"}}"""

NOW_PROMPT = """Today is {weekday}, {today}. A person said:
"{words}"

These lines could now be carried out for them:
{listed}

For which of them do they want the result now, or has the time the line itself names come? Wishing for something, or saying what should happen regularly or later, is not asking for it now.
And for which of the others do they, or the line itself, name a day or time to start?
Reply with JSON only: {{"now": [{{"n": <number>, "words": "<their exact words, or the line's, that show it>"}}], "later": [{{"n": <number>, "date": "<YYYY-MM-DD, the next such day>", "time": "<HH:MM, or empty when none is named>", "words": "<their exact words, or the line's, that name it>"}}]}} with an empty list when none."""


@dataclass(frozen=True)
class Worked:
    """What was done, the ask of a choice that is the owner's again, and why ESOI refused something."""
    done: Tuple[str, ...] = ()
    outside: Optional[Mapping[str, Any]] = None
    error: str = ""


def judging_of(queue: Any) -> Any:
    """The queue's judging arm, or the hub's."""
    if queue.judging is not None:
        return queue.judging
    from hubofhubs.consciousness.judgment_calls.next_focus.choosing import CompareThenRecommend
    return CompareThenRecommend()


def about_of(data: Mapping[str, Any]) -> str:
    """What is known of the person for a comparison, from ``esoi answer --json``: their words, what is held, and why they chose or answered as before."""
    said = [f'They said: "{s}"' for s in (data.get("said") or [])[-3:]]
    held = [f"{i.get('label')}: {i.get('value')}" for i in data.get("understood") or [] if isinstance(i, Mapping) and i.get("value") and "seen" in i]
    return "\n".join([*said, *held[:KEPT]])


@contextlib.contextmanager
def judged_before(queue: Any, ask: Ask):
    """``ask`` that does not ask a question again: a comparing question holds the option's words and everything it is judged by, so the same question has been judged already. Kept
    in the caller's answers store under a digest of the question."""
    book = queue.answers.read()
    kept = dict(book.get("judged") or {})
    fresh: Dict[str, str] = {}

    def remembered(prompt: str) -> str:
        key = hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:20]
        if key in kept:
            return kept[key]
        reply = ask(prompt) or ""
        if "{" in reply:      # a reply that can be read; a failed call is asked again
            fresh[key] = reply
        return reply

    try:
        yield remembered
    finally:
        if fresh:
            queue.answers.write({**queue.answers.read(), "judged": dict(list({**kept, **fresh}.items())[-JUDGED:])})


def next_act_of(queue: Any, person: str, intent: str) -> Mapping[str, Any]:
    """The act ESOI hands out now."""
    payload = queue.json(["next", "--json", "--person", person, *(["--focus", intent] if intent else [])], as_ai=True)
    return payload.get("act") or {}


def esoi_project(queue: Any) -> Tuple[Any, Any]:
    """ESOI's config and project of the queue's folder, for what its command does not say."""
    from pathlib import Path

    from esoi import config
    from esoi.structure.library_adoption.apply_in_project import Project
    loaded = config.load(Path(queue.folder or "."))
    return loaded, Project(loaded)


def whole_screen(queue: Any, person: str, act: Mapping[str, Any]) -> Mapping[str, Any]:
    """The act with its screen as whoever may answer sees it: shown to a person it was not handed to, it only says who is waited for. A choice is seen whole by nobody in particular; for the
    answers that wait for a yes, ESOI's own function gives the screen before it is cut to who is waited for."""
    intent = str(act.get("intent") or "")
    if act.get("kind") == "keep-applied":
        from esoi.structure.library_adoption import answers_in_project
        configured, project = esoi_project(queue)
        shown = answers_in_project.next_act(configured, project.loaded, intent, person) or {}
    else:
        shown = queue.json(["next", intent, "--json"], as_ai=True).get("act") or {}
    return {**act, **shown, "act_id": act.get("act_id"), "question": shown.get("question") or "?", "holder": {"type": "human", "name": "the intent's owner"}}


def applies_file(act: Mapping[str, Any], ask: Ask) -> Mapping[str, Any]:
    """The solution a chosen idea applies: one that does it already, or one described for anyone."""
    item = (act.get("items") or [{}])[0]
    idea, candidates = str(item.get("value") or ""), [c for c in act.get("candidates") or [] if isinstance(c, Mapping) and c.get("solution")]
    listed = "\n".join(f"{n}. {c.get('name')}: {c.get('purpose', '')}" for n, c in enumerate(candidates, 1)) or "none"
    found = json_object(ask(DOES_IT_PROMPT.format(idea=idea, listed=listed)))
    number, name = found.get("number"), str(found.get("name") or "").strip()
    if isinstance(number, int) and 0 < number <= len(candidates):
        which: Dict[str, Any] = {"solution": candidates[number - 1]["solution"]}
    else:
        name = name or " ".join(idea.split()[:8]).strip(" .,")
        which = {"new": {"name": name, "purpose": str(found.get("purpose") or "").strip() or name, "application_question": "How will you do it?", "parameters": []}}
    theirs = {"origin": "stated", "words": item["words"]} if item.get("origin") == "stated" and item.get("words") else {"origin": "suggested"}
    return {"answers": [{"about": "solution", "answer": idea, "for": act.get("option"), **theirs, **which}]} if idea else {}


def owners_of_intent(queue: Any, intent: str) -> Tuple[str, ...]:
    """The owners ESOI holds for an intent."""
    from esoi.structure.intent_registry.place_intent import owners_of
    return tuple(owners_of(esoi_project(queue)[1].intent(intent)))


def outside_limits(queue: Any, person: str, act: Mapping[str, Any]) -> Mapping[str, Any]:
    """The choice as an ask of the owner, remembered so that their reply is taken although they had handed it over."""
    ask = words_ask(whole_screen(queue, person, act))
    intent = str(act.get("intent") or "")
    book = dict(queue.answers.read())
    book[f"outside:{person}:{intent}"] = {"status": "open", "act": str(act.get("act_id"))}
    queue.answers.write(book)
    limit = str(act.get("limits") or "").strip()
    return {**ask, "text": f"This is outside what you handed over ({limit}), so the choice is yours.\n\n{ask['text']}" if limit else ask["text"]}


def think_of_options(queue: Any, person: str, ask: Ask, intent: str) -> None:
    """For a wish that came with no idea of how: what could be done is thought of and compared, and kept as options to choose from. They are AI's ideas, so they are written as nobody's."""
    from hubofhubs.consciousness.asks_and_answers.take_reply import apply
    data = queue.json(["answer", intent, "--json", "--person", person], as_ai=True)
    with judged_before(queue, ask) as judging_ask:
        file = judging_of(queue).focus({"kind": "gather-options", "intent": intent, "options": []}, judging_ask, about_of(data))
    if file:
        apply(queue, "", file, intent, False)      # refused or empty: they are asked about what they said, as before


def work(queue: Any, person: str, ask: Ask, intent: str = "") -> Worked:
    """Gather, compare, choose within limits and apply, for as long as it is AI's turn."""
    from hubofhubs.consciousness.asks_and_answers.take_reply import apply
    done: List[str] = []
    for _ in range(ROUNDS):
        act = next_act_of(queue, person, intent)
        if not ai_does(act):
            break
        kind, intent = str(act["kind"]), str(act.get("intent") or intent)
        if kind == "apply-option":
            file = applies_file(act, ask)
        else:
            data = queue.json(["answer", intent, "--json", "--person", person], as_ai=True)
            with judged_before(queue, ask) as judging_ask:
                file = judging_of(queue).focus(act, judging_ask, about_of(data))
        if kind == "choose-option" and not file:
            owners = owners_of_intent(queue, intent)
            return Worked(tuple(done), outside_limits(queue, person, act) if not owners or person in owners else None)
        if not file:
            break
        written = apply(queue, "" if kind == "choose-option" else person, file, intent, False)      # a choice AI makes is not the person's, so it is not written as theirs
        if written.get("error"):
            return Worked(tuple(done), error=str(written["error"]))
        done.append(kind)
    return Worked(tuple(done))


def offered_after(queue: Any, person: str, worked: Worked, intent: str) -> Dict[str, Any]:
    """``offer`` after the work, with the owner's choice in place of AI's where it fell outside the limits."""
    out = dict(queue.offer(person, intent))
    out["done"] = list(worked.done)
    if worked.outside:
        out["asks"] = [worked.outside]
        out["handed"] = [a for a in out.get("handed") or [] if a.get("kind") != "choose-option"]
        out.pop("waiting", None)
    return out


def asked_for_now(handed: Sequence[Mapping[str, Any]], words: str, ask: Ask) -> Tuple[List[Mapping[str, Any]], List[Mapping[str, Any]]]:
    """``(now, later)`` of the lines handed to a machine: run at once only what they asked for now or whose time is now. A kept line whose day they or the line name carries it as
    ``when`` (``{"date", "time"}``), so that the caller can let its own due mechanism start it then."""
    lines = [a for a in handed if a.get("kind") == "carry-out"]
    rest = [a for a in handed if a.get("kind") != "carry-out"]
    if not lines:
        return rest, []
    texts = [next((str(e["answer"]) for e in a.get("screen") or [] if e.get("answer")), a.get("text", "")) for a in lines]
    today = datetime.date.today()
    try:
        said = json_object(ask(NOW_PROMPT.format(weekday=today.strftime("%A"), today=today.isoformat(), words=words, listed="\n".join(f"{n}. {t}" for n, t in enumerate(texts, 1)))))
    except Unusable:
        said = {}

    def shown(f: Any) -> bool:
        return isinstance(f, Mapping) and isinstance(f.get("n"), int) and 0 < f["n"] <= len(lines) and quoting.quoted(f.get("words"), [words, texts[f["n"] - 1]])

    due = {f["n"] for f in said.get("now") or [] if shown(f)}
    on = {f["n"]: when for f in said.get("later") or [] if shown(f) and (when := when_of(f, today))}
    return [*rest, *(a for n, a in enumerate(lines, 1) if n in due)], [{**a, "when": on[n]} if n in on else a for n, a in enumerate(lines, 1) if n not in due]


def when_of(found: Mapping[str, Any], today: datetime.date) -> Dict[str, str]:
    """``{"date", "time"}`` of a day that is not past, or nothing."""
    try:
        day = datetime.date.fromisoformat(str(found.get("date") or ""))
        time = str(found.get("time") or "")
        time = datetime.time.fromisoformat(time).strftime("%H:%M") if time else ""
    except ValueError:
        return {}
    return {"date": day.isoformat(), "time": time} if day >= today else {}
