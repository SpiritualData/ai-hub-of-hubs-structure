"""A model's reading of a reply to what is held, checked by code before ESOI sees it.

A quote has to stand in what was said, stated or worked out follows from whether the answer is in their words, an answer to nothing that is there is dropped and reported, keep and cut need
the words that say so, and something said in two ways is returned with both."""
import json
import re
from dataclasses import dataclass, replace
from typing import Any, Callable, Dict, FrozenSet, List, Mapping, Optional, Sequence, Tuple

from hubofhubs.consciousness.asks_and_answers import quoting
from hubofhubs.consciousness.asks_and_answers.acts import plain
from hubofhubs.consciousness.asks_and_answers.held import INTENT_FIELDS, Key, State, is_field
from hubofhubs.consciousness.asks_and_answers.open_words import Unusable, json_object
from hubofhubs.consciousness.asks_and_answers.quoting import quoted, words_of
from hubofhubs.intelligence.critical_thinking.esoi_application.certainty import certainty_from_words

ADDS = ("problem", "ideal")
OF_A_LINE = ("measure", "way", "outcome", "knowledge")
KEYS = ("about", "field", "for", "answer", "origin", "words", "certainty", "certainty_words", "change", "solution", "new", "values", "operator", "problems", "ideals", "better", "reason")


@dataclass(frozen=True)
class Turn:
    """What a reply is checked against."""
    state: State
    words: str
    ask: Callable[[str], str]
    said: Tuple[str, ...]
    asked: FrozenSet[Key] = frozenset()      # the values they were just shown two sayings of
    handed: str = ""                         # the line that was handed to them
    failed: bool = False                     # it did not work, and they are saying what should change
    levels: Optional[Dict[str, Optional[str]]] = None      # readings of how sure, kept between two attempts


@dataclass(frozen=True)
class Difference:
    """A settled answer their words now say differently."""
    about: str
    field: str
    label: str
    before: str
    before_words: str
    now: str
    words: str
    exact_field: Mapping[str, Any]


@dataclass(frozen=True)
class Reason:
    """Why they chose one answer, in their words: ESOI keeps it as ``answer_reason``."""
    about: str
    field: str
    answer: str
    reason: str


@dataclass(frozen=True)
class Checked:
    """The file for ESOI, what was dropped and why, what was said in two ways, and why keep or cut were refused."""
    file: Mapping[str, Any]
    dropped: Tuple[Mapping[str, str], ...] = ()
    differs: Tuple[Difference, ...] = ()
    refused: Tuple[str, ...] = ()
    reasons: Tuple[Reason, ...] = ()


@dataclass(frozen=True)
class Outcome:
    """What became of one answer."""
    answer: Optional[Dict[str, Any]] = None
    dropped: Tuple[Mapping[str, str], ...] = ()
    difference: Optional[Difference] = None


def dropping(what: Any, why: str) -> Mapping[str, str]:
    """One dropped thing with its reason."""
    return {"answer": plain(quoting.unbraced(what) if isinstance(what, str) else json.dumps(what, ensure_ascii=False)), "why": why}


def parsed(reply: Any) -> Dict[str, Any]:
    """The model's object, in the form asked for."""
    found = json_object(reply)
    answers = found.get("answers", [])
    if not isinstance(answers, list) or not all(isinstance(a, dict) for a in answers):
        raise Unusable("\"answers\" has to be a list of objects")
    for name in ("keep", "cut"):
        value = found.get(name)
        if value not in (None, "") and not isinstance(value, str) and not (isinstance(value, list) and all(isinstance(v, (str, int)) for v in value)):
            raise Unusable(f"\"{name}\" has to be ids")
    if not set(found) <= {"answers", "keep", "keep_words", "cut", "cut_words", "said", "choice", "options"}:
        raise Unusable(f"the object holds only answers, options, keep, keep_words, cut and cut_words, not {', '.join(sorted(set(found)))}")
    return found


