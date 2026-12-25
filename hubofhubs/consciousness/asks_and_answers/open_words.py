"""Open words read for the first time: two small questions to the caller's model (copy out what is there; give each thing to do its form) and code that does the rest.

The model copies and drafts. Code checks each quotation, decides stated or worked out from whether the answer is in their words, reads how sure they are from their own markers, and builds the
answers ``esoi answer`` takes. A thing they did not say is left open for ESOI to ask when it matters, but for what a new intent needs: its name and vision."""
import json
import re
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Mapping, Sequence, Tuple

from hubofhubs.consciousness.asks_and_answers import quoting
from hubofhubs.consciousness.asks_and_answers.quoting import capital, quoted, words_of

#: What the model may answer for how sure they are, as levels of ESOI's scale; used only where their words hold no marker.
KINDS = {"decided": "Decided", "would like to": "Leaning", "might": "Guessing", "one of several": "Between a few", "no idea": "Open"}

FIND = """Somebody (one person or a group) says something. Copy out of their words what is there. Every text is copied exactly, letter for letter, with its spelling mistakes, in its own language. Never reword, correct, translate or add. Leave a list empty when they did not say such a thing. A question they ask is none of these.

Every part of what they say that tells what they want, have trouble with or would do goes into one of these.
- "problems": words for what gets in the way now.
- "wishes": words for the goal or result they are after ("I want to save for a holiday", "I want to feel calm"), with no time or way of doing it.
- "signs": words for how they would know that it is going well.
- "actions": one for each different thing they would do, also when it is only an idea, and also when a list or a story holds it in passing. A time or amount they want to keep to is one too ("I'd love to be home by 6"), and so is something to do less or more of. When they correct themselves, only what holds at the end. What they say they don't know is no action.
    "action": only the words for what is done, with its time and amount, without the words before it such as "I want to" or "maybe I could".
    "sure": how sure they are of it: "decided", "would like to", "might", "one of several", "no idea", or "" when their words don't show it.
    "sure_words": the words that show how sure, or "".
    "options": when they have not decided between several ways, each of them, copied.
    "by": the words naming somebody else who does it, or "".
    "by_ai": true when what "by" names is an AI or a program, else false.
    "reason": the words that say why they chose this, or this time or way, such as what follows "because". "" when they give no reason: never make one up.
- "conflicting": two things they say that cannot both hold, where they do not say which holds.

Reply with one JSON object only: {"problems": [], "wishes": [], "signs": [], "actions": [{"action": "", "sure": "", "sure_words": "", "options": [], "by": "", "by_ai": false, "reason": ""}], "conflicting": [{"first": "", "second": ""}]}

WHAT THEY SAY:
"%s\""""

FORM = """Somebody said the words below. The things they would do are numbered. Write in the language of their words, and keep how they speak of themselves ("we" stays "we"). Say nothing they did not say, but for the short texts asked here.

- "name": two to five words for what they want.
- "vision": one sentence of what it is all for, as something already true.
- "lines": for each number, how it is used again:
    "use": the key of a solution listed below that does the same job, else "".
    "name": when "use" is "", a name for this kind of thing that others could use too, without the times, amounts, places or names of this case.
    "purpose": one sentence of what that kind of thing is for.
    "values": each time, amount or place in the line that somebody else would choose differently: {"name": "a_short_key", "question": "asked to the person, ending in a question mark", "value": "copied from the line"}. With "use", the name is one of its parameters.

Reply with one JSON object only: {"name": "", "vision": "", "lines": [{"n": 1, "use": "", "name": "", "purpose": "", "values": [{"name": "", "question": "", "value": ""}]}]}
"""


@dataclass(frozen=True)
class Action:
    """One thing they would do, as their words hold it."""
    line: str
    origin: str
    words: str
    certainty: str = ""
    certainty_words: str = ""
    by: str = ""
    reason: str = ""      # why this answer and no other, in their words: ESOI's answer_reason
    sides: Tuple[str, ...] = ()      # the two sayings this line is between, when they cannot both hold
    by_ai: bool = False      # whether who they named is an AI or a program


@dataclass(frozen=True)
class Found:
    """What their words hold, each quotation checked."""
    problems: Tuple[str, ...] = ()
    wishes: Tuple[str, ...] = ()
    signs: Tuple[str, ...] = ()
    actions: Tuple[Action, ...] = ()
    dropped: Tuple[str, ...] = ()

    @property
    def empty(self) -> bool:
        """Whether they said nothing to write down."""
        return not (self.problems or self.wishes or self.signs or self.actions)


