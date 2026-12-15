"""Muscle Memory arm: a practiced operation is carried all the way through, not only offered.

``offer_note`` (``offers.py``) hands a recalled operation to a planner as a note the planner may act on; this module
instead CARRIES the operation out, so a supported request finishes in one or two small model calls with no open
planning at all. One model call both confirms which declared operation a request asks for and fills the arguments
of its first steps; the steps then run through the consumer's own governed tool path (``run_step``), one at a time,
in order; a step may need a second small model call to fill its arguments from the earlier steps' results (for
example a start time chosen from a schedule just read). Fails closed at every point: an unreadable reply, a low
confidence, a request that asks for more than the operation does, a missing argument, or a failing step all stop
the direct path and hand the request back, honest about what (if anything) already ran.
"""
from __future__ import annotations

import json
import re
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

#: A confirmation (or an argument fill) below this stated confidence counts as none.
CONFIDENCE = 0.8
#: How many of an operation's declared example requests the model is shown.
EXAMPLES_SHOWN = 4

CARRY_PROMPT = """A person made a request. Below are operations a system practices, each with what it is for and, for
the steps that can be filled from the request alone, the arguments they need. Decide whether the request asks for
exactly one of these operations, for the WHOLE of the request and nothing beyond it. Most requests ask for none of
them, or for more than one operation does: that is also none.

Request: {request}
{context}
Operations:
{operations}

Reply with JSON only, no markdown, and use no em dashes:
{{"operation": "<the name of the one operation the request asks for, or an empty string>", "confidence": <0 to 1>,
"whole_request": <true if the operation covers everything the request asks for, false if the request asks for
anything beyond it>, "narrow": <true if the request asks only for a part, a filter or a judgment of what the operation
returns (for example one time of day, or what is overdue), false if it asks for all of it>, "calls": [{{"call": "<the step's call>", "arguments": {{...}}}}, ...]}}

"calls" fills, in order, the step or steps whose arguments come from the request alone. A step that repeats (one
call per item the request names, such as several goals) may appear more than once in "calls". Leave "calls" empty
if "operation" is empty."""

FILL_FROM_RESULTS_PROMPT = """A person made a request, already confirmed as the operation "{operation}". The step
below still needs its arguments, filled from the request and from what earlier steps found.

Request: {request}
{context}
Earlier results:
{results}

Step: {call}, arguments needed: {needed}
{repeat_note}
Reply with JSON only, no markdown, and use no em dashes:
{{"confidence": <0 to 1>, "calls": [{{"arguments": {{...}}}}, ...]}}"""

SAY_PROMPT = """Word a short reply to the person's request from what was done, in plain language, no em dashes.
Answer exactly what was asked and nothing more, briefly. Name things by their names, never by an id, and leave
out any code or identifier.

Request: {request}

What was done:
{done}

Reply with the words only, no JSON, no markdown."""

#: The reply a person gets when every wording of it still carried an identifier: the work is done, the details are on screen.
DONE_REPLY = "Done."
PLACEHOLDER = re.compile(r"\{(\w+)\}")
OPTIONAL_PART = re.compile(r"\[([^\[\]]*)\]")


def _extract_json(raw: str) -> Dict[str, Any]:
    text = str(raw or "")
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < start:
        raise ValueError("no JSON object in reply")
    return json.loads(text[start:end + 1])


def _request_steps(operation: Mapping[str, Any]) -> List[Mapping[str, Any]]:
    return [step for step in (operation.get("steps") or ()) if str(step.get("from", "request")) == "request"]


def _results_steps(operation: Mapping[str, Any]) -> List[Mapping[str, Any]]:
    return [step for step in (operation.get("steps") or ()) if str(step.get("from", "request")) == "results"]


def _operation_line(operation: Mapping[str, Any]) -> str:
    examples = "; ".join(f'"{example}"' for example in list(operation.get("examples") or ())[:EXAMPLES_SHOWN])
    lines = [f"- {operation.get('name', '')}: {operation.get('when', '')}" + (f" (requests it serves, for example: {examples})" if examples else "")]
    for step in _request_steps(operation):
        needed = ", ".join(f"{name} ({description})" for name, description in (step.get("arguments") or {}).items())
        lines.append(f"  step {step.get('call', '')} needs: {needed}" + ("; this step may repeat, once per item" if operation.get("repeat") else ""))
    return "\n".join(lines)


