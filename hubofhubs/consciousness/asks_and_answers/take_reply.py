"""A reply in words, taken apart and written: open words become answers to everything that is open, and a reply to the screen becomes answers, keeps and cuts.

ESOI says how to read the words and what an answer looks like (``esoi answer --json``: ``how`` and ``answer_with``), the caller's model reads them, and code holds the model to the person's
words before ESOI is called: a quote has to stand in what was said, what is only worked out has no certainty, an answer to nothing that is there is dropped and reported, keep and cut need
the words that say so, and something said in two ways is returned with both and nothing is written. A second reading looks only for that: whether their words now say a settled
answer differently, so that it is not passed over as a report or a lesson. ESOI then checks the file itself and writes all of it or none. A reply of the model that
cannot be used is asked for once more. How sure they are is read by the hub's own reading of it, and the solutions that exist are found by its finder of relevant ones.
Standard library plus the hub and ``esoi``."""
import hashlib
import json
import os
import re
import tempfile
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from hubofhubs.consciousness.asks_and_answers.acts import plain
from hubofhubs.intelligence.critical_thinking.esoi_application.certainty import certainty_from_words
from hubofhubs.intelligence.subconscious.relevant_solutions.records_index import RecordsIndex

INTENT_FIELDS = ("name", "vision_statement")
TEXT_FIELDS = {"Problem": "description", "Ideal": "state_description"}
ADDS = ("problem", "ideal")
OF_A_LINE = ("measure", "way", "outcome", "knowledge")
KEYS = ("about", "field", "for", "answer", "origin", "words", "certainty", "certainty_words", "change", "solution", "new", "values", "operator", "problems", "ideals", "better")
SHOWN_SOLUTIONS = 12      # above this many, the finder picks the ones the model is shown
RULES = (
    "Rules that are checked by the program, and what breaks them is thrown away:",
    "- Every \"words\" and \"certainty_words\" is copied exactly, letter for letter, from what the person said. Never quote the screen or your own wording.",
    "- Do not write \"said\": the program adds their words.",
    "- \"about\" is one of: intent, problem, ideal, solution, measure, way, outcome, knowledge, or the number, letter or id of something that is listed below. Answer nothing else.",
    "- Add \"keep\" only when their words say yes to what was shown, and then add \"keep_words\": the words that say yes. Add \"cut\" only when their words say to drop something, and then add \"cut_words\": the words that say so. An answer is not a yes. What they do not mention is left alone.",
    "- \"change\": true only when their words say they changed their mind about an earlier answer or name its number, and then add \"change_words\": the words that say so. Two different sayings without that are both given as they are.",
    "- Something they say that differs from what is held (another time, place, amount or name) is the new value: give it about that line or id, with the parameter or field, never only as an outcome or as knowledge.",
    "Reply with one JSON object only: {\"answers\": [...], \"keep\": ..., \"keep_words\": ..., \"cut\": [...], \"cut_words\": ...}. Leave out what does not apply.")


class Unusable(ValueError):
    """The model's reply cannot be used; the text says why, for it to do better."""


def words_of(text: Any) -> str:
    return " ".join(re.findall(r"[^\W_]+", str(text or "").lower().replace("’", "'").replace("'", "")))


def quoted(quote: Any, said: Sequence[str]) -> bool:
    """Whether the quote stands in what was said, by ESOI's own rule."""
    from esoi.structure.library_adoption.take_answers import said_so
    return isinstance(quote, str) and bool(quote.strip()) and said_so(quote, said)


def digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, default=str).encode("utf-8")).hexdigest()[:12]


def key_of(item: Mapping[str, Any], lines: Sequence[str]) -> Tuple[str, str]:
    """``(id, field)`` of an item as ``esoi answer`` names it: a line and its value, operator, way or sign, or a sentence and its field."""
    field, line = item["field"], item.get("applied_as") or ""
    name = field["field"].lower().replace(" ", "_")
    if line in lines:
        special = {"application_answer": "", "operator": "operator", "measures_of_success": "works when", "purpose": "works when"}
        if name == "parameters":
            return line, field.get("part") or ""
        if field["type"] == "Implementation":
            return line, f"way {str(field.get('id') or '').partition(':')[2]}"
        return line, special.get(name, name)
    return str(field.get("id") or ""), name