class Unusable(ValueError):
    """The model's reply cannot be used; the text says why, for it to do better."""


def json_object(reply: Any) -> Dict[str, Any]:
    """The one JSON object of a reply."""
    text = str(reply or "")
    start, end = text.find("{"), text.rfind("}")
    try:
        found = json.loads(text[start:end + 1]) if 0 <= start < end else None
    except ValueError:
        found = None
    if not isinstance(found, dict):
        raise Unusable("the reply was not one JSON object")
    return found


def asked(ask: Callable[[str], str], prompt: str, has: str, problem: str = "") -> Dict[str, Any]:
    """The model's object, which holds a list under ``has``; ``problem`` says what was wrong with its last one."""
    try:
        found = json_object(ask(prompt + (f"\n\nYour last reply could not be used: {problem}. Give the whole object again." if problem else "")))
    except Unusable:
        raise
    except Exception as error:  # noqa: BLE001 -- a model call that fails is a reply that cannot be used
        raise Unusable(f"no reply ({type(error).__name__})") from error
    if not isinstance(found.get(has), list):
        raise Unusable(f"\"{has}\" has to be a list")
    return found


def texts(value: Any) -> List[str]:
    """The texts of a list the model gave."""
    return [v.strip() for v in value if isinstance(v, str) and v.strip()] if isinstance(value, list) else []


def theirs(value: Any, words: str) -> Tuple[Tuple[str, ...], Tuple[str, ...]]:
    """``(kept, dropped)`` of quotations: kept when they stand in their words and not only in a question; one inside another is kept once."""
    kept: List[str] = []
    dropped: List[str] = []
    for text in texts(value):
        if not quoted(text, [words]):
            dropped.append(text)
        elif not quoting.only_asked(text, words) and not any(words_of(text) in words_of(k) for k in kept):
            kept = [*(k for k in kept if words_of(k) not in words_of(text)), text]
    return tuple(kept), tuple(dropped)


def sureness_of(item: Mapping[str, Any], quote: str, words: str, options: int, others: Sequence[str] = ()) -> Tuple[str, str]:
    """``(level, the words that show it)``: from a marker of their sentence, else from the model where it quotes words of that sentence."""
    sentence = quoting.spoken_about(quote, words, others)
    shown = str(item.get("sure_words") or "").strip()
    shown = shown if quoted(shown, [sentence]) else ""
    if options > 1:
        return "Between a few", shown or quoting.marked_sureness(sentence)[1]
    level, marker = quoting.marked_sureness(sentence)
    if level:
        return level, marker
    level = KINDS.get(str(item.get("sure") or "").strip().lower(), "")
    return ("Guessing" if level == "Between a few" else level, shown) if level and shown else ("", "")


def actions_of(item: Mapping[str, Any], words: str, others: Sequence[str] = ()) -> List[Action]:
    """The things to do that one entry holds, each stated when its words are theirs: several ways they have not decided between are several things, each an option of its own."""
    line = str(item.get("action") or "").strip()
    options = [o for o in texts(item.get("options")) if quoted(o, [words])]
    quote = line if quoted(line, [words]) else ""
    held = quoting.sentence_of(quote or (options[0] if options else line), words)
    reason = quoting.reason_given(str(item.get("reason") or ""), line, words)
    line = quoting.without_reason(line, reason)
    stated = quoting.in_their_words(line, words)
    level, shown = sureness_of(item, quote or held, words, len(options), others)
    missing = [o for o in options if words_of(o) not in words_of(line)]
    lines = [line]
    if len(options) > 1:      # the line is one of them, so each of them is a line; a line that names what they are ways of stands before each
        lines = options if any(overlap(line, o) for o in options) else [f"{line}: {o}" for o in options]
    elif missing:
        lines = [f"{line}: {missing[0]}"]
    by = str(item.get("by") or "").strip()
    by = by if quoted(by, [words]) and words_of(by) not in ("i", "me", "we", "us", "yo", "nosotros") else ""
    return [Action(capital(each), "stated" if stated else "implied", quote or (held if quoted(held, [words]) else words), level if stated else "", shown if stated else "", by, reason,
                   by_ai=item.get("by_ai") is True) for each in lines]