def _candidates_of(candidates_arm: Any, request: str, limit: int = 3) -> List[Dict[str, Any]]:
    finder = getattr(candidates_arm, "candidates", None) or getattr(candidates_arm, "recall", None)
    if finder is None:
        return []
    rows = finder(request, limit) or []
    return [dict(row) for row in rows]


def _confirm_and_fill(request: str, candidates: Sequence[Mapping[str, Any]], ask: Callable[[str], str],
                       context: str) -> Dict[str, Any]:
    """The one model call that both confirms and fills. Raises nothing; an unreadable reply is reported as such."""
    lines = "\n".join(_operation_line(candidate) for candidate in candidates)
    ctx = f"\nWhat is already known: {context}\n" if context else ""
    raw = ask(CARRY_PROMPT.format(request=request, context=ctx, operations=lines))
    data = _extract_json(raw)
    return {
        "operation": str(data.get("operation") or ""),
        "confidence": float(data.get("confidence") or 0),
        "whole_request": bool(data.get("whole_request", False)),
        "narrow": bool(data.get("narrow", False)),
        "calls": [dict(call) for call in (data.get("calls") or ()) if isinstance(call, Mapping)],
    }


def _fill_from_results(request: str, operation: Mapping[str, Any], step: Mapping[str, Any], done: Sequence[Mapping[str, Any]],
                        ask: Callable[[str], str], context: str) -> List[Dict[str, Any]]:
    """A second small model call that fills one ``from: results`` step's arguments. An unreadable or low-confidence
    reply fills nothing, which the caller treats as a missing argument (fail closed)."""
    results_text = "\n".join(f"- {entry['call']}: {entry['text']}" for entry in done) or "(none yet)"
    needed = ", ".join(f"{name} ({description})" for name, description in (step.get("arguments") or {}).items())
    ctx = f"\nWhat is already known: {context}\n" if context else ""
    repeat_note = "This step may repeat: return one entry in \"calls\" per item the request names." if operation.get("repeat") else ""
    raw = ask(FILL_FROM_RESULTS_PROMPT.format(operation=operation.get("name", ""), request=request, context=ctx,
                                               results=results_text, call=step.get("call", ""), needed=needed,
                                               repeat_note=repeat_note))
    data = _extract_json(raw)
    if float(data.get("confidence") or 0) < CONFIDENCE:
        return []
    return [{"call": step.get("call", ""), "arguments": dict(call.get("arguments") or {})}
            for call in (data.get("calls") or ()) if isinstance(call, Mapping)]


def _missing_argument(step: Mapping[str, Any], arguments: Mapping[str, Any]) -> Optional[str]:
    for name in (step.get("arguments") or {}):
        value = arguments.get(name)
        if value is None or (isinstance(value, str) and not value.strip()):
            return name
    return None


def _plain(text: str, plain: Optional[Callable[[str], str]]) -> str:
    return plain(text) if plain is not None else text


def _say(request: str, done: Sequence[Mapping[str, Any]], ask: Callable[[str], str],
         plain: Optional[Callable[[str], str]] = None, show: Optional[Callable[[str, Any], Optional[str]]] = None) -> str:
    """One model call words the answer from what the steps found. ``plain`` takes identifiers out of each result's text first, and a step run for one
    named thing (a ``quest_id`` argument, shown through ``show``) is headed with that thing's name."""
    parts = []
    for entry in done:
        head = ""
        if show is not None:
            for key, value in (entry.get("arguments") or {}).items():
                shown = show(key, value) if value not in (None, "") else None
                if shown and shown != str(value):
                    head = f" for {shown}"
                    break
        parts.append(f"- {entry['call']}{head}: {_plain(str(entry['text']), plain)}")
    rendered = "\n".join(parts) or "(nothing)"
    return str(ask(SAY_PROMPT.format(request=request, done=rendered)) or "").strip()


