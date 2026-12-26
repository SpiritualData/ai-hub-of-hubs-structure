"""Specify what work settles: one reading of what was said and done says what should hold beyond it, and code writes it through the specifications' own writer.

The reading is a model's. Code holds it to what it can tell: the words an item rests on stand whole in what was said and are enough to say something, a place it names exists, what was found in the work
is written as a finding and never as somebody's rule, and what is specified already is not added again. Whether the words bear the item out is the model's judgement, so each item keeps them beside it."""
from __future__ import annotations

import datetime
import logging
import re
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import Lazy, implementation

from hubofhubs.intelligence.critical_thinking.esoi_application.any_script import size_of, words_in
from hubofhubs.intelligence.critical_thinking.esoi_application.apply import RecordFieldEdit
from hubofhubs.intelligence.critical_thinking.response_quality.levelled_rating import parse_json
from hubofhubs.intelligence.critical_thinking.what_work_settles.view import linked, live, one_line, telling, view_of
from hubofhubs.world.model_plumbing.interface import ModelPlumbing
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

log = logging.getLogger("hubofhubs.what_work_settles")
TIER = "fast"
WRITING_TIER = "balanced"          # who writes what is kept: it is read again in every later session, and the small model, which tells well that there is something, loses whose or what exactly it is
READINGS = 3                      # the first, and up to two more while something was refused or left unfinished, with why
CONVERSATION, REPORT = 12_000, 6_000      # characters of each that are read, the newest of the conversation and the start of the report
ENOUGH = 3                        # words a quote needs at least, unless it is all that somebody said in that turn
TABLE = {"intent": "intents", "problem": "problems", "ideal": "ideals", "solution": "solutions", "alternative": "implementations"}
FIELDS = {
    "intent": ("name", "vision_statement", "opportunities", "background"),
    "problem": ("name", "description", "who_has_it", "significance", "context", "constraints", "workarounds"),
    "ideal": ("name", "principle", "state_description", "hints_of_measurement"),
    "solution": ("name", "approach", "purpose", "description", "out_of_scope", "measures_of_success"),
    "alternative": ("name", "description", "advantages", "disadvantages"),
}
#: What a new one can't do without: its name and what it says in one line, and for a solution also whom it serves and how success is told, since nothing can be chosen or finished by it otherwise.
NEEDED = {"solution": ("name", "approach", "purpose", "measures_of_success")}
#: What says something only when no other text says it already.
LEADING = {"name", "vision_statement", "approach", "purpose", "principle", "measures_of_success"}
OPTIONAL = {"opportunities", "background", "who_has_it", "significance", "context", "constraints", "workarounds", "state_description", "description", "advantages", "disadvantages"}
SAID_ALREADY = 0.8                # the share of its telling words that one other text has, from which an optional field only repeats it
VISION_AGAIN = 0.7                # the same for an ideal and the vision: "it matters to know whether" before the vision's own words adds nothing by which to choose
LINKS = {"problem_ids": "problems", "ideal_ids": "ideals"}
KNOWLEDGE_KINDS = ("assumption", "best guess", "evidence", "theory", "perspective", "lesson")
#: The order things are written in, so that what others name is there first.
#: How each new specification is told to the person it was kept for: the sentence that was kept, in words that need no knowledge of how specifications are built.
TOLD = {"intent": "What this is for", "problem": "What is wrong today", "ideal": "What good looks like", "solution": "How to get there", "alternative": "A way to do it"}
SAYS = {"intent": "vision_statement", "problem": "description", "ideal": "principle", "solution": "approach", "alternative": "description"}
FIRST = ("intent", "problem", "ideal", "solution", "alternative", "milestone", "knowledge", "change", "retire")
SENTENCE = re.compile(r"((?<=[.!?])[ \t]+|(?<=[。！？])|\s*\n\s*)")      # where one sentence ends and the next begins
EM_DASH = re.compile(r"\s*—\s*")


class Refused(ValueError):
    """Why one thing is not written, in words the next reading can act on."""