class State:
    """What ``esoi answer --json`` says is held and open, indexed by everything a reply may name it by."""

    def __init__(self, data: Mapping[str, Any]) -> None:
        self.data, self.intent = data, str(data.get("intent") or "")
        self.understood = [i for i in data.get("understood") or [] if isinstance(i, Mapping)]
        open_ = [i for i in data.get("open") or [] if isinstance(i, Mapping)]
        changes = [i for i in data.get("differs") or [] if isinstance(i, Mapping)]
        self.lines: Dict[str, str] = {i["applied_as"]: str(i["value"]) for i in self.understood if i["field"]["field"] == "Application Answer"}
        self.letters = {str(i["letter"]): i["applied_as"] for i in self.understood if i.get("letter") and i.get("applied_as")}
        self.held: Dict[Tuple[str, str], Mapping[str, Any]] = {}
        for i in self.understood:
            if "seen" in i:      # without it: what a solution is, not an answer of this intent
                self.held.setdefault(key_of(i, list(self.lines)), i)
        self.numbers = {str(i["number"]): key_of(i, list(self.lines)) for i in [*self.understood, *changes, *open_] if i.get("number")}
        self.parameters: Dict[str, set] = {}
        for i in [*self.understood, *open_]:
            if i["field"]["field"] == "Parameters" and i["field"].get("part") and i.get("applied_as"):
                self.parameters.setdefault(i["applied_as"], set()).add(i["field"]["part"])
        self.open = open_
        self.waiting = bool(changes) or any(not i.get("seen", True) for i in self.understood)

    def line(self, named: str, coming: Sequence[str] = ()) -> str:
        """The line a name means (its letter, id, number or words), or empty."""
        if named in self.lines:
            return named
        if named in self.letters:
            return self.letters[named]
        if named in self.numbers and self.numbers[named][0] in self.lines:
            return self.numbers[named][0]
        said = words_of(named)
        return next((i for i, text in self.lines.items() if words_of(text) == said), "") or next((c for c in coming if said and words_of(c) == said), "")


def braces(text: str, values: Mapping[str, str]) -> str:
    """A line with each value in braces said: ``Asleep by {asleep_by}`` reads with the value, or the value's name where there is none."""
    out = re.sub(r"\{(\w+)\}", lambda m: values.get(m.group(1)) or m.group(1).replace("_", " "), text)
    return out[:1].upper() + out[1:]


def serving_again(new: Mapping[str, Any], values: Mapping[str, str]) -> Dict[str, Any]:
    """A new solution's name and purpose without this use's values, which others do not share: ``Walk 20 minutes`` becomes ``Walk the chosen length``."""
    out = dict(new)
    for key in ("name", "purpose"):
        for name, value in sorted(values.items(), key=lambda v: -len(v[1])):
            if len(value) > 2 and out.get(key):
                out[key] = " ".join(re.sub(re.escape(value), f"the chosen {name.replace('_', ' ')}", str(out[key]), flags=re.I).split())
    return out


def parsed(reply: Any) -> Dict[str, Any]:
    text = str(reply or "")
    start, end = text.find("{"), text.rfind("}")
    try:
        found = json.loads(text[start:end + 1]) if 0 <= start < end else None
    except ValueError:
        found = None
    if not isinstance(found, dict):
        raise Unusable("the reply was not one JSON object")
    answers = found.get("answers", [])
    if not isinstance(answers, list) or not all(isinstance(a, dict) for a in answers):
        raise Unusable("\"answers\" has to be a list of objects")
    for name in ("keep", "cut"):
        value = found.get(name)
        if value not in (None, "") and not isinstance(value, str) and not (isinstance(value, list) and all(isinstance(v, (str, int)) for v in value)):
            raise Unusable(f"\"{name}\" has to be ids")
    if not set(found) <= {"answers", "keep", "keep_words", "cut", "cut_words", "said"}:
        raise Unusable(f"the object holds only answers, keep, keep_words, cut and cut_words, not {', '.join(sorted(set(found)))}")
    return found


