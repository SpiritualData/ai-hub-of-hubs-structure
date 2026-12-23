"""Drafting every input of one application of a solution, beside ``elicit``: what a model states of each input, what words the person already gave elsewhere say, and how the values found
are put together into one value and its alternatives. A consumer reads its own data, keeps the outputs and saves the answers; the rules are here, so every consumer drafts alike.

Who answers an input is not decided here (Choose who answers a pending input does that), and no value is invented: an amount, a sign-in or a verdict is filled only when the person
stated it. Standard library only: no ESOI file, no model of its own; the model call is the ``ask`` the caller hands in (a prompt in, text out)."""
import json
import re
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Mapping, Sequence

#: What only a person holds, and what no person has to hold.
INPUT_KINDS = ("money", "credential", "verdict", "reflection", "policy", "choice", "approval", "fact", "setting")
ONLY_STATED_KINDS = ("money", "credential", "verdict")      # filled only when the person states it: never inferred, and no option made up
MAX_OPTIONS = 4
LABEL_CHARS = 80
ATTEMPTS = 2      # a failed or partial reply is asked for once more, only for the inputs it left out
#: The order in which found values win: the person's own, what the application already holds, the answer, an earlier use, what is known, the solution's default, the model's suggestion.
PRECEDENCE = ("person", "stored", "answer", "earlier", "known", "default", "suggestion")
FENCE = re.compile(r"^```(?:json)?\s*|\s*```$")

FACTS_PROMPT = """A person is applying a solution to their work. For each listed input, state what is known of it. You do NOT decide who answers: a rule does that from what you state.

For every listed input return:
- "kind": one of "money" (an amount or budget), "credential" (a sign-in, key or access only the person holds), "verdict" (a judgment or rating only the person can give), "reflection" (what only the person knows or feels, in their own words), "policy" (a lasting preference about how things should be done), "choice" (a pick among a few alternatives), "approval" (a yes to a change), "fact" (a plain fact), "setting" (a technical or default value nobody should have to think about).
- "derivable": true when you can read the answer from the words about the work, the person's preferences or the solution itself.
- "reversible": true when the person can undo or change it later at no cost. "free": true when it costs no money. "internal": true when it touches nothing the person owns or others see.
- "options": at most 4 alternatives, best first, when the input has real alternatives; an empty list otherwise. Each is {"id": "short_id", "label": "plain words for a button", "value": "what the field holds when it is chosen, empty when it is the label", "why": "one short sentence"}. For "application_answer" the alternatives are other draft answers in the person's own first-person words, at most 3.
- "list": when the input is a choice among things the person has, the name of the list under WHAT THE PERSON HAS that applies; each option is then {"id": "<the id on that list>", "why": "..."} in the order you suggest. Otherwise "".
- "pick": "one", "several" or "order" when the value is chosen from the options or put in order; "none" when they are only suggestions.
- "default_option_id": the option you would pick, or "".
- "suggested_value": your default answer in the person's own first-person words when the words about the work or the solution allow one, otherwise "". Invent no facts about the person.
- "why": one short plain sentence a person can read about why you chose that default, or "".
- "contradicts": when the suggested value goes against the solution's own words, one short sentence to the person naming the words it goes against, in their language; otherwise "".

Return ONLY a valid JSON object (no markdown fences, no prose): {"inputs": [{"name": "<the input name exactly as given>", "kind": "...", "derivable": false, "reversible": true, "free": true, "internal": true, "options": [], "list": "", "pick": "none", "default_option_id": "", "suggested_value": "", "why": "", "contradicts": ""}]}
Rules:
- One row per listed input, in the order given. Never invent an input.
- A suggested value and every option keep to the solution's own words (its name, purpose, application question and the input's description): how often, when, how long, how much and with whom as it says them. A weekly thing is never drafted as daily. Only words the person themselves gave may depart from it, and then "contradicts" says so.
- Where the words and the records give two values for one thing, the newer dated one holds. Say a value is in the person's request only when their request says it; otherwise name the record it comes from. Records shown as a selection never show what is newest, latest, first or only: state the value with its date and claim no more.
- Money, credentials and a person's own verdicts or reflections are never "derivable" from other words. Give no options and no suggested value for money, a credential or a verdict."""