def level_of(quote: str, turn: Turn) -> Optional[str]:
    """How sure the quoted words show them to be: their own marker, else the hub's reading of it."""
    if level := quoting.marked_sureness(quote)[0]:
        return level
    levels = turn.levels if turn.levels is not None else {}
    if quote not in levels:
        levels[quote] = certainty_from_words(quote, turn.ask)
    return levels[quote]


def origin_of(one: Mapping[str, Any], open_: bool, vouched: bool) -> str:
    """Stated or worked out, from whether the answer is in their words; ``vouched``: it is theirs by what they did (a number they named, a change they said, how it went)."""
    if not one.get("words"):
        return "suggested"
    given = one.get("origin") if one.get("origin") in ("stated", "implied", "suggested") else "implied"
    if vouched or not one.get("answer"):
        return given
    evidenced = quoting.in_their_words(one["answer"], str(one["words"]))
    if given == "stated" and not evidenced:
        return "implied"
    return "stated" if evidenced and open_ and given != "stated" else given


def held_to_quotes(one: Mapping[str, Any], turn: Turn, open_: bool = False, vouched: bool = False) -> Tuple[Dict[str, Any], Tuple[Mapping[str, str], ...]]:
    """An answer's origin, words and certainty, held to what was said, and what was dropped of them."""
    out, lost = dict(one), []
    if out.get("words") and not quoted(out["words"], turn.said):
        lost.append(dropping(out["words"], "these words are not in what was said, so the answer is only a suggestion"))
        out["words"] = ""
    if out.get("certainty_words") and not quoted(out["certainty_words"], turn.said):
        out["certainty_words"] = ""
    out["origin"] = origin_of(out, open_, vouched)
    unknown = str(out.get("certainty") or "").strip().lower() == "open" and not out.get("answer")
    if not unknown:
        level = level_of(str(out["certainty_words"]), turn) if out["origin"] == "stated" and out.get("certainty_words") else None
        out["certainty"] = level or ""
        if not level:
            out["certainty_words"] = ""
    return {k: v for k, v in out.items() if v not in ("", None)}, tuple(lost)


def names_line(turn: Turn, line: str) -> bool:
    """Whether this reply names the line, by its letter or its words."""
    lettered = any(ident == line and re.search(rf"\b{letter}\b", turn.words) for letter, ident in turn.state.letters.items() if letter != "A")
    return lettered or bool(line) and words_of(turn.state.lines.get(line)) in words_of(turn.words)


def settles(turn: Turn, key: Key) -> Key:
    """While two sayings wait to be settled, an answer for the same value of a line they did not name means the one they were asked about."""
    same = [k for k in turn.asked if k[1] and k[1] == key[1]]
    return same[0] if key not in turn.asked and len(same) == 1 and not names_line(turn, key[0]) else key


@dataclass(frozen=True)
class Target:
    """What one answer is about: the answer as named for ESOI, and the held key where it has one."""
    one: Dict[str, Any]
    key: Optional[Key] = None
    numbered: bool = False


def line_target(turn: Turn, one: Dict[str, Any], about: str, coming: Sequence[str]) -> Optional[Target]:
    """A measure, way, result or lesson, with the line it goes with."""
    state, named = turn.state, str(one.get("for") or "").strip()
    only = next(iter(state.lines)) if len(state.lines) == 1 else (coming[0] if len(coming) == 1 and not state.lines else "")
    line = state.closest_line(named, coming) if named else only
    line = line or only
    if turn.handed in state.lines and line != turn.handed and about in ("outcome", "knowledge", "way") and line not in coming and not names_line(turn, line):
        line = turn.handed      # what they say about how it went is about what was handed to them, unless they name another line
    if not line or (about == "outcome" and line not in state.lines):
        return None
    return Target({**one, "about": about, "for": line})