@dataclass
class Writing:
    """The writing of one reading: the edits' writer, what is specified now, and the ids that the names given in the reading came to stand for."""
    writer: RecordFieldEdit
    subject: str
    said: Mapping[str, Any]
    today: str
    tables: Mapping[str, Mapping[str, Mapping[str, Any]]]
    where: str = ""                                # what the place says it is
    ids: Dict[str, str] = field(default_factory=dict)
    new: List[str] = field(default_factory=list)      # the ids of what was added
    plan: bool = False                             # whether they describe a project or a plan of their own
    ideal_asked: bool = False                      # whether a plan without an ideal was given back for one
    kept: List[str] = field(default_factory=list)
    refused: List[str] = field(default_factory=list)

    # ---- what code can tell about one item ----------------------------------------------------------------------------------------------------------------------------------------

    def quoted(self, item: Mapping[str, Any]) -> Tuple[str, str]:
        """``(the words it rests on, whose they are)``: the person's; for something found out while working, the report's; for what the whole work is, also what its place says of itself."""
        words = one_line(item.get("words"))
        for whose, turns in (("person", own_turns(self.said)), ("work", [str(self.said.get("report") or "")] if item.get("type") == "knowledge" else []), ("place", [self.where] if item.get("type") == "intent" else [])):
            if any(stands_in(words, turn) for turn in turns):
                return words, whose
        raise Refused(f"the words {words[:80]!r} are not in what was said, or are too few to say it; copy the whole phrase it rests on exactly")

    def settled(self, item: Mapping[str, Any]) -> bool:
        """Whether an item rests on more than what its place says of itself, or can't be told to rest on anything, which its writing then says."""
        try:
            return self.quoted(item)[1] != "place"
        except Refused:
            return True

    def settles(self, answer: Mapping[str, Any]) -> bool:
        """Whether a reading found anything to keep: an intent that only repeats what the place says of itself settles nothing."""
        return any(isinstance(item, Mapping) and self.settled(item) for item in answer.get("keep") or ())

    def unfinished(self) -> List[str]:
        """What this reading began and the specifications can't be worked by yet: a problem that no solution takes on, a solution for no problem, a plan with no solution."""
        solutions = live(self.tables.get("solutions", {}))
        taken_on = set().union(*(linked(row, "problem_ids") for row in solutions.values()))
        return [f"the problem [{ident}] {self.name_of(ident)!r} has no solution: add the solution their words describe with its milestones, or name the problem in the problem_ids of one that is there with a change"
                for ident in self.new if ident in live(self.tables.get("problems", {})) and ident not in taken_on] + \
               [f"the solution [{ident}] {self.name_of(ident)!r} says for no problem that it solves it: add its problem_ids with a change, and the problem first if it is not there"
                for ident in self.new if ident in solutions and not linked(solutions[ident], "problem_ids")] + \
               (["they describe a plan and it has no solution yet: add one for each strand of the work, by which it can be carried out and finished, with what is done in an order as its milestones"]
                if self.plan and not solutions else []) + self.without_an_ideal()

    def without_an_ideal(self) -> List[str]:
        """A plan that says what is wrong and not yet what good looks like, by which one way is told to be better than another. Asked once, since their words may not say it."""
        problems = [ident for ident in self.new if ident in live(self.tables.get("problems", {}))]
        if not self.plan or not problems or self.ideal_asked or live(self.tables.get("ideals", {})):
            return []
        self.ideal_asked = True
        return [f"the plan has no ideal yet: when their words say what good looks like for {' or '.join(f'[{ident}]' for ident in problems)}, add it as an ideal with its problem_ids, "
                "and add its id to the ideal_ids of the solution with a change"]

    def place(self, given: Any, *tables: str) -> str:
        """The id that a place given in the reading stands for."""
        name = self.ids.get(one_line(given), one_line(given))
        if not any(name in self.tables.get(table, {}) for table in tables):
            raise Refused(f"{name or 'nothing'!r} is none of the {' or '.join(tables)} that exist or that you add")
        return name

    def places(self, given: Any, *tables: str) -> List[str]:
        names = given if isinstance(given, (list, tuple)) else [given]
        return list(dict.fromkeys(self.place(name, *tables) for name in names if one_line(name) and self.ids.get(one_line(name)) != ""))

    # ---- one item ---------------------------------------------------------------------------------------------------------------------------------------------------------------------

    def write(self, item: Mapping[str, Any]) -> None:
        kind = one_line(item.get("type"))
        try:
            if kind not in FIRST:
                raise Refused(f"{kind!r} is no type of specification; the types are {', '.join(FIRST)}")
            words, whose = self.quoted(item)
            line = getattr(self, "write_" + (kind if kind in ("milestone", "knowledge", "change", "retire") else "new"))(item, words, whose)
        except Refused as why:
            self.refused.append(f"{kind or 'an item'} {label(item)!r}: {why}")
            return
        except Exception:      # noqa: BLE001  the place failed on this one: what was written before it is there and has to be told
            log.warning("one thing could not be written", exc_info=True)
            self.refused.append(f"{kind or 'an item'} {label(item)!r}: the place it goes to failed")
            return
        if line:
            self.kept.append(line)
        self.tables = self.writer.read(self.subject)

    def carry_out(self, change: Mapping[str, Any], words: str) -> Mapping[str, Any]:
        answer = self.writer.apply({"subject": self.subject, "edit": {"by": "ai", "words": words, **change}})
        if not answer.get("applied"):
            raise Refused(str(answer.get("reason") or "it could not be written"))
        return answer

    def write_new(self, item: Mapping[str, Any], words: str, whose: str) -> str:
        kind = str(item["type"])
        fields = {name: tidy(item.get(name)) for name in FIELDS[kind] if one_line(item.get(name))}
        missing = [name for name in NEEDED.get(kind, FIELDS[kind][:2]) if not fields.get(name)]
        if missing:
            raise Refused(f"it needs its {' and its '.join(missing)}")
        for column, table in LINKS.items():
            if item.get(column):
                fields[column] = ";".join(self.places(item[column], table))
        fields = {name: value for name, value in fields.items() if value}
        fields = self.without_repeats(kind, fields)
        if kind == "ideal" and self.only_the_vision(fields):
            self.ids[one_line(item.get("as")) or fields["name"]] = self.ids[fields["name"]] = ""      # what names it later finds nothing to link to, and that is no fault
            return ""
        if kind == "alternative":
            fields["solution_id"] = self.place(item.get("about"), "solutions")
        elif kind != "intent" and item.get("about"):
            fields["intent_id"] = self.place(item["about"], "intents")
        if kind == "intent" and live(self.tables.get("intents", {})) and not item.get("about"):
            raise Refused("there is an intent already, and it is kept: when it covers too little, change its name and its vision_statement so that it covers this too")
        if kind == "intent" and item.get("about"):
            fields["implements"] = self.place(item["about"], "solutions")
        answer = self.carry_out({"kind": "record_add", "table": TABLE[kind], "key": fields["name"], "fields": fields}, words)
        if one_line(item.get("as")):
            self.ids[one_line(item["as"])] = str(answer["target"])
        self.ids.setdefault(fields["name"], str(answer["target"]))
        if answer.get("created"):
            self.new.append(str(answer["target"]))
        return told(kind, fields) if answer.get("created") else ""

    def without_repeats(self, kind: str, fields: Mapping[str, str]) -> Dict[str, str]:
        """The fields without an optional one that says nothing which the item's other fields, or one specification that is there, do not say already: each text is read again in every session."""
        kept = dict(fields)
        there = [telling(" ".join(one_line(value) for name, value in row.items() if name in OPTIONAL or name in LEADING)) for table in ("intents", "problems", "ideals", "solutions") for row in live(self.tables.get(table, {})).values()]
        for name in [name for name in fields if name in OPTIONAL and name not in NEEDED.get(kind, FIELDS[kind][:2])]:
            said, others = telling(fields[name]), telling(" ".join(str(value) for other, value in kept.items() if other != name and other not in LINKS))
            if said and any(len(said & text) >= SAID_ALREADY * len(said) for text in (others, *there)):
                del kept[name]
        return kept

    def only_the_vision(self, fields: Mapping[str, str]) -> bool:
        """Whether an ideal says no more than the vision of the intent, by which nothing could be told to be better than another."""
        said = telling(fields["principle"])
        visions = [telling(one_line(row.get("vision_statement"))) for row in live(self.tables.get("intents", {})).values()]
        return any(vision and len(said & vision) >= VISION_AGAIN * len(said) for vision in visions)

    def write_milestone(self, item: Mapping[str, Any], words: str, whose: str) -> str:
        sentence = tidy(item.get("sentence"))
        if not sentence:
            raise Refused("it needs its sentence: what is true when it is reached")
        fields = {name: one_line(item[name]) for name in ("target", "met") if one_line(item.get(name))}
        target = self.place(item.get("about"), "solutions")
        answer = self.carry_out({"kind": "milestone_add", "target": target, "key": sentence, "fields": fields}, words)
        if not answer.get("created"):
            return ""
        return f"Reached on {fields['met']}: {sentence}" if fields.get("met") else f"To reach{' by ' + fields['target'] if fields.get('target') else ''}: {sentence}"

    def write_knowledge(self, item: Mapping[str, Any], words: str, whose: str) -> str:
        claim, kind = tidy(item.get("claim")), one_line(item.get("kind")).lower() or "lesson"
        if not claim:
            raise Refused("it needs its claim")
        about = self.places(item.get("about"), "solutions", "intents")
        if not about:
            raise Refused("it needs what it is about: the id of a solution or of the intent")
        replaces = [self.place(name, "knowledge") for name in (item["replaces"] if isinstance(item.get("replaces"), list) else [item.get("replaces")]) if one_line(name)]
        who = one_line(self.said.get("person")) or "the person"
        said = f': "{words}"' if getattr(self.writer.source, "quotes", True) else ""      # where others may read it, only who and when
        source = f"person:{who}, {self.today}{said}" if whose == "person" else f"found while working, {self.today}{said}"
        answer = self.carry_out({"kind": "record_add", "table": "knowledge", "key": claim, "fields": {
            "claim": claim, "kind": "evidence" if whose == "work" else kind if kind in KNOWLEDGE_KINDS else "lesson", "source": source, "solution_ids": ";".join(about), **({"replaces": ";".join(replaces)} if replaces else {})}}, words)
        gone = "; ".join(self.name_of(name) for name in replaces)
        return (f"{claim} (instead of: {gone})" if gone else claim) if answer.get("created") else ""

    def write_change(self, item: Mapping[str, Any], words: str, whose: str) -> str:
        target = self.place(item.get("about"), *TABLE.values())
        value, name = tidy(item.get("value")), one_line(item.get("field"))
        if name in LINKS:      # one more link, said by both sides
            there = sorted(linked(self.tables[self.table_of(target)][target], name))
            value = ";".join(dict.fromkeys([*there, *self.places(item.get("value"), LINKS[name])]))
            if not value:
                return ""
        answer = self.carry_out({"kind": {"intents": "intent_edit", "problems": "problem_edit", "ideals": "ideal_edit", "solutions": "spec_edit", "implementations": "implementation_edit"}[self.table_of(target)],
                                 "target": target, "field": name, "value": value}, words)
        return f"Changed: {value}" if answer.get("before") != value and name not in LINKS else ""

    def write_retire(self, item: Mapping[str, Any], words: str, whose: str) -> str:
        """What no longer holds. A milestone that is dropped is named by its sentence, and why it was dropped is kept as what is known, so that nobody plans it again."""
        if one_line(item.get("milestone")):
            target, sentence = self.place(item.get("about"), "solutions"), one_line(item["milestone"])
            self.carry_out({"kind": "milestone_add", "target": target, "key": sentence, "fields": {"dropped": self.today}}, words)
            return self.write_knowledge({"about": target, "claim": item.get("why") or f"No longer planned: {sentence}", "kind": "assumption"}, words, whose) or f"No longer planned: {sentence}"
        target = self.place(item.get("about"), "knowledge", *TABLE.values())
        name = self.name_of(target)
        self.carry_out({"kind": "record_retire", "target": target, "why": tidy(item.get("why")) or words}, words)
        return f"No longer holds: {name}"

    def table_of(self, ident: str) -> str:
        return next(table for table, rows in self.tables.items() if ident in rows)

    def name_of(self, ident: str) -> str:
        row = self.tables[self.table_of(ident)][ident]
        return one_line(row.get("name") or row.get("claim") or row.get("description")) or ident


