"""A reply in words, taken apart and written. ``take_reply`` shows the order: what is held, what they were shown, one of three readings, and the writing.

A choice between options is read by ``choice_reply``. A plain yes to the check screen, or to whether a choice is still right, is read by code. Open words about something not yet held are read by two small questions (``open_words``). Any other reply is read against what is held
(``screen_reply``) and checked by code (``reply_checks``). ESOI then checks the file itself and writes all of it or none; what is AI's to do next (``ai_work``) is done before anything more is asked."""
import hashlib
import json
import os
import re
import tempfile
from dataclasses import asdict, dataclass, replace
from typing import Any, Callable, Dict, Mapping, Optional, Tuple

from hubofhubs.consciousness.asks_and_answers import ai_work, choice_reply, open_words, quoting, reply_checks, screen_reply
from hubofhubs.consciousness.asks_and_answers.acts import plain, words_ask
from hubofhubs.consciousness.asks_and_answers.held import State, state_of
from hubofhubs.consciousness.asks_and_answers.open_words import Unusable
from hubofhubs.consciousness.asks_and_answers.reply_checks import Checked, Reason, Turn
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

NOT_UNDERSTOOD = "I could not understand that reply well enough to write it down, so nothing was changed. Please say it again in other words."
ONLY_A_QUESTION = "That reads as a question, so nothing was written down."
NOTHING_SAID = "Nothing in this says what you want, what is in the way or what you would do, so nothing was written down."


@dataclass(frozen=True)
class Shown:
    """What they are replying to: the ask's kind, its screen as text, and the line it handed over."""
    kind: str = ""
    text: str = ""
    handed: str = ""
    options: Tuple[Mapping[str, Any], ...] = ()      # what there is to choose from
    still_right: bool = False                        # whether it also asks if an earlier choice still holds


Reader = Callable[[str], Checked]
"""``(what was wrong with the last reading, or "") -> the checked reading``."""


def digest(value: Any) -> str:
    """A short hash of a value."""
    return hashlib.sha256(json.dumps(value, sort_keys=True, default=str).encode("utf-8")).hexdigest()[:12]


def refusal(status: str, message: str, intent: str = "", **more: Any) -> Dict[str, Any]:
    """A result that wrote nothing."""
    return {"ok": False, "status": status, "intent": intent, "message": plain(quoting.unbraced(message)), "dropped": [], **more}


def shown_to(queue: Any, person: str, state: State, new: bool, reply_to: str) -> Shown:
    """The ask this reply answers: the one named by its id or its line, else the first one open."""
    if not state.intent or new:
        return Shown()
    offered = queue.offer(person, state.intent)
    asks = sorted((a for a in [*offered.get("asks", []), *offered.get("handed", [])] if a.get("takes") == "words"), key=lambda a: ":" in str(a.get("id")))
    if queue.answers.read().get(f"outside:{person}:{state.intent}"):
        act = ai_work.next_act_of(queue, person, state.intent)
        if act.get("kind") == "choose-option":      # a choice that fell outside what they handed over is theirs to reply to
            asks = [words_ask(ai_work.whole_screen(queue, person, act))]
    named = next((a for a in asks if reply_to and reply_to in (a.get("id"), a.get("applied_id"))), None)
    current = named or (asks[0] if asks else {})
    kind = str(current.get("kind") or "")
    handed = str(current.get("applied_id") or "") if kind in ("carry-out", "look-back") else ""
    if reply_to in state.lines:
        handed = reply_to
        kind = kind if kind in ("carry-out", "look-back") else "carry-out"
    return Shown(kind, str(current.get("text") or ""), handed, tuple(current.get("options") or ()), bool(current.get("still_right")))