def conflicts(value: Any, words: str) -> Tuple[Tuple[str, str], ...]:
    """The pairs of their sayings that cannot both hold, without those they corrected themselves."""
    pairs = [(str(p.get("first") or "").strip(), str(p.get("second") or "").strip()) for p in value if isinstance(p, Mapping)] if isinstance(value, list) else []
    return tuple((a, b) for a, b in pairs if quoted(a, [words]) and quoted(b, [words]) and words_of(a) not in words_of(b) and words_of(b) not in words_of(a)
                 and not quoting.corrected_between(a, b, words))


def either(pair: Tuple[str, str]) -> Action:
    """Two sayings that cannot both hold, as one line between them."""
    first, second = pair
    return Action(f"{capital(first)}, or {second.strip(' .')}", "stated", f"{first} ... {second}", "Between a few", second, sides=pair)


def overlap(one: str, other: str) -> bool:
    """Whether two texts say the same stretch of words."""
    a, b = words_of(one), words_of(other)
    return bool(a and b) and (a in b or b in a)


def found_in(reply: Mapping[str, Any], words: str) -> Found:
    """What the first reply holds, checked against their words."""
    problems, lost = theirs(reply.get("problems"), words)
    wishes, lost_wishes = theirs(reply.get("wishes"), words)
    signs, lost_signs = theirs(reply.get("signs"), words)
    pairs = conflicts(reply.get("conflicting"), words)
    given = [a for a in reply.get("actions") or [] if isinstance(a, Mapping) and str(a.get("action") or "").strip()]
    actions: List[Action] = []
    named = [str(a["action"]).strip() for a in given]
    for action in (one for a in given for one in actions_of(a, words, [o for o in named if not overlap(o, str(a["action"]))])):
        if not (quoting.only_asked(action.words, words) or any(overlap(action.line, side) for pair in pairs for side in pair) or any(overlap(action.line, a.line) for a in actions)):
            actions.append(action)
    actions = [a for a in actions if a.certainty != "Open"] + [either(p) for p in pairs]
    taken = [*(a.line for a in actions), *signs]
    why = [a.reason for a in actions if a.reason]
    problems = tuple(p for p in problems if not any(overlap(p, r) for r in why))      # why they chose something is its reason and nothing else
    wishes = tuple(w for w in wishes if not any(overlap(w, r) for r in why))
    return Found(tuple(p for p in problems if not any(overlap(p, a.line) for a in actions)), tuple(w for w in wishes if not any(overlap(w, t) for t in taken)), signs, tuple(actions),
                 (*lost, *lost_wishes, *lost_signs))


def form_prompt(found: Found, words: str, solutions: Mapping[str, Any]) -> str:
    """The second question: names, and the form of each line."""
    lines = "\n".join(f"{n}. {a.line}" for n, a in enumerate(found.actions, 1)) or "none"
    here = f"SOLUTIONS THAT ARE HERE ALREADY:\n{json.dumps(solutions, ensure_ascii=False)}\n\n" if solutions else ""
    return f"{FORM}\n{here}THE NUMBERED THINGS THEY WOULD DO:\n{lines}\n\nTHEIR WORDS:\n\"{words}\""


def drafted(text: Any, words: str, fallback: str = "") -> str:
    """A text the model wrote, unless it speaks as one person for a group."""
    text = capital(str(text or ""))
    return fallback if not text or quoting.for_a_group(words) and quoting.speaks_as_one(text) else text


def answer(about: str, text: str, origin: str, words: str = "", **more: Any) -> Dict[str, Any]:
    """One answer as ``esoi answer`` takes it, its empty parts left out."""
    given = {"about": about, "answer": text, "origin": origin, "words": words if origin != "suggested" else "", **more}
    return {k: v for k, v in given.items() if v not in ("", None, [], {})}


def undecided(text: str, found: Found, fallback: str) -> str:
    """A drafted text, unless it takes one side of two sayings that cannot both hold."""
    said = set(words_of(text).split())
    for action in (a for a in found.actions if a.sides):
        first, second = (set(words_of(s).split()) for s in action.sides)
        if bool(said & (first - second)) != bool(said & (second - first)) and any(w.isdigit() for w in said & (first ^ second)):
            return fallback
    return text


