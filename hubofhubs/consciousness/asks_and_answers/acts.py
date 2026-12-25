"""The shared, pure part of Asks and Answers: the pinned contract of ESOI's JSON, the neutral ask built from an act, the command rebuilt from ESOI's own record, and reply routing.
No environment read, no model call. Standard library, but for an act answered in words, whose screen ``screens`` lays out with ``esoi``."""
import re
import shlex
from typing import Any, Dict, List, Mapping, Optional, Sequence

from hubofhubs.consciousness.asks_and_answers.interface import Classifier
from hubofhubs.consciousness.asks_and_answers.screens import entries, screen_text

CONTRACT_VERSION = 1
"""The pinned shape of ESOI's JSON, checked by ``check_next`` and ``check_pending``. Version 1 is ESOI 0.18 (2026-12-20):

* ``esoi next --json --person KEY`` is an object. With an act open it holds ``act``: an object with ``kind`` (text), ``act_id`` (text) and ``choice_ids`` (a list of text);
  ``act.choices`` is a list of objects with ``id`` and optionally ``label``, ``name``, ``command``, ``owner_only``; ``act.later`` is an object with ``id`` and ``label``. With no act
  open it has no ``act`` and still has ``kind``.
* ``esoi pending --json --person KEY`` is a list of objects with ``id``, ``status`` and ``act`` (the same act).
A change to any of this raises ``CONTRACT_VERSION`` here and in the tests, never a silent guess."""

ALLOWED_COMMANDS = ("place", "specs", "intent", "reply", "defer", "accept", "override", "run-flow", "retire", "away")
NO_APPLY_COMMANDS = ("defer",)     # these write when run and have no --apply flag
SUPPORTED_KINDS = ("place-intent", "choose-intent", "owners-disagree", "waiting-for-person", "recover")
#: The acts that show a screen and are answered in words: no button keeps, cuts, chooses or says how it went.
WORD_KINDS = ("keep-applied", "answer-application-question", "gather-options", "compare-options", "choose-option", "apply-option", "carry-out", "look-back")
#: Work for AI where nobody else was named for it: the other options and the comparison, the solution a chosen idea applies, and a choice that was handed to AI.
AI_WORK = ("gather-options", "compare-options", "apply-option")
MACHINES = ("ai", "automation")      # holders that are never put to a person
OWNER_HOLDS = "the intent's owner"      # ESOI's holder of what is the owner's to decide
MAY_DECIDE_HOLDS = "whoever may decide"
DIFFERENT_TOPIC = "different-topic"
ANSWER_OPEN_QUESTION = "answer-open-question"
PERSON_KEY = re.compile(r"^[A-Za-z0-9_.@:-]{1,128}$")
PLACEHOLDER = re.compile(r"(^|=)[A-Z][A-Z_0-9 ]{2,}$")
SEPARATORS = ("&&", "||", ";", "|", ">", ">>", "<", "&")
EM_DASH = re.compile("\\s*[\u2014\u2013]\\s*")
CODE_SPAN = re.compile(r"\s*\(?`[^`]*`\)?")
OTHER_LABEL = "Something else, a different topic"


def plain(text: Any) -> str:
    """Words a person reads: no em or en dash, no code span."""
    return EM_DASH.sub(", ", CODE_SPAN.sub("", str(text or ""))).strip()


def valid_person(person: Any) -> bool:
    return isinstance(person, str) and bool(PERSON_KEY.match(person))


def act_shape_ok(act: Any) -> bool:
    return isinstance(act, dict) and isinstance(act.get("kind"), str) and isinstance(act.get("act_id"), str) and isinstance(act.get("choice_ids"), list)


def check_next(payload: Any) -> Optional[str]:
    """None when ``payload`` has the pinned shape of ``esoi next --json``, else a plain reason."""
    if isinstance(payload, dict) and payload.get("error"):
        return str(payload["error"])
    if not isinstance(payload, dict) or not isinstance(payload.get("kind"), str):
        return f"ESOI answered in a shape this arm does not know (contract {CONTRACT_VERSION}); nothing was offered"
    if "act" in payload and not act_shape_ok(payload["act"]):
        return f"ESOI returned an act without an id and choices (contract {CONTRACT_VERSION}); nothing was offered"
    return None