KNOWN_PROMPT = """A person is applying a solution. Below are numbered blocks of words they already gave elsewhere. Find which of the listed values those words give.

Return ONLY a valid JSON object: {"values": [{"name": "<a name exactly as listed>", "value": "<the value, short, in their terms>", "block": "<the id of the one block it comes from>", "stated": true when the block says it outright and false when you inferred it}]}
Rules:
- Only values a block holds. An empty list is a good answer. Invent nothing."""


def reply_of(text: Any) -> Dict[str, Any]:
    try:
        parsed = json.loads(FENCE.sub("", str(text or "").strip()))
    except ValueError:
        return {}
    return parsed if isinstance(parsed, dict) else {}


def facts_prompt(solution: Mapping[str, Any], words: str, preferences: str, inputs: Sequence[Mapping[str, Any]], lists: Mapping[str, Sequence[Mapping[str, str]]], rules: str = "") -> str:
    listed = "\n".join(f"- {i['name']}: {i.get('what') or '(no description)'}" for i in inputs)
    held = "\n".join(f"{name}:\n" + "\n".join(f"  {row['id']}: {row['label']}" for row in rows) for name, rows in (lists or {}).items() if rows)
    return (f"{FACTS_PROMPT}\n{rules}\n\nSOLUTION: {solution.get('name', '')}. Purpose: {solution.get('purpose', '')}. Application question: {solution.get('application_question') or '(none)'}\n\n"
            f"THE PERSON'S WORDS ABOUT THEIR WORK:\n{words.strip() or '(none yet)'}\n\nPREFERENCES:\n{preferences.strip() or '(none stated)'}\n\n"
            f"WHAT THE PERSON HAS:\n{held or '(no lists)'}\n\nOPEN INPUTS\n{listed}\n")


def input_facts(solution: Mapping[str, Any], words: str, preferences: str, inputs: Sequence[Mapping[str, Any]], lists: Mapping[str, Sequence[Mapping[str, str]]],
                ask: Callable[[str], str], into: Dict[str, Any], rules: str = "") -> Dict[str, Any]:
    """What the model states of each input, by name, filled into ``into``. It never reads the person's answer. Raises when an input is still missing after a second try, so a
    partial reply is not kept as the whole one; what did come is in ``into``."""
    given = {i["name"] for i in inputs}
    failure = ""
    for _ in range(ATTEMPTS):
        left = [i for i in inputs if i["name"] not in into]
        try:
            raw = reply_of(ask(facts_prompt(solution, words, preferences, left, lists, rules)))
        except Exception as error:      # noqa: BLE001  the inputs it leaves are unsettled, never guessed
            failure = f"{type(error).__name__}: {error}"
            continue
        into.update({row["name"]: row for row in raw.get("inputs") or [] if isinstance(row, dict) and row.get("name") in given})
        if len(into) == len(given):
            return into
    raise ValueError(f"no facts for {', '.join(sorted(given - set(into)))} {failure}".strip())


def known_values(inputs: Sequence[Mapping[str, Any]], blocks: Sequence[Mapping[str, str]], ask: Callable[[str], str], rules: str = "") -> Dict[str, Dict[str, Any]]:
    """One reading of every block for every input: ``{name: {value, block, stated}}``. A block id or a name that was not given is dropped. Raises when the reply is unreadable."""
    wanted = "\n".join(f"- {i['name']}: {i.get('what') or '(no description)'}" for i in inputs)
    given = "\n".join(f"[{b['id']}] {b['label']}: {b['text']}" for b in blocks)
    raw = reply_of(ask(f"{KNOWN_PROMPT}\n{rules}\n\nVALUES TO FIND\n{wanted}\n\nKNOWN BLOCKS\n{given}\n"))
    if "values" not in raw:
        raise ValueError("the reply could not be read")
    names, ids = {i["name"] for i in inputs}, {b["id"] for b in blocks}
    out: Dict[str, Dict[str, Any]] = {}
    for row in raw.get("values") or []:
        if isinstance(row, dict) and row.get("name") in names and row.get("block") in ids and str(row.get("value") or "").strip():
            out.setdefault(row["name"], {"value": str(row["value"]).strip(), "block": row["block"], "stated": row.get("stated") is True})
    return out