def _fields_of(entry: Mapping[str, Any]) -> Dict[str, Any]:
    """The values a template may name: the scalar fields of the step's structured result, then the arguments the step ran with (which win)."""
    data = entry.get("data")
    fields: Dict[str, Any] = {key: value for key, value in (data.items() if isinstance(data, Mapping) else ()) if isinstance(value, (str, int, float))}
    fields.update({key: value for key, value in (entry.get("arguments") or {}).items() if isinstance(value, (str, int, float))})
    return fields


def _filled(template: str, fields: Mapping[str, Any], show: Optional[Callable[[str, Any], Optional[str]]]) -> str:
    """``template`` with each ``{name}`` replaced by the field's display text (``show(name, value)``, else the value as written). A ``[part]`` in square
    brackets is kept only when every name in it has a value."""
    def shown(name: str) -> str:
        value = fields.get(name)
        if value in (None, ""):
            return ""
        text = show(name, value) if show is not None else None
        return str(text if text else value)

    def optional(match: "re.Match[str]") -> str:
        inner = match.group(1)
        return PLACEHOLDER.sub(lambda m: shown(m.group(1)), inner) if all(shown(m.group(1)) for m in PLACEHOLDER.finditer(inner)) else ""

    text = PLACEHOLDER.sub(lambda m: shown(m.group(1)), OPTIONAL_PART.sub(optional, template))
    return " ".join(text.split())