def check_pending(payload: Any) -> Optional[str]:
    if isinstance(payload, dict) and payload.get("error"):
        return str(payload["error"])
    if not isinstance(payload, list) or not all(isinstance(r, dict) and isinstance(r.get("id"), str) and isinstance(r.get("act"), dict) for r in payload):
        return f"ESOI listed its open acts in a shape this arm does not know (contract {CONTRACT_VERSION})"
    return None


def choices_of(act: Mapping[str, Any]) -> List[Dict[str, Any]]:
    """Every answer the act accepts, as ``{"id", "label", "command", "owner_only", "later"}``: its choices, then ``later``, then candidates of a choose-intent act, then any id ESOI lists that carries no record."""
    found: List[Dict[str, Any]] = []
    for item in act.get("choices") or []:
        if isinstance(item, dict) and (item.get("solution_id") or item.get("id")):
            ident = str(item.get("solution_id") or item.get("id"))
            found.append({"id": ident, "label": plain(item.get("name") or item.get("label") or ident), "command": item.get("command") if isinstance(item.get("command"), str) else "",
                          "owner_only": bool(item.get("owner_only")), "later": False})
    later = act.get("later")
    if isinstance(later, dict) and later.get("id") and not any(c["id"] == later["id"] for c in found):
        found.append({"id": str(later["id"]), "label": plain(later.get("label") or later["id"]), "command": "", "owner_only": False, "later": True})
    if act.get("kind") == "choose-intent":
        for item in act.get("candidates") or []:
            if isinstance(item, dict) and item.get("id") and not any(c["id"] == str(item["id"]) for c in found):
                found.append({"id": str(item["id"]), "label": plain(item.get("name") or item["id"]), "command": "", "owner_only": False, "later": False})
    for ident in act.get("choice_ids") or []:
        if str(ident) not in {c["id"] for c in found} and act.get("kind") != "choose-intent":
            found.append({"id": str(ident), "label": plain(str(ident).replace("-", " ")), "command": "", "owner_only": False, "later": False})
    return found


def to_ask(act: Mapping[str, Any], may_decide: bool = False) -> Optional[Dict[str, Any]]:
    """The neutral ask of an act, or None for a kind this arm does not carry: ``{"id", "kind", "text", "buttons": [{"choice_id", "label"[, "later": True]}]}``, with one "different topic" button last.
    A button carries only the choice id and the words shown on it, never a command; ``answer`` finds the choice by the ask id and the choice id and rebuilds the command from the source's own record.
    An act of ``WORD_KINDS`` is answered in words (``words_ask``). ``may_decide``: the caller's own access rule says that this person may decide, so nothing is named as the owner's."""
    if not act_shape_ok(act):
        return None
    if act.get("kind") in WORD_KINDS:
        return words_ask(act, may_decide)
    if act.get("kind") not in SUPPORTED_KINDS:
        return None
    buttons: List[Dict[str, Any]] = []
    for c in choices_of(act):
        button: Dict[str, Any] = {"choice_id": c["id"], "label": c["label"][:120]}
        if c["later"]:
            button["later"] = True
        buttons.append(button)
    buttons.append({"choice_id": DIFFERENT_TOPIC, "label": OTHER_LABEL})
    text = plain(act.get("question") or str(act.get("text") or "").split("\n")[0])[:700] or "A decision is needed from you."
    return {"id": str(act["act_id"]), "kind": str(act["kind"]), "text": text, "buttons": buttons}


def ai_does(act: Mapping[str, Any]) -> bool:
    """Whether the act is for AI and never put to a person."""
    holder = str((act.get("holder") or {}).get("type") or "").lower() if isinstance(act.get("holder"), Mapping) else ""
    return (act.get("kind") in AI_WORK and holder in ("", "ai") and act.get("how") != "run") or (act.get("kind") == "choose-option" and holder == "ai")


def options_of(act: Mapping[str, Any]) -> List[Dict[str, Any]]:
    """The options of an act as ``{"id", "number", "text", "chosen"}``."""
    return [{"id": str(i.get("id")), "number": i.get("number"), "text": str(i.get("value") or ""), "chosen": bool(i.get("chosen"))}
            for i in act.get("options") or [] if isinstance(i, Mapping) and i.get("id")]