def held_target(turn: Turn, one: Dict[str, Any], about: str) -> Tuple[Optional[Target], str]:
    """An answer about something that is held or open, or why there is none."""
    state, field = turn.state, str(one.get("field") or "").strip().lower().replace(" ", "_")
    if about == "intent" or about == state.intent:
        if field not in INTENT_FIELDS:
            return None, "an intent has a name and a vision, and nothing else is open there"
        return Target({**one, "about": "intent"}, (state.intent, field)), ""
    if about in state.numbers:
        return Target(one, state.numbers[about], re.search(rf"(?<!\d){re.escape(about)}(?!\d)", turn.words) is not None), ""
    if line := state.line(about):
        field = "" if field in ("answer", "application_answer", "certainty") else str(one.get("field") or "").strip()
        if field not in ("", "operator", *state.parameters.get(line, ()), *(f for i, f in state.held if i == line)):
            return None, "this line has nothing of that name"
        return Target({**one, "about": line, "field": field}, (line, field), any(state.letters.get(letter) == line for letter in re.findall(r"\b[A-Z]\b", turn.words))), ""
    if key := next((k for k in state.held if k[0] == about), None):
        return Target({**one, "about": about}, key), ""
    return None, "nothing that is open or held is named like this"


def target_of(turn: Turn, one: Dict[str, Any], coming: Sequence[str]) -> Tuple[Optional[Target], str]:
    """What an answer is about, or why it is dropped (no reason: it is held already)."""
    about = str(one.get("about") or "").strip()
    if about in OF_A_LINE:
        found = line_target(turn, one, about, coming)
        return found, "" if found else "it names no line of what to do that is here"
    if about in ADDS:
        one = {k: v for k, v in one.items() if k != "field"}
        same = any(i["field"]["type"].lower() == about and words_of(i["value"]) == words_of(one.get("answer")) for i in turn.state.held.values())
        return None if same else Target(one), ""
    if about == "solution":
        return None if turn.state.line(str(one.get("answer") or "")) else Target(one), ""
    found, why = held_target(turn, one, about)
    if found and found.key and found.key[0] != turn.state.intent and (other := settles(turn, found.key)) != found.key:
        found = replace(found, key=other, one={**found.one, "about": other[0], "field": other[1]})
    return found, why


def meant_to_change(turn: Turn, given: Mapping[str, Any]) -> bool:
    """Whether they say they changed their mind, in quoted words."""
    return bool(given.get("change")) and quoted(given.get("change_words"), [turn.words])


def difference(key: Key, item: Mapping[str, Any], now: str, words: str) -> Difference:
    """Both sayings of one value."""
    return Difference(key[0], key[1], str(item.get("label") or key[1]), str(item["value"]), str(item.get("words") or ""), now, words, dict(item["field"]))


def values_held(one: Mapping[str, Any], turn: Turn) -> Tuple[Dict[str, Any], Tuple[Mapping[str, str], ...]]:
    """The values of a line, each held to what was said."""
    values, lost = one.get("values"), []
    if not values:
        return dict(one), ()
    out: Dict[str, Any] = {}
    for name, value in values.items() if isinstance(values, Mapping) else ():
        if isinstance(value, Mapping) and "answer" in value:
            value, more = held_to_quotes(value, turn, open_=True)
            lost += more
        out[name] = value
    return {**one, "values": out}, tuple(lost)


def checked_one(turn: Turn, given: Mapping[str, Any], coming: Sequence[str]) -> Outcome:
    """One answer of the model, checked."""
    one = {k: v for k, v in given.items() if k in KEYS and k != "change" and v is not None}
    target, why = target_of(turn, one, coming)
    if target is None:
        return Outcome(dropped=(dropping(given, why),) if why else ())
    one, lost = values_held(target.one, turn)
    key = target.key
    meant = meant_to_change(turn, given) or target.numbered
    if meant and quoted(one.get("words"), [turn.words]):
        one["origin"] = "stated"      # they say they changed their mind, in these words: it is their answer
    now = turn.state.held.get(key) if key else None
    answers_shown = meant or key in turn.asked or one.get("about") == "outcome" or str(given.get("about")) in turn.state.numbers
    one, more = held_to_quotes(one, turn, open_=now is None or not now.get("seen", True), vouched=answers_shown)
    lost += more
    if key is None:
        return Outcome(one, lost)
    same = now is not None and bool(one.get("answer")) and words_of(now["value"]) == words_of(one["answer"])
    if same and not quoted(one.get("words"), [turn.words]):
        return Outcome(dropped=lost)      # what is held, said again by the model and not by them: it is not a mention, so it stays as it is
    if now is None or not now.get("seen", True) or not one.get("answer") or same:
        return Outcome(one, lost)
    if one["origin"] == "stated" and (key in turn.asked or not key[1] and any(k[0] == key[0] for k in turn.asked)) or meant:
        return Outcome({**one, "change": True} if one["origin"] == "stated" else one, lost)
    if not quoted(one.get("words"), [turn.words]):
        return Outcome(dropped=(*lost, dropping(given, "it differs from an earlier answer and nothing in this reply says so")))
    return Outcome(one, lost, difference(key, now, str(one["answer"]), str(one.get("words") or "")))