def carry_out(request: str, candidates_arm: Any, ask: Optional[Callable[[str], str]],
              run_step: Callable[[str, Mapping[str, Any]], Mapping[str, Any]], context: str = "", now: str = "",
              show: Optional[Callable[[str, Any], Optional[str]]] = None, plain: Optional[Callable[[str], str]] = None,
              unfit: Optional[Callable[[str], bool]] = None) -> Dict[str, Any]:
    """Carry a request out directly when it names exactly one practiced operation, filling and running every step
    through ``run_step`` (the consumer's own governed tool path: its consent gates, guards and receipts apply).
    Returns ``{"direct": True, "operation", "steps", "reply", "model_calls"}`` on success, or ``{"direct": False,
    "why", ...}`` to fall back to the normal path; a step that already ran before a later one fails is reported
    in ``"done"`` so the caller never claims work that did not happen. ``now`` is passed through to ``ask`` only
    via the prompts above if a caller composes it into ``context``; this function makes no time-of-day decision
    of its own. Never runs a step when confirmation is unavailable or the request is not carried out.

    The reply is part of the operation: ``reply`` ``template`` fills the operation's ``template`` sentence from the arguments and the structured ``data`` of
    its last step (no model call; ``show(name, value)`` turns a raw value into what a person reads, such as an id into a name, and a ``[part]`` of the
    template is dropped when a value in it is missing); ``result`` hands back the last step's text, unless the confirming call said the request is
    ``narrow`` (asks for a part of what the read returns), in which case one model call words just the answer; ``say`` always words it. ``plain`` takes
    identifiers out of a text a model reads, and ``unfit(reply)`` says a reply a person must not see (it carries an identifier): such a reply is
    worded again by a model from the plain texts, and when that also fails the reply is ``DONE_REPLY``. A step's result may carry ``data`` (structured)."""
    try:
        candidates = _candidates_of(candidates_arm, request)
    except Exception:  # noqa: BLE001 -- a supporting step never fails a turn
        candidates = []
    if not candidates:
        return {"direct": False, "why": "no practiced operation close enough", "candidate": ""}
    if ask is None:
        return {"direct": False, "why": "no confirmation available", "candidate": ""}
    by_name = {str(candidate.get("name", "")): candidate for candidate in candidates}

    try:
        decision = _confirm_and_fill(request, candidates, ask, context)
    except Exception:  # noqa: BLE001 -- an unreadable reply falls back, it never breaks the turn
        return {"direct": False, "why": "the confirmation reply could not be read", "candidate": ""}

    name = decision["operation"]
    if not name or name not in by_name:
        return {"direct": False, "why": "no practiced operation confirmed", "candidate": ""}
    if decision["confidence"] < CONFIDENCE:
        return {"direct": False, "why": "confirmation confidence too low", "candidate": name}
    if not decision["whole_request"]:
        return {"direct": False, "why": "the request asks for more than this operation does", "candidate": name}

    operation = by_name[name]
    request_steps = _request_steps(operation)
    calls_by_step: Dict[str, List[Dict[str, Any]]] = {}
    for call in decision["calls"]:
        calls_by_step.setdefault(str(call.get("call", "")), []).append(dict(call.get("arguments") or {}))
    for step in request_steps:
        fills = calls_by_step.get(str(step.get("call", "")))
        if not fills:
            if step.get("arguments"):
                return {"direct": False, "why": f"step {step.get('call', '')} was not filled", "candidate": name}
            fills = [{}]
        if not operation.get("repeat"):
            fills = fills[:1]
        for arguments in fills:
            missing = _missing_argument(step, arguments)
            if missing:
                return {"direct": False, "why": f"step {step.get('call', '')} is missing {missing}", "candidate": name}

    done: List[Dict[str, Any]] = []
    model_calls = 1
    all_steps = list(operation.get("steps") or ())
    for step in all_steps:
        call_name = str(step.get("call", ""))
        if str(step.get("from", "request")) == "results":
            try:
                fills = _fill_from_results(request, operation, step, done, ask, context)
            except Exception:  # noqa: BLE001
                fills = []
            model_calls += 1
            if not fills:
                return {"direct": False, "why": f"step {call_name} could not be filled from results", "done": done}
            if not operation.get("repeat"):
                fills = fills[:1]
        else:
            provided = calls_by_step.get(call_name, [])
            fills = [{"call": call_name, "arguments": arguments} for arguments in provided] or ([{"call": call_name, "arguments": {}}] if not step.get("arguments") else [])
            if not operation.get("repeat"):
                fills = fills[:1]
        for fill in fills:
            arguments = dict(fill.get("arguments") or {})
            missing = _missing_argument(step, arguments)
            if missing:
                return {"direct": False, "why": f"step {call_name} is missing {missing}", "done": done}
            try:
                result = run_step(call_name, arguments)
            except Exception as error:  # noqa: BLE001 -- a step that raises stops the direct path honestly
                return {"direct": False, "why": f"step {call_name} raised: {error}", "done": done}
            ok = bool((result or {}).get("ok"))
            text = str((result or {}).get("text", ""))
            done.append({"call": call_name, "arguments": arguments, "ok": ok, "text": text, "data": (result or {}).get("data")})
            if not ok:
                return {"direct": False, "why": f"step {call_name} did not succeed", "done": done}

    reply_mode = str(operation.get("reply") or "result")
    if reply_mode == "result" and decision["narrow"]:
        reply_mode = "say"
    last_call = str((all_steps[-1] if all_steps else {}).get("call", ""))
    reply = ""
    if reply_mode == "template" and operation.get("template"):
        reply = " ".join(_filled(str(operation["template"]), _fields_of(entry), show) for entry in done if entry["call"] == last_call)
        if not reply.strip():
            reply_mode = "say"
    elif reply_mode == "template":
        reply_mode = "say"
    if reply_mode == "say":
        try:
            reply = _say(request, done, ask, plain, show)
        except Exception:  # noqa: BLE001
            reply = _plain(done[-1]["text"], plain) if done else ""
        model_calls += 1
    elif reply_mode != "template":
        lead = str(operation.get("lead", ""))
        last_text = done[-1]["text"] if done else ""
        reply = f"{lead} {last_text}".strip() if lead else last_text
    if unfit is not None and reply and unfit(reply):
        try:
            reply = _say(request, done, ask, plain, show)
            model_calls += 1
        except Exception:  # noqa: BLE001
            reply = DONE_REPLY
        if not reply or unfit(reply):
            reply = DONE_REPLY

    return {"direct": True, "operation": name, "steps": done, "reply": reply, "model_calls": model_calls}


def learned_example(request: str, operation: str) -> Dict[str, str]:
    """A labeled example a consumer may add to its own store: the direct path carried ``request`` out as
    ``operation`` and nothing corrected it, or the normal path ended up making exactly that operation's calls.
    Tiny on purpose: the consumer owns the store and decides scope (global, per person, and so on)."""
    return {"operation": operation, "example": request}


def unlearned(request: str, operation: str) -> Dict[str, Any]:
    """The same shape as ``learned_example``, marked for removal: a person's correction after a direct turn."""
    return {"operation": operation, "example": request, "remove": True}
