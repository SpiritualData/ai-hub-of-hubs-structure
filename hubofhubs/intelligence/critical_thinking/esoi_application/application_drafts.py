"""Drafting every input of one application of a solution, beside ``elicit``: what a model states of each input, what words the person already gave elsewhere say, and how the values found
are put together into one value and its alternatives. A consumer reads its own data, keeps the outputs and saves the answers; the rules are here, so every consumer drafts alike.

Who answers an input is not decided here (Choose who answers a pending input does that), and no value is invented: an amount, a sign-in or a verdict is filled only when the person
stated it. Standard library only: no ESOI file, no model of its own; the model call is the ``ask`` the caller hands in (a prompt in, text out)."""
import json
import re
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Mapping, Sequence

from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

#: What only a person holds, and what no person has to hold.
INPUT_KINDS = ("money", "credential", "verdict", "reflection", "policy", "choice", "approval", "fact", "setting")
ONLY_STATED_KINDS = ("money", "credential", "verdict")      # filled only when the person states it: never inferred, and no option made up
MAX_OPTIONS = 4
LABEL_CHARS = 80
ATTEMPTS = 2      # a failed or partial reply is asked for once more, only for the inputs it left out
#: The order in which found values win: the person's own, what the application already holds, the answer, an earlier use, what is known, the solution's default, the model's suggestion.
PRECEDENCE = ("person", "stored", "answer", "earlier", "known", "default", "suggestion")
FENCE = re.compile(r"^```(?:json)?\s*|\s*```$")


def reply_of(text: Any) -> Dict[str, Any]:
    try:
        parsed = json.loads(FENCE.sub("", str(text or "").strip()))
    except ValueError:
        return {}
    return parsed if isinstance(parsed, dict) else {}


def facts_prompt(solution: Mapping[str, Any], words: str, preferences: str, inputs: Sequence[Mapping[str, Any]], lists: Mapping[str, Sequence[Mapping[str, str]]], rules: str = "") -> str:
    listed = "\n".join(f"- {i['name']}: {i.get('what') or brief_text('application_no_description')}" for i in inputs)
    held = "\n".join(f"{name}:\n" + "\n".join(f"  {row['id']}: {row['label']}" for row in rows) for name, rows in (lists or {}).items() if rows)
    return brief_text("application_facts", {"rules": rules, "name": solution.get("name", ""), "purpose": solution.get("purpose", ""),
                                            "question": solution.get("application_question") or brief_text("application_no_question"), "words": words.strip() or brief_text("application_no_words"),
                                            "preferences": preferences.strip() or brief_text("application_no_preferences"), "held": held or brief_text("application_no_lists"), "listed": listed}) + "\n"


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
    wanted = "\n".join(f"- {i['name']}: {i.get('what') or brief_text('application_no_description')}" for i in inputs)
    given = "\n".join(f"[{b['id']}] {b['label']}: {b['text']}" for b in blocks)
    raw = reply_of(ask(brief_text("application_known", {"rules": rules, "wanted": wanted, "given": given}) + "\n"))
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