def reasons_of(answers: Sequence[Dict[str, Any]], words: str) -> Tuple[List[Dict[str, Any]], Tuple[Reason, ...]]:
    """The answers without their reasons, and the reasons their words give: each answer's own, or one of its values'."""
    out, found = [], []
    for given in answers:
        one = {k: v for k, v in given.items() if k != "reason"}
        values = one.get("values") if isinstance(one.get("values"), Mapping) else {}
        said = [("", one.get("answer"), given.get("reason")), *((n, v.get("answer"), v.get("reason")) for n, v in values.items() if isinstance(v, Mapping))]
        for name, value, reason in said:
            if kept := quoting.reason_given(str(reason or ""), str(value or ""), words):
                if one.get("words"):
                    one.setdefault("answer_reason", kept)      # ESOI keeps it with the answer and shows it only when asked
                found.append(Reason(str(one.get("about") or ""), name or str(one.get("field") or ""), str(value or ""), kept))
                if not name and one.get("answer"):
                    one["answer"] = quoting.without_reason(str(one["answer"]), kept)
        if values:
            one["values"] = {n: {k: x for k, x in v.items() if k != "reason"} if isinstance(v, Mapping) else v for n, v in values.items()}
        out.append(one)
    return out, tuple(found)


def linked(answers: Sequence[Dict[str, Any]], state: State) -> List[Dict[str, Any]]:
    """A line serves a problem or an ideal only by words or an id that are really there, in this reply or held; any other link is left out."""
    out = [dict(a) for a in answers]
    for name, about in (("problems", "problem"), ("ideals", "ideal")):
        there = {words_of(a.get("answer")): str(a.get("answer")) for a in answers if a.get("about") == about}
        for (ident, _), item in state.held.items():
            if item["field"]["type"].lower() == about:
                there.update({words_of(item["value"]): ident, words_of(ident): ident})
        for one in out:
            if one.get("about") == "solution" and name in one:
                given = [one[name]] if isinstance(one[name], str) else list(one[name]) if isinstance(one[name], list) else []
                if kept := [there[words_of(g)] for g in given if words_of(g) in there]:
                    one[name] = kept
                else:
                    del one[name]
    return out


def braces(text: str, values: Mapping[str, str]) -> str:
    """A line with each value in braces said: ``Asleep by {asleep_by}`` reads with the value, or the value's name where there is none."""
    out = quoting.IN_BRACES.sub(lambda m: values.get(m.group(1)) or m.group(1).replace("_", " "), text)
    return out[:1].upper() + out[1:]


def serving_again(new: Mapping[str, Any], values: Mapping[str, str]) -> Dict[str, Any]:
    """A new solution's name and purpose without this use's values, which others do not share: ``Walk 20 minutes`` becomes ``Walk the chosen length``."""
    out = dict(new)
    for key in ("name", "purpose"):
        for name, value in sorted(values.items(), key=lambda v: -len(v[1])):
            if len(value) > 2 and out.get(key):
                out[key] = " ".join(re.sub(re.escape(value), f"the chosen {name.replace('_', ' ')}", str(out[key]), flags=re.I).split())
    return out