class Checked:
    """A model's reply after the code's checks: the file for ESOI, what was dropped and why, what was said in two ways, and why keep or cut were refused."""

    def __init__(self, reply: Mapping[str, Any], state: State, words: str, ask: Callable[[str], str], asked: Sequence[Sequence[str]], levels: Dict[str, Optional[str]], handed: str = "",
                 failed: bool = False) -> None:
        self.state, self.words, self.ask, self.levels, self.handed, self.failed = state, words, ask, levels, handed, failed
        self.asked = {tuple(k) for k in asked}
        self.said = [words, *[s for s in state.data.get("said") or [] if isinstance(s, str)]]
        self.dropped: List[Dict[str, str]] = []
        self.differs: List[Dict[str, str]] = []
        self.refused: List[str] = []
        coming = [str(a.get("answer") or "") for a in reply.get("answers") or [] if str(a.get("about")) == "solution"]
        self.answers = [one for a in reply.get("answers") or [] if (one := self.answer(a, coming)) is not None]
        self.link()
        self.shape()
        self.one_saying_one_answer()
        if self.failed:
            self.keep_what_they_chose()
        if not self.differs and not self.asked and not any(a.get("change") for a in self.answers):
            self.read_again()
        self.file: Dict[str, Any] = {"said": words, "answers": self.answers}
        for name in ("keep", "cut"):
            if value := self.chosen(name, reply):
                self.file[name] = value

    def drop(self, what: Any, why: str) -> None:
        self.dropped.append({"answer": plain(what if isinstance(what, str) else json.dumps(what, ensure_ascii=False)), "why": why})

    def quotes(self, one: Dict[str, Any]) -> Dict[str, Any]:
        """Its origin, words and certainty, held to what was said."""
        if one.get("words") and not quoted(one["words"], self.said):
            self.drop(one["words"], "these words are not in what was said, so the answer is only a suggestion")
            one["words"] = ""
        if one.get("certainty_words") and not quoted(one["certainty_words"], self.said):
            one["certainty_words"] = ""
        origin = one.get("origin") if one.get("origin") in ("stated", "implied", "suggested") else ("implied" if one.get("words") else "suggested")
        one["origin"] = origin if one.get("words") else "suggested"
        unknown = str(one.get("certainty") or "").strip().lower() == "open" and not one.get("answer")
        if not unknown:
            level = None
            if one["origin"] == "stated" and one.get("certainty_words"):
                quote = str(one["certainty_words"])
                if quote not in self.levels:
                    self.levels[quote] = certainty_from_words(quote, self.ask)
                level = self.levels[quote]
            one["certainty"] = level or ""
            if not level:
                one["certainty_words"] = ""
        return {k: v for k, v in one.items() if v not in ("", None)}

    def settles(self, key: Tuple[str, str]) -> Tuple[str, str]:
        """While two sayings wait to be settled, an answer for the same value of a line they did not name means the one they were asked about."""
        same = [k for k in self.asked if k[1] and k[1] == key[1]]
        return same[0] if key not in self.asked and len(same) == 1 and not self.names(key[0]) else key

    def answer(self, given: Mapping[str, Any], coming: Sequence[str]) -> Optional[Dict[str, Any]]:
        state = self.state
        one = {k: v for k, v in given.items() if k in KEYS and k != "change" and v is not None}
        about, field = str(one.get("about") or "").strip(), str(one.get("field") or "").strip().lower().replace(" ", "_")
        named_by_number = False
        key: Optional[Tuple[str, str]] = None
        if about in OF_A_LINE:
            one["about"] = about
            target = str(one.get("for") or "").strip()
            line = state.line(target, coming) if target else (next(iter(state.lines)) if len(state.lines) == 1 else (coming[0] if len(coming) == 1 and not state.lines else ""))
            if self.handed in state.lines and line != self.handed and about in ("outcome", "knowledge", "way") and line not in coming and not self.names(line):
                line = self.handed      # what they say about how it went is about what was handed to them, unless they name another line
            if not line or (about == "outcome" and line not in state.lines):
                return self.drop(given, "it names no line of what to do that is here")
            one["for"] = line
        elif about in ADDS:
            one.pop("field", None)
            same = next((k for k, i in state.held.items() if i["field"]["type"].lower() == about and words_of(i["value"]) == words_of(one.get("answer"))), None)
            if same:
                return None      # it is held already, in these words
        elif about == "solution":
            if state.line(str(one.get("answer") or "")):
                return None
        else:
            if about == "intent" or about == state.intent:
                if field not in INTENT_FIELDS:
                    return self.drop(given, "an intent has a name and a vision, and nothing else is open there")
                key = (state.intent, field)
                one["about"] = "intent"
            elif about in state.numbers:
                key, named_by_number = state.numbers[about], re.search(rf"(?<!\d){re.escape(about)}(?!\d)", self.words) is not None
            elif line := state.line(about):
                field = "" if field in ("application_answer", "certainty") else str(one.get("field") or "").strip()
                if field not in ("", "operator", *state.parameters.get(line, ()), *(f for i, f in state.held if i == line)):
                    return self.drop(given, "this line has nothing of that name")
                key, one["about"], one["field"] = (line, field), line, field
                named_by_number = any(state.letters.get(letter) == line for letter in re.findall(r"\b[A-Z]\b", self.words))
            elif any(i == about for i, _ in state.held):
                key = next(k for k in state.held if k[0] == about)
                one["about"] = about
            else:
                return self.drop(given, "nothing that is open or held is named like this")
        if key is not None and key[0] != state.intent and (other := self.settles(key)) != key:
            key, one["about"], one["field"] = other, other[0], other[1]
        if values := one.get("values"):
            one["values"] = {n: self.quotes(dict(v)) if isinstance(v, Mapping) and "answer" in v else v for n, v in values.items()} if isinstance(values, Mapping) else {}
        meant = self.meant_to_change(given) or named_by_number
        if meant and quoted(one.get("words"), [self.words]):
            one["origin"] = "stated"      # they say they changed their mind, in these words: it is their answer
        one = self.quotes(one)
        if key is None:
            return one
        now = state.held.get(key)
        same = now is not None and bool(one.get("answer")) and words_of(now["value"]) == words_of(one["answer"])
        if same and not quoted(one.get("words"), [self.words]):
            return None      # what is held, said again by the model and not by them: it is not a mention, so it stays as it is
        if now is None or not now.get("seen", True) or not one.get("answer") or same:
            return one
        if one["origin"] == "stated" and (key in self.asked or not key[1] and any(k[0] == key[0] for k in self.asked)) or meant:
            return {**one, "change": True} if one["origin"] == "stated" else one
        if not quoted(one.get("words"), [self.words]):
            return self.drop(given, "it differs from an earlier answer and nothing in this reply says so")
        self.differs.append({"about": key[0], "field": key[1], "label": str(now.get("label") or key[1]), "before": str(now["value"]), "before_words": str(now.get("words") or ""),
                             "now": str(one["answer"]), "words": str(one.get("words") or ""), "exact_field": dict(now["field"])})
        return one

    def names(self, line: str) -> bool:
        """Whether this reply names the line, by its letter or its words."""
        return any(ident == line and re.search(rf"\b{letter}\b", self.words) for letter, ident in self.state.letters.items() if letter != "A") or bool(line) and words_of(self.state.lines.get(line)) in words_of(self.words)

    def shape(self) -> None:
        """What ESOI asks of the form, put right by code where there is one right way: a solution that is here is named by its key, a line says its values and not their names, and what belongs to
        the solution (its measure, its ways) names a value in braces instead of saying this use's value."""
        here = dict(self.state.data.get("solutions_here") or {})
        by_name = {words_of(n): key for key, s in here.items() for n in (key, key.rpartition("/")[2], s.get("name")) if n}
        values: Dict[str, Dict[str, str]] = {}
        for i in self.state.understood:
            if i["field"]["field"] == "Parameters" and i["field"].get("part") and i.get("applied_as") and i.get("value"):
                values.setdefault(i["applied_as"], {})[i["field"]["part"]] = str(i["value"])
        written: Dict[str, str] = {}      # a new solution is written once and named by the other lines that use it
        for one in self.answers:
            if one.get("about") != "solution":
                continue
            if "solution" in one:
                key = one["solution"] if one["solution"] in here else by_name.get(words_of(one["solution"]))
                if key:
                    one["solution"], _ = key, one.pop("new", None)
                    takes = here[key].get("parameters")
                    if isinstance(takes, Mapping) and isinstance(one.get("values"), Mapping):
                        one["values"] = {n: v for n, v in one["values"].items() if n in takes}
                elif "new" not in one:
                    name = str(one.pop("solution"))
                    if words_of(name) not in ("new", ""):
                        one["new"] = {"name": name, "purpose": str(one.get("answer") or name)}
                else:
                    one.pop("solution")
            own = {n: str(v.get("answer") if isinstance(v, Mapping) else v) for n, v in (one.get("values") or {}).items() if v not in ("", None)}
            one["answer"] = braces(str(one.get("answer") or ""), own)
            values[str(one["answer"])] = own
            if isinstance(one.get("new"), Mapping):
                one["new"] = serving_again(one["new"], own)
                name = words_of(one["new"].get("name"))
                if name in written:
                    one.pop("new")
                    one["solution"] = written[name]
                elif name:
                    from esoi.structure.intent_registry.tables import id_of
                    written[name] = id_of(str(one["new"]["name"]), 8)
        for one in self.answers:
            if one.get("about") in ("measure", "way"):
                own = values.get(one.get("for"), {})
                text = str(one.get("answer") or "")
                for name, value in sorted(own.items(), key=lambda v: -len(v[1])):
                    pieces = words_of(value).split()
                    if len(value) > 2 and pieces:
                        text = re.sub(r"(?<![\w{])" + r"[\W_]+".join(map(re.escape, pieces)) + r"(?![\w}])", "{" + name + "}", text, flags=re.I)
                one["answer"] = re.sub(r"\{(\w+)\}", lambda m: m.group(0) if m.group(1) in own else m.group(1).replace("_", " "), text)

    def one_saying_one_answer(self) -> None:
        """Words that are something worth knowing, or a way to do it, are not also another value of what was settled. A line said anew goes with the change of its value: it is not a second
        difference. The same lesson given twice is kept once."""
        changed = {a.get("about") for a in self.answers if a.get("change")} | {k[0] for k in self.asked}
        for d in [d for d in self.differs if not d["field"] and d["about"] in changed]:
            self.differs.remove(d)
            for a in self.answers:
                if a.get("about") == d["about"] and not a.get("field") and a.get("origin") == "stated":
                    a["change"] = True
        lessons: List[Tuple[Any, str]] = []
        for a in [a for a in self.answers if a.get("about") == "knowledge"]:
            said = words_of(a.get("words") or a.get("answer"))
            if any(line == a.get("for") and (said in other or other in said) for line, other in lessons):
                self.answers.remove(a)
            lessons.append((a.get("for"), said))
        other = [words_of(a.get("words")) for a in self.answers if a.get("about") in ("knowledge", "way") and a.get("words")]
        clashing = [d for d in self.differs if d["field"] and d["words"] and any(words_of(d["words"]) in o or o in words_of(d["words"]) for o in other)]
        for d in clashing:
            self.differs.remove(d)
            self.answers = [a for a in self.answers if not (a.get("about") == d["about"] and a.get("field") == d["field"])]
            self.drop(d["now"], "the same words are something to know or a way to do it, so the settled value stays")

    def keep_what_they_chose(self) -> None:
        """After something did not work, what they chose stays until they say otherwise. A new value of it counts only when the second reading finds it too; else what they said is another way
        to do the same line, which takes nothing away."""
        doubted = [d for d in self.differs if d["about"] == self.handed and d["field"]]
        if not doubted:
            return
        found = {(d["about"], d["field"]) for d in self.changed_now()}
        for d in [d for d in doubted if (d["about"], d["field"]) not in found]:
            self.differs.remove(d)
            self.answers = [a for a in self.answers if not (a.get("about") == d["about"] and a.get("field") == d["field"])]
            if not any(a.get("about") in ("way", "solution") for a in self.answers):
                words = d["words"] or d["now"]
                self.answers.append({"about": "way", "for": self.handed, "answer": words[:1].upper() + words[1:], "origin": "stated", "words": words})

    def read_again(self) -> None:
        """A second reading for one thing only: whether their words say a settled answer differently. A report or a lesson that was taken for it would pass over what they now want."""
        self.differs += self.changed_now()

    def changed_now(self) -> List[Dict[str, Any]]:
        """The settled answers their words now say differently, by a reading that asks only that."""
        settled = {key: item for key, item in self.state.held.items() if item.get("seen") and item.get("value") and (item["field"]["field"] == "Parameters" or key[0] == self.state.intent)}
        out: List[Dict[str, Any]] = []
        if not settled or not words_of(self.words):
            return out
        listed = [{"n": n, "question": item.get("label"), "answer": item.get("value"), "of": self.state.lines.get(key[0], "")} for n, (key, item) in enumerate(settled.items(), 1)]
        reply = self.ask("\n".join((
            "A person had settled these answers about what they want and will do.", "SETTLED ANSWERS:", json.dumps(listed, ensure_ascii=False), "", f"They now say: \"{self.words}\"", "",
            "Which of these answers do their words now say differently, as what they want, can or will do FROM NOW ON? Not a change: agreeing, how one attempt went, what happened once, advice, "
            "something worth knowing, another way of doing the same, or a new thing to do.",
            "Reply with one JSON object only: {\"changed\": [{\"n\": number, \"now\": the new answer, \"words\": their exact words that say it}]}. Usually the list is empty.")))
        text = str(reply or "")
        try:
            found = json.loads(text[text.find("{"):text.rfind("}") + 1]).get("changed")
        except (ValueError, AttributeError):
            found = None
        if not isinstance(found, list):
            raise Unusable("the reading of what changed was not {\"changed\": [...]}")
        keys = list(settled)
        for one in found:
            n = one.get("n") if isinstance(one, Mapping) else None
            if not isinstance(n, int) or not 0 < n <= len(keys) or not quoted(one.get("words"), [self.words]):
                continue
            key, item = keys[n - 1], settled[keys[n - 1]]
            if one.get("now") and words_of(one["now"]) != words_of(item["value"]):
                out.append({"about": key[0], "field": key[1], "label": str(item.get("label") or key[1]), "before": str(item["value"]), "before_words": str(item.get("words") or ""),
                            "now": str(one["now"]), "words": str(one["words"]), "exact_field": dict(item["field"])})
        return out

    def link(self) -> None:
        """A line serves a problem or an ideal only by words or an id that are really there, in this reply or held; any other link is left out."""
        for name, about in (("problems", "problem"), ("ideals", "ideal")):
            there = {words_of(a.get("answer")): str(a.get("answer")) for a in self.answers if a.get("about") == about}
            for (ident, _), item in self.state.held.items():
                if item["field"]["type"].lower() == about:
                    there.update({words_of(item["value"]): ident, words_of(ident): ident})
            for one in self.answers:
                if one.get("about") == "solution" and name in one:
                    given = [one[name]] if isinstance(one[name], str) else list(one[name]) if isinstance(one[name], list) else []
                    kept = [there[words_of(g)] for g in given if words_of(g) in there]
                    one.pop(name)
                    if kept:
                        one[name] = kept

    def meant_to_change(self, given: Mapping[str, Any]) -> bool:
        return bool(given.get("change")) and quoted(given.get("change_words"), [self.words])

    def chosen(self, name: str, reply: Mapping[str, Any]) -> Any:
        """``keep`` or ``cut``, only with the person's own words for it in this reply."""
        value = reply.get(name)
        ids = [str(v).strip() for v in ([value] if isinstance(value, str) else value or []) if str(v).strip()]
        if not ids:
            return None
        quote = reply.get(f"{name}_words")
        quote = " ... ".join(str(q) for q in quote) if isinstance(quote, list) else " ... ".join(str(q) for q in quote.values()) if isinstance(quote, dict) else quote
        if not quoted(quote, [self.words]):
            self.refused.append(f"\"{name}\" needs \"{name}_words\": their own words, from this reply, that say so. Leave \"{name}\" out if they did not say it")
            return None
        if name == "keep" and any(words_of(quote) in words_of(a.get("words")) for a in self.answers if a.get("words") and a.get("origin") == "stated"):
            self.refused.append("the \"keep_words\" are the words of an answer, which is not a yes. Leave \"keep\" out unless other words of theirs say yes")
            return None
        if ids == ["all"]:
            return "all" if self.state.waiting else None
        known = []
        for ident in ids:
            if ident in self.state.numbers or ident in self.state.letters or ident in self.state.lines or any(i == ident for i, _ in self.state.held):
                known.append(ident)
            else:
                self.drop(f"{name} {ident}", "nothing that is here is named like this")
        return known