def words_ask(act: Mapping[str, Any], may_decide: bool = False) -> Dict[str, Any]:
    """The ask of an act that is answered in words. Beside the keys of every ask: ``takes`` ("words"), ``screen`` (``screens.entries``), ``holder`` (``{"type", "name"}``, an empty type meaning
    anyone), ``how`` (of a line handed over: ``wait``, ``run`` or ``anyone``; else empty), ``intent`` and ``applied_id``, ``step`` (ESOI's ``{"number", "name"}``), ``options`` and ``still_right``.
    ``text`` is the whole screen, never cut; its one button is "different topic". ``takes`` is "work" for what AI does (never put to a person) and "" for what somebody else does, which is
    shown and not asked (``waiting``)."""
    holder = act.get("holder") if isinstance(act.get("holder"), Mapping) else {}
    if may_decide and holder.get("name") == OWNER_HOLDS:
        holder = {"type": holder.get("type"), "name": MAY_DECIDE_HOLDS}
    uses = act.get("uses") or []
    text = screen_text(act["screen"]) if act.get("screen") else str(act.get("question") or "")
    takes = "work" if ai_does(act) else "" if act.get("question") == "" else "words"
    return {"id": str(act["act_id"]), "kind": str(act["kind"]), "text": text or "A reply is needed from you.", "buttons": [{"choice_id": DIFFERENT_TOPIC, "label": OTHER_LABEL}],
            "takes": takes, **({"waiting": True} if not takes else {}), "step": dict(act.get("step") or {}), "options": options_of(act), "still_right": list(act.get("still_right") or []), "screen": entries(act), "holder": {"type": str(holder.get("type") or ""), "name": str(holder.get("name") or "")},
            "how": str(((uses[0] if uses else {}).get("operator") or {}).get("how") or ""), "intent": str(act.get("intent") or ""), "applied_id": str(act.get("applied_id") or "")}


def line_act(act: Mapping[str, Any], use: Mapping[str, Any]) -> Dict[str, Any]:
    """The carry-out act of one further line that is ready, as ESOI would hand it out alone."""
    from esoi.structure.library_adoption.carry_out import screen_of
    from esoi.structure.library_adoption.screen import as_data
    operator = use.get("operator") or {}
    return {"kind": "carry-out", "act_id": f"{act['act_id']}:{use['applied_as']}", "choice_ids": [], "intent": act.get("intent"), "applied_id": use["applied_as"],
            "holder": {"type": operator.get("type"), "name": operator.get("names") or "whoever does it"}, "uses": [use], "items": use.get("items"), "screen": as_data(screen_of(dict(use)))}


def asks_of(act: Mapping[str, Any], may_decide: bool = False) -> List[Dict[str, Any]]:
    """The asks of an act: one, but for a carry-out with several ready lines, which is one for each, the act's own first."""
    first = to_ask(act, may_decide)
    if first is None:
        return []
    more = [u for u in (act.get("uses") or [])[1:] if isinstance(u, Mapping) and u.get("applied_as") and u.get("items")] if act.get("kind") == "carry-out" else []
    return [first, *(words_ask(line_act(act, u), may_decide) for u in more)]


def for_a_machine(ask: Mapping[str, Any]) -> bool:
    """Whether this is AI's or an automation's to do: it is never put to a person."""
    return ask.get("takes") == "work" or ask.get("kind") == "carry-out" and (ask.get("how") == "run" or str((ask.get("holder") or {}).get("type") or "").lower() in MACHINES)