def solution_shaped(one: Mapping[str, Any], here: Mapping[str, Any], written: Mapping[str, str]) -> Tuple[Dict[str, Any], Dict[str, str]]:
    """A line with a solution that is here named by its key, a new one written once, and its values said in it; and those values."""
    out = dict(one)
    by_name = {words_of(n): key for key, s in here.items() for n in (key, key.rpartition("/")[2], s.get("name")) if n}
    if "solution" in out:
        key = out["solution"] if out["solution"] in here else by_name.get(words_of(out["solution"]))
        if key:
            out["solution"] = key
            out.pop("new", None)
            takes = here[key].get("parameters")
            if isinstance(takes, Mapping) and isinstance(out.get("values"), Mapping):
                out["values"] = {n: v for n, v in out["values"].items() if n in takes}
        elif "new" not in out:
            name = str(out.pop("solution"))
            if words_of(name) not in ("new", ""):
                out["new"] = {"name": name, "purpose": str(out.get("answer") or name)}
        else:
            del out["solution"]
    own = {n: str(v.get("answer") if isinstance(v, Mapping) else v) for n, v in (out.get("values") or {}).items() if v not in ("", None)}
    out["answer"] = braces(str(out.get("answer") or ""), own)
    if isinstance(out.get("new"), Mapping):
        out["new"] = serving_again(out["new"], own)
        if words_of(out["new"].get("name")) in written:
            out["solution"] = written[words_of(out.pop("new")["name"])]
    return out, own


def named_in_braces(one: Mapping[str, Any], own: Mapping[str, str]) -> Dict[str, Any]:
    """A measure or way, which belongs to the solution, with this use's values named in braces."""
    text = str(one.get("answer") or "")
    for name, value in sorted(own.items(), key=lambda v: -len(v[1])):
        pieces = words_of(value).split()
        if len(value) > 2 and pieces:
            text = re.sub(r"(?<![\w{])" + r"[\W_]+".join(map(re.escape, pieces)) + r"(?![\w}])", "{" + name + "}", text, flags=re.I)
    return {**one, "answer": quoting.IN_BRACES.sub(lambda m: m.group(0) if m.group(1) in own else m.group(1).replace("_", " "), text)}


def shaped(answers: Sequence[Dict[str, Any]], state: State) -> List[Dict[str, Any]]:
    """What ESOI asks of the form, put right by code where there is one right way."""
    from esoi.structure.intent_registry.tables import id_of
    here = dict(state.data.get("solutions_here") or {})
    values: Dict[str, Dict[str, str]] = {}
    for i in state.understood:
        if is_field(i["field"], "application", "arguments") and i["field"].get("part") and i.get("applied_as") and i.get("value"):
            values.setdefault(i["applied_as"], {})[i["field"]["part"]] = str(i["value"])
    written: Dict[str, str] = {}
    out: List[Dict[str, Any]] = []
    for one in answers:
        if one.get("about") == "solution":
            one, own = solution_shaped(one, here, written)
            values[one["answer"]] = own
            if isinstance(one.get("new"), Mapping) and words_of(one["new"].get("name")):
                written[words_of(one["new"]["name"])] = id_of(str(one["new"]["name"]), 8)
        out.append(dict(one))
    return [named_in_braces(a, values.get(a.get("for"), {})) if a.get("about") in ("measure", "way") else a for a in out]


def one_saying_one_answer(answers: Sequence[Dict[str, Any]], differs: Sequence[Difference], turn: Turn) -> Tuple[List[Dict[str, Any]], List[Difference], List[Mapping[str, str]]]:
    """Words that are something worth knowing, or a way to do it, are not also another value of what was settled. A line said anew goes with the change of its value. A lesson is kept once."""
    changed = {a.get("about") for a in answers if a.get("change")} | {k[0] for k in turn.asked}
    moot = [d for d in differs if not d.field and d.about in changed]
    out = [{**a, "change": True} if not a.get("field") and a.get("origin") == "stated" and any(a.get("about") == d.about for d in moot) else dict(a) for a in answers]
    lessons: List[Tuple[Any, str]] = []
    once: List[Dict[str, Any]] = []
    for a in out:
        if a.get("about") == "knowledge":
            said = words_of(a.get("words") or a.get("answer"))
            if any(line == a.get("for") and (said in other or other in said) for line, other in lessons):
                continue
            lessons.append((a.get("for"), said))
        once.append(a)
    other = [words_of(a.get("words")) for a in once if a.get("about") in ("knowledge", "way") and a.get("words")]
    clashing = [d for d in differs if d not in moot and d.field and d.words and any(words_of(d.words) in o or o in words_of(d.words) for o in other)]
    once = [a for a in once if not any((a.get("about"), a.get("field")) == (d.about, d.field) for d in clashing)]
    return once, [d for d in differs if d not in moot and d not in clashing], [dropping(d.now, "the same words are something to know or a way to do it, so the settled value stays") for d in clashing]