def solutions_for(queue: Any, words: str, state: State) -> Dict[str, Any]:
    """The solutions the model is shown: all of a few, else the ones the finder says these words concern, with those the intent applies."""
    here = dict(state.data.get("solutions_here") or {})
    if len(here) <= SHOWN_SOLUTIONS:
        return here
    try:
        found = (queue.finder or RecordsIndex()).relevant(words, queue.folder or ".", limit=SHOWN_SOLUTIONS)["solutions"]
    except Exception:  # noqa: BLE001 -- a finder that cannot read the records leaves the first ones
        found = []
    ids = [str(f["solution_id"]).rpartition("/")[2] for f in found]
    ranked = sorted((k for k in here if k.rpartition("/")[2] in ids), key=lambda k: ids.index(k.rpartition("/")[2]))
    return {k: here[k] for k in [*ranked, *(k for k in here if k not in ranked)][:SHOWN_SOLUTIONS]}


def reuse(queue: Any, file: Mapping[str, Any], state: State, ask: Callable[[str], str]) -> None:
    """A line the model described as new is looked up among the solutions that are here: the finder's candidates for that line, and one reading of whether one of them does its job.
    Where one does, the line names it, and keeps the values that are its parameters'. An unusable reading leaves the lines as they are, which the person sees and can change."""
    here = dict(state.data.get("solutions_here") or {})
    lines = [a for a in file.get("answers") or [] if a.get("about") == "solution" and isinstance(a.get("new"), Mapping)]
    if not here or not lines:
        return
    listed, shown = [], {}
    for n, line in enumerate(lines, 1):
        near = solutions_for(queue, f"{line.get('answer')} {line['new'].get('purpose', '')}", state)
        shown.update(near)
        values = {k: v.get("answer") if isinstance(v, Mapping) else v for k, v in (line.get("values") or {}).items()}
        listed.append({"n": n, "line": line.get("answer"), "would be for": line["new"].get("purpose"), "values": values})
    reply = ask("\n".join((
        "Each line below was about to be written as a new solution. A solution that is already here is used again when it does the same job, with other values for its parameters.",
        "LINES:", json.dumps(listed, ensure_ascii=False), "SOLUTIONS HERE:", json.dumps(shown, ensure_ascii=False), "",
        "For each line that one of these solutions can do, give the line's n, the solution's key, and the line's values under that solution's parameter names. Leave out a line none of them can do.",
        "Reply with one JSON object only: {\"same\": [{\"n\": 1, \"solution\": key, \"values\": {parameter: value}}]}")))
    text = str(reply or "")
    try:
        found = json.loads(text[text.find("{"):text.rfind("}") + 1]).get("same") or []
    except (ValueError, AttributeError):
        return
    for one in found if isinstance(found, list) else []:
        n, key = (one.get("n"), one.get("solution")) if isinstance(one, Mapping) else (None, None)
        if not isinstance(n, int) or not 0 < n <= len(lines) or key not in shown:
            continue
        line, takes = lines[n - 1], shown[key].get("parameters")
        old = [v for v in (line.get("values") or {}).values()]
        values = {}
        for name, value in (one.get("values") or {}).items() if isinstance(one.get("values"), Mapping) else ():
            same = next((v for v in old if words_of(v.get("answer") if isinstance(v, Mapping) else v) == words_of(value)), None)
            if same is not None and (not isinstance(takes, Mapping) or name in takes):      # only a value the line had, under a parameter the solution takes
                values[name] = same
        line.pop("new")
        line["solution"], line["values"] = key, values
        for part in file["answers"]:      # its measure and its ways are the solution's own already
            if part.get("about") in ("measure", "way") and part.get("for") == line.get("answer"):
                part["about"] = ""
    file["answers"][:] = [a for a in file["answers"] if a.get("about")]