def first_reading(queue: Any, words: str, state: State, ask: Callable[[str], str]) -> Reader:
    """Open words about what is not yet held: copy out what is there, then give each line its form."""
    def read(problem: str) -> Checked:
        found = open_words.found_in(open_words.asked(ask, brief_text("open_find", {"words": words}), "actions", problem), words)
        dropped = tuple(reply_checks.dropping(d, "these words are not in what was said") for d in found.dropped)
        if found.empty:
            return Checked({}, dropped)
        wanted = state.wanted
        solutions = screen_reply.solutions_for(queue, " ".join(a.line for a in found.actions) or words, state)
        form = open_words.asked(ask, open_words.form_prompt(found, words, solutions), "lines", problem) if found.actions or wanted else {}
        reasons = tuple(Reason("solution", "", a.line, a.reason) for a in found.actions if a.reason)
        return Checked({"said": words, "answers": open_words.answers_of(found, form, words, wanted, solutions)}, dropped, reasons=reasons)
    return read


def held_reading(queue: Any, words: str, state: State, shown: Shown, asked: Any, ask: Callable[[str], str]) -> Reader:
    """A reply about what is held, read in one question and checked."""
    base = screen_reply.prompt(state, words, shown.text, screen_reply.solutions_for(queue, words, state), shown.kind, shown.handed)
    if asked:
        base += "\n\n" + brief_text("take_reply_two_sayings", {"shown": json.dumps(asked.get("shown"), ensure_ascii=False)})
    turn = Turn(state, words, ask, (words, *(s for s in state.data.get("said") or [] if isinstance(s, str))), frozenset(tuple(k) for k in (asked or {}).get("keys") or []),
                shown.handed, shown.kind == "look-back", {})

    def read(problem: str) -> Checked:
        again = "\n\n" + brief_text("take_reply_retry", {"problem": problem}) if problem else ""
        return reply_checks.checked(reply_checks.parsed(ask(base + again)), turn)
    return read


def reader_of(queue: Any, words: str, state: State, shown: Shown, asked: Any, ask: Callable[[str], str]) -> Reader:
    """Which of the three readings these words get."""
    if shown.still_right and shown.kind != "keep-applied" and not asked and quoting.plain_yes(words):
        return lambda problem: Checked({"said": words, "answers": []})      # the choice goes on; writing their yes is what stops the question
    if shown.kind == "keep-applied" and not asked and quoting.plain_yes(words):
        return lambda problem: Checked({"said": words, "answers": [], "keep": "all"})
    if not state.held and not asked:
        return first_reading(queue, words, state, ask)
    return held_reading(queue, words, state, shown, asked, ask)


def two_ways(queue: Any, key: str, state: State, checked: Checked) -> Dict[str, Any]:
    """Nothing is written: both sayings go back, and are remembered so that the answer settles them."""
    book = dict(queue.answers.read())
    book[key] = {"keys": [[d.about, d.field] for d in checked.differs], "shown": [{"about": d.about, "field": d.field, "before": d.before, "now": d.now} for d in checked.differs]}
    queue.answers.write(book)
    said = "; ".join(f"{d.label}: earlier \"{d.before_words or d.before}\", now \"{d.words or d.now}\"" for d in checked.differs)
    return refusal("contradiction", f"You said two different things, so nothing was changed. What holds now? {said}", state.intent,
                   contradictions=[asdict(d) for d in checked.differs], dropped=list(checked.dropped))


def nothing_to_take(words: str, state: State, checked: Checked) -> Dict[str, Any]:
    """They only asked something, or said nothing that answers anything."""
    return refusal("nothing_said", ONLY_A_QUESTION if "?" in words else NOTHING_SAID, state.intent, dropped=list(checked.dropped))