def changed_now(turn: Turn) -> List[Difference]:
    """The settled answers their words now say differently, by a reading that asks only that."""
    settled = {key: item for key, item in turn.state.held.items() if item.get("seen") and item.get("value") and (is_field(item["field"], "application", "arguments") or key[0] == turn.state.intent)}
    if not settled or not words_of(turn.words):
        return []
    listed = [{"n": n, "question": item.get("label"), "answer": item.get("value"), "of": turn.state.lines.get(key[0], "")} for n, (key, item) in enumerate(settled.items(), 1)]
    reply = turn.ask("\n".join((
        "A person had settled these answers about what they want and will do.", "SETTLED ANSWERS:", json.dumps(listed, ensure_ascii=False), "", f"They now say: \"{turn.words}\"", "",
        "Which of these answers do their words now say differently, as what they want, can or will do FROM NOW ON? Not a change: agreeing, how one attempt went, what happened once, advice, "
        "something worth knowing, another way of doing the same, or a new thing to do.",
        "Reply with one JSON object only: {\"changed\": [{\"n\": number, \"now\": the new answer, \"words\": their exact words that say it}]}. Usually the list is empty.")))
    found = json_object(reply).get("changed")
    if not isinstance(found, list):
        raise Unusable("the reading of what changed was not {\"changed\": [...]}")
    keys, out = list(settled), []
    for one in found:
        n = one.get("n") if isinstance(one, Mapping) else None
        if isinstance(n, int) and 0 < n <= len(keys) and quoted(one.get("words"), [turn.words]) and one.get("now") and words_of(one["now"]) != words_of(settled[keys[n - 1]]["value"]):
            out.append(difference(keys[n - 1], settled[keys[n - 1]], str(one["now"]), str(one["words"])))
    return out


def kept_as_chosen(turn: Turn, answers: List[Dict[str, Any]], differs: List[Difference]) -> Tuple[List[Dict[str, Any]], List[Difference]]:
    """After something did not work, what they chose stays until they say otherwise: a new value counts only when the second reading finds it too, else it is another way to do the line."""
    doubted = [d for d in differs if d.about == turn.handed and d.field]
    if not doubted:
        return answers, differs
    found = {(d.about, d.field) for d in changed_now(turn)}
    for d in (d for d in doubted if (d.about, d.field) not in found):
        differs = [other for other in differs if other != d]
        answers = [a for a in answers if not (a.get("about") == d.about and a.get("field") == d.field)]
        if not any(a.get("about") in ("way", "solution") for a in answers):
            words = d.words or d.now
            answers = [*answers, {"about": "way", "for": turn.handed, "answer": words[:1].upper() + words[1:], "origin": "stated", "words": words}]
    return answers, differs


def agrees(turn: Turn, quote: str) -> bool:
    """Whether the quoted words say yes: a word of yes in them, else one small question of its own."""
    if quoting.says_yes(quote):
        return True
    reply = turn.ask(f"A person was shown a list to agree to and replied: \"{turn.words}\"\nDo they say that they agree to all of it, or want it kept? Saying that something helps, or talking "
                     "about it, is not agreeing.\nReply with one JSON object only: {\"agrees\": true or false}")
    return json_object(reply).get("agrees") is True