def compact(item: Mapping[str, Any]) -> Dict[str, Any]:
    field = item["field"]
    out = {"number": item.get("number"), "letter": item.get("letter"), "id": item.get("applied_as") or field.get("id"), "field": field.get("part") or field.get("field"),
           "of": field.get("type"), "is": item.get("label"), "answer": item.get("value"), "asks": item.get("question"), "options": item.get("options"),
           "seen by them": item.get("seen")}
    return {k: v for k, v in out.items() if v not in (None, "", [])}


def prompt(state: State, words: str, screen: str, solutions: Mapping[str, Any], kind: str = "", handed: str = "") -> str:
    """The prompt of one reading, from the instructions and the form ``esoi answer`` gives."""
    data = state.data
    task = ("A person replies to the screen below. Take their reply apart into answers, keep and cut." if screen else
            "A person says what is on their mind. Give back, in one go, everything their words state or imply about everything that is open. "
            "Include every open thing you can suggest well, marked suggested. For each thing to do, give its line, its values, one way, and how to tell that it works.")
    line = next((letter for letter, ident in state.letters.items() if ident == handed), "")
    if kind == "answer-application-question":
        task = ("A person was asked the numbered questions on the screen below and says something. Every question their words answer is one answer {\"about\": its number, \"answer\": the value, "
                "\"origin\": \"stated\", \"words\": their words}, also when they said the same about another line before. Answers about what else is open are taken too.")
    if line and kind == "carry-out":
        task = (f"A person was handed line {line} on the screen below to do, and says something. Only when they say they did it or tried it, how it went is one answer {{\"about\": \"outcome\", \"for\": \"{line}\", \"answer\": \"pass\" or \"fail\", "
                "\"origin\": \"stated\", \"words\": their words}. Answers about what is open are taken too.")
    if line and kind == "look-back":
        task = (f"What line {line} says did not work, and the person says what should change. Another way of doing the same thing (\"next time ...\") is {{\"about\": \"way\", \"for\": \"{line}\"}}; something worth "
                f"knowing is {{\"about\": \"knowledge\", \"for\": \"{line}\"}}; another value is {{\"about\": \"{line}\", \"field\": the parameter}}. Add a new solution line only for a different thing to do.")
    parts = [task, "\n".join(data.get("how") or []), "\n".join(RULES)]
    parts += [f"THE SCREEN THEY ARE ANSWERING:\n{screen}"] if screen else []
    if data.get("understood"):
        parts.append("HELD SO FAR:\n" + json.dumps([compact(i) for i in state.understood if "seen" in i], ensure_ascii=False))
    parts.append("OPEN:\n" + json.dumps([compact(i) for i in state.open], ensure_ascii=False))
    if solutions:
        parts.append("SOLUTIONS THAT ARE HERE ALREADY. When one of them does a line's job, give \"solution\": its key, with \"values\" for its parameters, and no \"new\":\n" + json.dumps(solutions, ensure_ascii=False))
    parts.append("THE FORM of one answer of each sort:\n" + json.dumps(data.get("answer_with") or {}, ensure_ascii=False))
    if data.get("said"):
        parts.append("WHAT THEY SAID BEFORE:\n" + "\n".join(f"\"{s}\"" for s in data["said"][-5:]))
    parts.append(f"WHAT THEY SAY NOW:\n\"{words}\"")
    return "\n\n".join(parts)