@implementation("specify-what-work-settles", "one_reading_then_the_writer")
class OneReadingThenTheWriter:
    """One call to a small model reads what was said and done beside what is specified, and tells whether anything should hold beyond this request; when something should, a middle model reads the
    same and writes it, each thing with the words it rests on. Code checks those words and places and writes through ``apply-changes-to-esoi-specifications``; what was refused is given back once with why. Before the work no model is called: the specifications that bear on the request
    are found by ESOI's own search."""
    REQUIRES = ()     # the seat it is handed

    def __init__(self, plumbing: Lazy[ModelPlumbing] = None, ask: Optional[Callable[[str, str], str]] = None):
        self.plumbing, self.given = plumbing, ask

    def fitting(self, reply: str, kept: Sequence[str]) -> str:
        """The reply without the sentences that deny what is told right below it: it was written before anyone knew what would be kept. A sentence goes only when the reading names it and the kept
        line it denies, and the reply stays as it is where nothing would be left."""
        parts = SENTENCE.split(reply)      # the sentences, and between them what separates them
        sentences = [n for n in range(0, len(parts), 2) if plain(parts[n])]
        found = parse_json(self.ask(brief_text("reply_beside_kept", {"text": "\n".join(f"{number}. {one_line(parts[n])}" for number, n in enumerate(sentences, 1)),
                                                                     "lines": "\n".join(f"{number}. {line}" for number, line in enumerate(kept, 1))}), WRITING_TIER))

        def named(one: Mapping[str, Any], name: str, count: int) -> int:
            number = one_line(one.get(name))
            return int(number) if number.isdigit() and 0 < int(number) <= count else 0
        denied = {sentences[named(one, "sentence", len(sentences)) - 1] for one in found.get("denied") or () if named(one, "sentence", len(sentences)) and named(one, "line", len(kept))}
        fitted = "".join("" if n in denied or n - 1 in denied and n % 2 and "\n" not in part else part for n, part in enumerate(parts))
        return re.sub(r"[ \t]+$", "", re.sub(r"\n{3,}", "\n\n", fitted), flags=re.M).strip() if denied and fitted.strip() else reply

    def ask(self, prompt: str, tier: str = TIER) -> str:
        return self.given(prompt, tier) if self.given is not None else self.plumbing.ask(prompt, tier)

    def bearing(self, source: Any, request: str) -> str:
        found = view_of(source.read(""), request)
        return brief_text("specified_already", {"specified": found}) if found else ""

    def written_well(self, prompt: str, first: Mapping[str, Any]) -> Mapping[str, Any]:
        """The same reading by the model that writes, which may also find that nothing is to be kept; the first one's where it gives none."""
        try:
            return parse_json(self.ask(prompt, WRITING_TIER))
        except Exception:      # noqa: BLE001  a looser text is better than none
            log.warning("what was settled could not be read by the model that writes it", exc_info=True)
            return first

    def settle(self, source: Any, said: Mapping[str, Any]) -> Mapping[str, Sequence[str]]:
        if not one_line(said.get("words")):
            return {"kept": [], "refused": []}
        today = str(said.get("today") or "") or datetime.date.today().isoformat()
        writer = RecordFieldEdit(source=source)
        subject = str(said.get("subject") or "")
        place = source.about() if hasattr(source, "about") else ""
        writing = Writing(writer, subject, said, today[:10], writer.read(subject), place)
        refused: List[str] = []
        for reading in range(READINGS):
            prompt = brief_text("what_work_settles", {"specified": view_of(writing.tables, str(said["words"])) or "Nothing yet, not even an intent.", "today": today, "happened": happened(said, place),
                                                      **({"refused": "\n".join(f"- {line}" for line in refused)} if refused else {})}, options=("again",) if refused else ())
            try:
                answer = parse_json(self.ask(prompt, WRITING_TIER if reading else TIER))
                if not reading and writing.settles(answer):
                    if callable(said.get("noticed")):      # whoever waits for the lines knows by now that there is something to wait for
                        said["noticed"]()
                    answer = self.written_well(prompt, answer)
            except Exception:      # noqa: BLE001  what an earlier reading wrote is there, and is told
                if not reading:
                    raise
                log.warning("what was refused or unfinished could not be read again", exc_info=True)
                break
            writing.plan = writing.plan or answer.get("plan") is True
            if not writing.settles(answer):
                break
            items = [item for item in answer["keep"] if isinstance(item, Mapping)]
            if callable(said.get("dropped")) and said["dropped"]():
                break
            writing.refused = []
            for item in sorted(items, key=lambda item: FIRST.index(item["type"]) if item.get("type") in FIRST else len(FIRST)):
                writing.write(item)
            refused = writing.refused + writing.unfinished()
            if not refused:
                break
        return {"kept": writing.kept, "refused": refused}