def rebuild(command: str, person: str) -> Dict[str, Any]:
    """The argument list (after the program name) of a command text from ESOI's record, or ``{"error": reason}``. Only ``esoi`` and an allowlisted subcommand pass; a placeholder ESOI left for a
    person to fill, a second command or anything that is not one plain command is refused; ``--person`` and ``--by`` are the caller's person key; ``--apply`` appears once."""
    try:
        tokens = shlex.split(command)
    except ValueError:
        return {"error": "that command could not be read as one command"}
    if not tokens or tokens[0] != "esoi":
        return {"error": "only esoi commands are run here"}
    if len(tokens) < 2 or tokens[1] not in ALLOWED_COMMANDS:
        return {"error": f"the esoi subcommand {tokens[1] if len(tokens) > 1 else ''!r} is not one this arm runs"}
    if any(t in SEPARATORS or t.startswith("(") or "$(" in t or "`" in t for t in tokens):
        return {"error": "that command is more than one plain esoi command"}
    if any(PLACEHOLDER.search(t) for t in tokens[2:]):
        return {"error": "that choice needs words from a person, which a button does not carry"}
    args: List[str] = []
    skip = False
    for token in tokens[1:]:
        if skip:
            skip = False
        elif token == "--apply":
            continue
        elif token in ("--person", "--by"):
            skip = True
        elif token.startswith(("--person=", "--by=")):
            continue
        else:
            args.append(token)
    sub = args[0]
    if sub in ("reply", "defer") or any(t == "--person" or t.startswith("--person=") for t in tokens[1:]):
        args += ["--person", person]
    if any(t == "--by" or t.startswith("--by=") for t in tokens[1:]):
        args += ["--by", person]
    if sub not in NO_APPLY_COMMANDS:
        args.append("--apply")
    return {"args": args}


def classify_free_text(text: str, candidates: Sequence[Mapping[str, str]], classifier: Optional[Classifier] = None) -> Optional[str]:
    """The id of the one candidate (``{"id", "label"}``) the text is about, or None. With no classifier, or an answer that is not a candidate id, the result is None, never a guess."""
    if not classifier or not str(text or "").strip() or not candidates:
        return None
    try:
        picked = classifier(text, candidates)
    except Exception:  # noqa: BLE001 -- an unusable classifier means unsure
        return None
    return picked if picked in {str(c.get("id")) for c in candidates} else None


def route_reply(text: str = "", *, choice_id: str = "", ask_id: str = "", focus: str = "", open_asks: Sequence[Mapping[str, Any]] = (),
                focus_candidates: Sequence[Mapping[str, str]] = (), classifier: Optional[Classifier] = None) -> Dict[str, Any]:
    """What a reply is about, in order: an explicit button (``ask_id`` and ``choice_id``), an explicit ``focus``, the named ask when it is answered in words, a classification of the free text among the
    open asks' buttons and the focus candidates, an open ask that is answered in words, else one question with two buttons. ``different_topic`` is in every result. ``open_asks`` are neutral asks (``to_ask``)."""
    other = {"label": OTHER_LABEL, "ask_id": ask_id, "choice_id": DIFFERENT_TOPIC}
    if choice_id:
        return {"route": "button", "ask_id": ask_id, "choice_id": choice_id, "different_topic": other}
    if focus:
        return {"route": "focus", "focus": focus, "different_topic": other}
    in_words = [a for a in open_asks if a.get("takes") == "words"]
    named = next((a for a in in_words if ask_id and a.get("id") == ask_id), None)
    if named:
        return {"route": "words", "ask_id": ask_id, "intent": named.get("intent", ""), "different_topic": other}
    candidates: List[Dict[str, str]] = []
    for ask in open_asks:
        for button in ask.get("buttons") or []:
            if button.get("choice_id") != DIFFERENT_TOPIC:
                candidates.append({"id": f"{ask.get('id')}:{button.get('choice_id')}", "label": str(button.get("label") or ""), "kind": "choice"})
    for item in focus_candidates:
        candidates.append({"id": f"focus:{item.get('id')}", "label": str(item.get("name") or item.get("id")), "kind": "focus"})
    picked = classify_free_text(text, candidates, classifier)
    if picked and picked.startswith("focus:"):
        return {"route": "classified-focus", "focus": picked[6:], "different_topic": other}
    if picked:
        picked_ask, _, picked_choice = picked.partition(":")
        return {"route": "classified-choice", "ask_id": picked_ask, "choice_id": picked_choice, "different_topic": other}
    if in_words and str(text or "").strip():
        return {"route": "words", "ask_id": str(in_words[0].get("id") or ""), "intent": in_words[0].get("intent", ""), "different_topic": other}
    first = open_asks[0] if open_asks else {}
    return {"route": "ask", "question": "Is this an answer to the open question, or something else?",
            "buttons": [{"label": "Answer the open question", "ask_id": str(first.get("id") or ask_id), "choice_id": ANSWER_OPEN_QUESTION}, other],
            "different_topic": other}