def intent_answers(found: Found, form: Mapping[str, Any], words: str, wanted: Sequence[str]) -> List[Dict[str, Any]]:
    """The name and the vision, where they are open: the vision is their wish where they said one."""
    quote = next(iter((*found.wishes, *(a.words for a in found.actions), *found.problems, *found.signs)), words)
    name = undecided(drafted(form.get("name"), words, capital(" ".join(quote.split()[:6]))), found, capital(" ".join(quote.split()[:6])))
    wish = found.wishes[0] if found.wishes else ""
    vision = capital(wish) if wish else undecided(drafted(form.get("vision"), words, capital(quote)), found, next((a.line for a in found.actions if a.sides), capital(quote)))
    out = [answer("intent", name, "implied", quote, field="name") if "name" in wanted else {},
           answer("intent", vision, "stated" if wish else "implied", wish or quote, field="vision_statement") if "vision_statement" in wanted else {}]
    return [a for a in out if a]


def values_of(line: Mapping[str, Any], action: Action) -> List[Dict[str, str]]:
    """The values of a form that stand in the line."""
    given = line.get("values") if isinstance(line.get("values"), list) else []
    return [{"name": words_of(v.get("name")).replace(" ", "_"), "question": str(v.get("question") or "").strip(), "value": str(v.get("value")).strip()} for v in given
            if isinstance(v, Mapping) and words_of(v.get("name")) and words_of(v.get("value")) and words_of(v.get("value")) in words_of(action.line)
            and not set(words_of(v["value"]).split()) <= set(words_of(v["name"]).split())]      # a value that only names its parameter is no choice


def unvalued(text: str, values: Sequence[Mapping[str, str]], fallback: str) -> str:
    """A name or purpose without this use's values."""
    low = words_of(text)
    return fallback if not low or any(words_of(v["value"]) in low for v in values if len(v["value"]) > 2 or v["value"].isdigit()) else capital(text)


def line_answer(action: Action, form: Mapping[str, Any], solutions: Mapping[str, Any], found: Found) -> Dict[str, Any]:
    """One line of what to do, with the solution it uses or a new one, and its values."""
    values = values_of(form, action)
    use = str(form.get("use") or "")
    takes = (solutions.get(use) or {}).get("parameters")
    if use in solutions:
        values = [v for v in values if not isinstance(takes, Mapping) or v["name"] in takes]
        which: Dict[str, Any] = {"solution": use}
    else:
        bare = action.line
        for v in sorted(values, key=lambda v: -len(v["value"])):
            bare = re.sub(re.escape(v["value"]), "the one chosen", bare, flags=re.I)
        name = unvalued(str(form.get("name") or ""), values, bare)
        which = {"new": {"name": name, "purpose": unvalued(str(form.get("purpose") or ""), values, name), "application_question": "How will you do it?",
                         "parameters": [f"{v['name']} ({v['question'] or v['name'].replace('_', ' ') + '?'})" for v in values]}}
    return answer("solution", action.line, action.origin, action.words, certainty=action.certainty, certainty_words=action.certainty_words, answer_reason=action.reason,
                  values={v["name"]: {"answer": v["value"], "origin": "stated", "words": v["value"]} for v in values},
                  operator={"answer": f"{action.by} ({'ai' if action.by_ai else 'human'})", "origin": "stated", "words": action.by} if action.by else None,
                  problems=list(found.problems[:1]) and [capital(found.problems[0])], ideals=list(found.signs[:1]) and [capital(found.signs[0])], **which)


def answers_of(found: Found, form: Mapping[str, Any], words: str, wanted: Sequence[str], solutions: Mapping[str, Any]) -> List[Dict[str, Any]]:
    """Every answer of an open saying, in the order it is written."""
    forms = {f.get("n"): f for f in form.get("lines") or [] if isinstance(f, Mapping)}
    out = intent_answers(found, form, words, wanted)
    out += [answer("problem", capital(p), "stated", p) for p in found.problems]
    out += [answer("ideal", capital(s), "stated", s) for s in (*found.signs, *found.wishes[1:])]      # the first wish is the vision
    lines = [line_answer(a, forms.get(n) or {}, solutions, found) for n, a in enumerate(found.actions, 1)]
    return out + one_name_one_solution(lines)


def one_name_one_solution(lines: Sequence[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Lines with a new solution of the same name write it once."""
    from esoi.structure.intent_registry.tables import id_of
    written: Dict[str, str] = {}
    out = []
    for line in lines:
        name = words_of((line.get("new") or {}).get("name"))
        if name in written:
            line = {**{k: v for k, v in line.items() if k != "new"}, "solution": written[name]}
        elif name:
            written[name] = id_of(str(line["new"]["name"]), 8)
        out.append(line)
    return out