def apply(queue: Any, person: str, file: Mapping[str, Any], intent: str, new: bool) -> Dict[str, Any]:
    """``esoi answer INTENT --from FILE --person KEY --by ai --apply``; the file holds the person's words and is removed after. No ``person``: what AI itself decided."""
    handle, path = tempfile.mkstemp(prefix="reply_", suffix=".json")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            json.dump(dict(file), out, ensure_ascii=False)
        decides = queue.may_decide or person and queue.answers.read().get(f"outside:{person}:{intent}")
        return queue.json(["answer", *([intent] if intent else []), "--from", path, *(["--person", person] if person else []), "--by", "ai", "--json", "--apply", *(["--new"] if new else []),
                           *(["--may-decide"] if decides else [])], as_ai=True)
    finally:
        os.unlink(path)


def written_under_a_free_name(queue: Any, person: str, file: Mapping[str, Any], intent: str, new: bool) -> Dict[str, Any]:
    """``apply``; a suggested name another intent has gets a number, which they can change."""
    written = apply(queue, person, file, intent, new)
    for number in (2, 3):
        name = next((a for a in file["answers"] if a.get("about") == "intent" and a.get("field") == "name"), None)
        if not name or not re.search(r"\ban intent '[^']+' already exists", str(written.get("error") or ""), re.IGNORECASE):
            break
        named = {**name, "answer": f"{str(name['answer']).rstrip(' 23')} {number}"}
        file = {**file, "answers": [named if a is name else a for a in file["answers"]]}
        written = apply(queue, person, file, intent, new)
    return written


def result_of(queue: Any, person: str, words: str, ident: str, written: Mapping[str, Any], checked: Checked, asked_key: str, ask: Callable[[str], str]) -> Dict[str, Any]:
    """What was written, what AI did next and what comes now, kept so that the same words delivered twice run nothing."""
    worked = ai_work.work(queue, person, ask, ident)
    after = ai_work.offered_after(queue, person, worked, ident)
    now, later = ai_work.asked_for_now(after.get("handed") or [], words, ask)
    result = {"ok": True, "status": "written", "intent": ident, "written": [quoting.unbraced(w) for w in written.get("written") or []], "dropped": list(checked.dropped),
              "reasons": [asdict(r) for r in checked.reasons], "asks": after.get("asks", []), "handed": now, "later": later, "waiting": after.get("waiting", []), "done": list(worked.done),
              "message": "Taken in." if written.get("written") else "Your words are kept. Nothing in them answered what is open.", **({"problem": worked.error} if worked.error else {})}
    fresh = queue.json(["answer", ident, "--json", "--person", person], as_ai=True)
    book = dict(queue.answers.read())
    book.pop(asked_key, None)
    if not worked.outside:
        book.pop(f"outside:{person}:{ident}", None)
    book[f"reply:{person}:{ident}:{digest(words)}"] = {"status": "applied", "state": digest([fresh.get("understood"), fresh.get("open")]), "result": result}
    queue.answers.write(book)
    return result


def every_option(queue: Any, person: str, state: State) -> Dict[str, Any]:
    """All the options, as ESOI lists them. Nothing is written."""
    listed = queue.run(["answer", state.intent, "--options", "--person", person], as_ai=True)
    if listed.returncode != 0:
        return refusal("refused", listed.stderr or listed.stdout, state.intent)
    return {"ok": True, "status": "all_options", "intent": state.intent, "message": plain(listed.stdout), "written": [], "dropped": [], **{k: v for k, v in queue.offer(person, state.intent).items() if k == "asks"}}


def take_choice(queue: Any, person: str, words: str, ask: Callable[[str], str], state: State, shown: Shown) -> Optional[Dict[str, Any]]:
    """A reply to the options: the list, or the choice and then whatever else they said. None when it chooses nothing, so it is read like any other reply."""
    if choice_reply.shows_all(words):
        return every_option(queue, person, state)
    picked = choice_reply.read(words, shown.options, ask)
    if not picked.choose:
        return None
    file = {"said": words, "choose": list(picked.choose), **({"reason": picked.reason} if picked.reason else {})}
    written = apply(queue, person, file, state.intent, False)
    if written.get("error"):
        return refusal("refused", f"Nothing was changed: {plain(written['error'])}", state.intent)
    reasons = (Reason("solution", "reason", ", ".join(picked.choose), picked.reason),) if picked.reason else ()
    result = result_of(queue, person, words, state.intent, written, Checked(file, reasons=reasons), "", ask)
    if not picked.rest:
        return result
    more = take_reply(queue, person, picked.rest, ask, state.intent)      # "2, but at noon": the rest is read against the line that now stands
    if not more.get("ok"):
        return {**result, "dropped": [*result["dropped"], reply_checks.dropping(picked.rest, str(more.get("message")))]}
    return {**more, "written": [*result["written"], *more.get("written", [])], "reasons": [*result["reasons"], *more.get("reasons", [])], "done": [*result["done"], *more.get("done", [])]}