@dataclass
class Candidate:
    """One value found for an input, with where it came from. ``stated``: the person said it."""
    value: str
    source: str = ""
    label: str = ""
    stated: bool = False
    rests_on: str = ""


def same_words(one: str, other: str) -> bool:
    return " ".join(one.split()).casefold() == " ".join(other.split()).casefold()


def options_from(fact: Mapping[str, Any], unused: Sequence[Candidate], value: str, lists: Mapping[str, Sequence[Mapping[str, str]]], suggested_label: str = ""):
    """``(options, pick, default option id)``: the values found and not used, then the model's alternatives, or the listed things the model put in order (a row may carry ``opens``,
    which is then its id). Repeats and ids not on the list are left out."""
    pick = fact.get("pick") if fact.get("pick") in ("one", "several", "order") else "none"
    stated = [o for o in fact.get("options") or [] if isinstance(o, dict)]
    chosen = str(fact.get("default_option_id") or "")
    listed = (lists or {}).get(str(fact.get("list") or ""))
    out: List[Dict[str, str]] = []
    if listed:
        held = {row["id"]: row for row in listed}
        for option in stated:
            row = held.get(str(option.get("id") or ""))
            key = (row or {}).get("opens") or (row or {}).get("id")
            if row and not any(o["id"] == key for o in out):
                out.append({"id": key, "label": row["label"][:LABEL_CHARS], "value": row["label"], "why": str(option.get("why") or ""), "opens": row.get("opens", "")})
        default = (held.get(chosen) or {}).get("opens") or chosen
        return out, pick if pick != "none" else "one", default if any(o["id"] == default for o in out) else ""
    words = [value] if value else []
    for n, found in enumerate(unused):
        if found.value and not any(same_words(found.value, w) for w in words):
            words.append(found.value)
            out.append({"id": f"found_{n}", "label": found.value[:LABEL_CHARS], "value": found.value, "source": found.source, "source_label": found.label})
    for option in stated:
        label, full, key = str(option.get("label") or "").strip(), str(option.get("value") or "").strip(), str(option.get("id") or "").strip()[:40]
        said = full or label
        if said and key and not any(same_words(said, w) or same_words(label, w) for w in words):
            words.append(said)
            out.append({"id": key, "label": (label or said)[:LABEL_CHARS], "value": full, "why": str(option.get("why") or ""), "source": "ai", "source_label": suggested_label})
    out = out[:MAX_OPTIONS]
    return out, pick, chosen if any(o["id"] == chosen for o in out) else ""


def join_values(found: Mapping[str, Candidate], fact: Mapping[str, Any], lists: Mapping[str, Sequence[Mapping[str, str]]], suggested_label: str = "") -> Dict[str, Any]:
    """One input's value from the values found, keyed by ``PRECEDENCE``, with the rest as options: ``{kind, value, source, label, rests_on, options, pick, default_option_id}``."""
    kind = str(fact.get("kind") or "").strip().lower()
    kind = kind if kind in INPUT_KINDS else ""
    candidates = [found[key] for key in PRECEDENCE if key in found and str(found[key].value or "").strip()]
    if kind in ONLY_STATED_KINDS:
        candidates = [c for c in candidates if c.stated]
    first = candidates[0] if candidates else Candidate("")
    out: Dict[str, Any] = {"kind": kind, "value": first.value, "source": first.source, "label": first.label, "rests_on": [first.rests_on] if first.rests_on else [],
                           "options": [], "pick": "none", "default_option_id": ""}
    if kind not in ONLY_STATED_KINDS:
        options, pick, default = options_from(fact, candidates[1:], first.value, lists, suggested_label)
        if len(options) >= (1 if first.value or (lists or {}).get(str(fact.get("list") or "")) else 2):
            out.update({"options": options, "pick": pick, "default_option_id": default})
    if out["value"] and str(fact.get("contradicts") or "").strip():
        out["contradicts"] = str(fact["contradicts"]).strip()
    return out