def told(kind: str, fields: Mapping[str, str]) -> str:
    """One new specification as the person reads it: what it says, after what it is to them."""
    text = fields.get(SAYS[kind]) or fields["name"]
    return f"{TOLD[kind]}: {fields['name'] + ': ' if kind == 'alternative' else ''}{text}"


def own_turns(said: Mapping[str, Any]) -> List[str]:
    """Everything the person said themselves, one text for each time they spoke."""
    person = said.get("person")
    now = [] if said.get("by") == "ai" else [str(said.get("words") or "")]      # a task an AI wrote is nobody's word
    earlier = [str(turn.get("text") or "") for turn in said.get("conversation") or () if turn.get("by") not in ("assistant", "ai") and (not person or turn.get("by") in (person, "person", "user"))]
    return [*earlier, *now]


def stands_in(words: str, text: str) -> bool:
    """Whether the words stand in the text one after the other, whole, and are enough of it to say something."""
    quote, there = plain(words), plain(text)
    return bool(quote) and f" {quote} " in f" {there} " and (size_of(quote.split()) >= ENOUGH or quote == there or quote in map(plain, re.split(r"[.!?;:\n。！？；：]", text)))


def happened(said: Mapping[str, Any], place: str = "") -> str:
    """What was said and done, for the reading: the newest of the conversation, the request and the report."""
    before = "\n".join(f"{turn.get('by') or 'unknown'}: {turn.get('text') or ''}" for turn in said.get("conversation") or ())
    parts = [("WHERE THE WORK IS DONE", place), ("SAID BEFORE", before[-CONVERSATION:]), ("THE TASK, WRITTEN BY AN AI: NOTHING IN IT WAS SETTLED BY A PERSON" if said.get("by") == "ai" else "THE PERSON'S WORDS NOW", str(said["words"])), ("THE REPORT OF THE WORK DONE FOR THEM", str(said.get("report") or "")[:REPORT])]
    return "\n\n".join(f"{title}\n{text}" for title, text in parts if text.strip())


def plain(text: str) -> str:
    """The words alone, in lower case, so that a comma or a curly quote does not make them different ones."""
    return " ".join(words_in(text))


def tidy(value: Any) -> str:
    return EM_DASH.sub(", ", one_line("; ".join(map(str, value)) if isinstance(value, (list, tuple)) else value))


def label(item: Mapping[str, Any]) -> str:
    return one_line(item.get("name") or item.get("claim") or item.get("sentence") or item.get("about"))[:80]