def take_reply(queue: Any, person: str, words: str, ask: Callable[[str], str], intent: str = "", new: bool = False, reply_to: str = "") -> Dict[str, Any]:
    """``{"ok", "status", "message", "intent", "written", "dropped", "asks", "handed", "later", "waiting", "done"}``. ``status``: ``written``; ``all_options`` (the whole list, nothing written); ``contradiction`` (with ``contradictions``, each with the earlier saying and this
    one); ``nothing_said`` (only a question, or nothing that answers anything); ``not_understood`` (the model gave nothing usable twice); ``refused`` (ESOI would not write it, with its reason).
    Only ``written`` writes."""
    named = [intent] if intent and not new else []
    listed = queue.json(["answer", *named, "--json", "--person", person, *(["--new"] if new else [])], as_ai=True)
    if listed.get("error"):
        return refusal("refused", listed["error"])
    state = state_of(listed)
    book = dict(queue.answers.read())
    seen_key, asked_key = f"reply:{person}:{state.intent}:{digest(words)}", f"two-ways:{person}:{state.intent}"
    if not new and isinstance(book.get(seen_key), dict) and book[seen_key].get("state") == digest([listed.get("understood"), listed.get("open")]):
        return {**book[seen_key]["result"], "repeat": True}
    shown = shown_to(queue, person, state, new, reply_to)
    if shown.kind == "choose-option" and not book.get(asked_key) and not (shown.still_right and quoting.plain_yes(words)):
        if (chose := take_choice(queue, person, words, ask, state, shown)) is not None:
            return chose
    read = reader_of(queue, words, state, shown, book.get(asked_key), ask)
    problem, status = "", "not_understood"
    for last in (False, True):
        try:
            checked = read(problem)
        except Unusable as error:
            problem, status = str(error), "not_understood"
            continue
        except Exception as error:  # noqa: BLE001 -- a model call that fails is a reply that cannot be used
            problem, status = f"no reply ({type(error).__name__})", "not_understood"
            continue
        if checked.refused and not last:
            problem = "; ".join(checked.refused)
            continue
        lost = tuple(reply_checks.dropping(why.split("\"")[1] if "\"" in why else "keep", "their own words did not say it, so nothing is kept or cut for it") for why in checked.refused)
        checked = replace(checked, dropped=(*checked.dropped, *lost), refused=())
        if checked.differs:
            return two_ways(queue, asked_key, state, checked)
        if not checked.file:
            return nothing_to_take(words, state, checked)
        file = screen_reply.reused(queue, checked.file, state, ask) if state.held else checked.file
        written = written_under_a_free_name(queue, person, file, state.intent, new)
        if written.get("error"):
            problem, status = plain(written["error"]), "refused"
            continue
        ident = str(written.get("intent") or state.intent)
        if not state.held and not any(a.get("about") == "solution" for a in file.get("answers") or []):
            ai_work.think_of_options(queue, person, ask, ident)
        return result_of(queue, person, words, ident, written, checked, asked_key, ask)
    message = NOT_UNDERSTOOD if status == "not_understood" else f"Nothing was changed, because it could not be written down as understood: {problem}"
    return refusal(status, message, state.intent, reason=quoting.unbraced(problem))