def chosen(turn: Turn, name: str, reply: Mapping[str, Any], answers: Sequence[Mapping[str, Any]]) -> Tuple[Any, str, List[Mapping[str, str]]]:
    """``(keep or cut, why it is refused, what was dropped)``: only with the person's own words for it in this reply."""
    value = reply.get(name)
    ids = [str(v).strip() for v in ([value] if isinstance(value, str) else value or []) if str(v).strip()]
    if not ids:
        return None, "", []
    quote = reply.get(f"{name}_words")
    quote = " ... ".join(str(q) for q in quote) if isinstance(quote, list) else " ... ".join(str(q) for q in quote.values()) if isinstance(quote, dict) else quote
    if not quoted(quote, [turn.words]):
        return None, f"\"{name}\" needs \"{name}_words\": their own words, from this reply, that say so. Leave \"{name}\" out if they did not say it", []
    if name == "keep" and any(words_of(quote) in words_of(a.get("words")) for a in answers if a.get("words") and a.get("origin") == "stated"):
        return None, "the \"keep_words\" are the words of an answer, which is not a yes. Leave \"keep\" out unless other words of theirs say yes", []
    if name == "keep" and ids == ["all"] and not agrees(turn, quote):
        return None, "the \"keep_words\" do not say yes. Leave \"keep\" out unless words of theirs say yes", []
    state = turn.state
    if ids == ["all"]:
        return "all" if state.waiting else None, "", []
    known = [i for i in ids if i in state.numbers or i in state.letters or i in state.lines or any(h == i for h, _ in state.held)]
    return known, "", [dropping(f"{name} {i}", "nothing that is here is named like this") for i in ids if i not in known]


def verdict_of(said: Any, turn: Turn) -> Optional[Dict[str, str]]:
    """What became of an earlier choice, only with their words for why, unless they only want to choose again."""
    if not isinstance(said, Mapping) or said.get("was") not in ("wrong", "reached", "again"):
        return None
    why = str(said.get("why") or "")
    why = why if quoted(why, [turn.words]) else ""
    return {"was": str(said["was"]), "why": why or turn.words} if why or said["was"] == "again" else None


def brought(value: Any, turn: Turn) -> Tuple[List[Dict[str, str]], List[Mapping[str, str]]]:
    """Other things that could be done which their words add, as ``esoi answer`` takes options; one their words don't hold is dropped."""
    kept: List[Dict[str, str]] = []
    lost: List[Mapping[str, str]] = []
    for one in value if isinstance(value, list) else []:
        answer, words = (str(one.get(k) or "").strip() for k in ("answer", "words")) if isinstance(one, Mapping) else ("", "")
        if answer and (quoted(words, [turn.words]) or quoting.in_their_words(answer, turn.words)):
            kept.append({"answer": answer, "origin": "stated", "words": words if quoted(words, [turn.words]) else turn.words})
        else:
            lost.append(dropping(one, "their words don't name this"))
    return kept, lost


def checked(reply: Mapping[str, Any], turn: Turn) -> Checked:
    """The model's whole reply, checked."""
    coming = [str(a.get("answer") or "") for a in reply.get("answers") or [] if str(a.get("about")) == "solution"]
    outcomes = [checked_one(turn, a, coming) for a in reply.get("answers") or []]
    dropped = [d for o in outcomes for d in o.dropped]
    given, reasons = reasons_of([o.answer for o in outcomes if o.answer is not None], turn.words)
    answers = shaped(linked(given, turn.state), turn.state)
    answers, differs, more = one_saying_one_answer(answers, [o.difference for o in outcomes if o.difference], turn)
    dropped += more
    if turn.failed:
        answers, differs = kept_as_chosen(turn, answers, differs)
    if not differs and not turn.asked and not any(a.get("change") for a in answers):
        differs = changed_now(turn)      # a report or a lesson taken for a new value would pass over what they now want
    file: Dict[str, Any] = {"said": turn.words, "answers": answers}
    refused: List[str] = []
    for name in ("keep", "cut"):
        value, why, lost = chosen(turn, name, reply, answers)
        dropped += lost
        refused += [why] if why else []
        if value:
            file[name] = value
    options, lost = brought(reply.get("options"), turn)
    dropped += lost
    if options:
        file["options"] = options
    if verdict := verdict_of(reply.get("choice"), turn):
        file["choice"] = verdict
    return Checked(file, tuple(dropped), tuple(differs), tuple(refused), reasons)