def take_reply(queue: Any, person: str, words: str, ask: Callable[[str], str], intent: str = "", new: bool = False) -> Dict[str, Any]:
    """``{"ok", "status", "message", "intent", "written", "dropped", "asks", "handed"}``. ``status``: ``written``; ``contradiction`` (with ``contradictions``, each with the earlier saying and this
    one; nothing is written); ``not_understood`` (the model gave nothing usable twice; nothing is written); ``refused`` (ESOI would not write it, with its reason)."""
    named = [intent] if intent and not new else []
    listed = queue.json(["answer", *named, "--json", "--person", person, *(["--new"] if new else [])], as_ai=True)
    if listed.get("error"):
        return {"ok": False, "status": "refused", "message": plain(listed["error"]), "dropped": []}
    state = State(listed)
    book = dict(queue.answers.read())
    reply_key, asked_key = f"reply:{person}:{state.intent}:{digest(words)}", f"two-ways:{person}:{state.intent}"
    now = digest([listed.get("understood"), listed.get("open")])
    if not new and isinstance(book.get(reply_key), dict) and book[reply_key].get("state") == now:
        return {**book[reply_key]["result"], "repeat": True}
    asked = (book.get(asked_key) or {}).get("keys") or []
    current: Mapping[str, Any] = {}
    if state.intent and not new:
        offered = queue.offer(person, state.intent)
        current = next((a for a in [*offered.get("asks", []), *offered.get("handed", [])] if a.get("takes") == "words"), {})
    kind, handed = str(current.get("kind") or ""), str(current.get("applied_id") or "")
    handed = handed if kind in ("carry-out", "look-back") else ""
    base = prompt(state, words, str(current.get("text") or ""), solutions_for(queue, words, state), kind, handed)
    if asked:
        base += "\n\nThey were just shown two different sayings of theirs about these and asked what holds now: " + json.dumps((book.get(asked_key) or {}).get("shown"), ensure_ascii=False)
    levels: Dict[str, Optional[str]] = {}
    problem, status = "", "not_understood"
    for last in (False, True):
        try:
            reading = ask(base + (f"\n\nYour last reply could not be used: {problem}\nGive the whole object again, put right." if problem else ""))
            checked = Checked(parsed(reading), state, words, ask, asked, levels, handed, kind == "look-back")
        except Unusable as error:
            problem, status = str(error), "not_understood"
            continue
        except Exception as error:  # noqa: BLE001 -- a model call that fails is a reply that cannot be used
            problem, status = f"no reply ({type(error).__name__})", "not_understood"
            continue
        if checked.refused and not last:
            problem = "; ".join(checked.refused)
            continue
        for why in checked.refused:
            checked.drop(why.split("\"")[1] if "\"" in why else "keep", "their own words did not say it, so nothing is kept or cut for it")
        if checked.differs:
            book = dict(queue.answers.read())
            book[asked_key] = {"keys": [[d["about"], d["field"]] for d in checked.differs], "shown": [{"about": d["about"], "field": d["field"], "before": d["before"], "now": d["now"]} for d in checked.differs]}
            queue.answers.write(book)
            said = "; ".join(f"{d['label']}: earlier \"{d['before_words'] or d['before']}\", now \"{d['words'] or d['now']}\"" for d in checked.differs)
            return {"ok": False, "status": "contradiction", "intent": state.intent, "contradictions": checked.differs, "dropped": checked.dropped,
                    "message": plain(f"You said two different things, so nothing was changed. What holds now? {said}")}
        reuse(queue, checked.file, state, ask)
        written = apply(queue, person, checked.file, state.intent, new)
        for number in (2, 3):      # another intent has the name suggested for a new one: it is a suggestion, so it gets a number, which they can change
            name = next((a for a in checked.file["answers"] if a.get("about") == "intent" and a.get("field") == "name"), None)
            if not name or not re.search(r"an intent '[^']+' already exists", str(written.get("error") or "")):
                break
            name["answer"] = f"{str(name['answer']).rstrip(' 23')} {number}"
            written = apply(queue, person, checked.file, state.intent, new)
        if written.get("error"):
            problem, status = plain(written["error"]), "refused"
            continue
        ident = str(written.get("intent") or state.intent)
        after = queue.offer(person, ident)
        result = {"ok": True, "status": "written", "intent": ident, "written": written.get("written") or [], "dropped": checked.dropped,
                  "asks": after.get("asks", []), "handed": after.get("handed", []),
                  "message": "Taken in." if written.get("written") else "Your words are kept. Nothing in them answered what is open."}
        fresh = queue.json(["answer", ident, "--json", "--person", person], as_ai=True)
        book = dict(queue.answers.read())
        book.pop(asked_key, None)
        book[f"reply:{person}:{ident}:{digest(words)}"] = {"status": "applied", "state": digest([fresh.get("understood"), fresh.get("open")]), "result": result}
        queue.answers.write(book)
        return result
    message = ("I could not understand that reply well enough to write it down, so nothing was changed. Please say it again in other words." if status == "not_understood" else
               f"Nothing was changed, because it could not be written down as understood: {problem}")
    return {"ok": False, "status": status, "intent": state.intent, "message": plain(message), "reason": problem, "dropped": []}


def apply(queue: Any, person: str, file: Mapping[str, Any], intent: str, new: bool) -> Dict[str, Any]:
    """``esoi answer INTENT --from FILE --person KEY --by ai --apply``; the file holds the person's words and is removed after."""
    handle, path = tempfile.mkstemp(prefix="reply_", suffix=".json")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            json.dump(dict(file), out, ensure_ascii=False)
        return queue.json(["answer", *([intent] if intent else []), "--from", path, "--person", person, "--by", "ai", "--json", "--apply", *(["--new"] if new else []), *(["--may-decide"] if queue.may_decide else [])], as_ai=True)
    finally:
        os.unlink(path)
