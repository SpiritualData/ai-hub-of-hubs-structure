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

from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import clock_times

#: A confirmation (or an argument fill) below this stated confidence counts as none.
CONFIDENCE = 0.8
#: A confirmation between this and ``CONFIDENCE`` is enough to ASK what is missing (nothing runs, and the person can say no), never to run the operation.
ASK_CONFIDENCE = 0.4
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
returns (for example one time of day, or what is overdue), false if it asks for all of it>, "orders": <true if the request itself says to do something (add, make, change, log), false if its words only give a value, such as what a new thing is for, a name or a date>,
"inferred": ["<name of an argument whose value the person did
not state but you chose>", ...], "calls": [{{"call": "<the step's call>", "arguments": {{...}}}}, ...]}}

"calls" fills, in order, the step or steps whose arguments come from the request alone. Never invent, paraphrase or write a placeholder for an argument the
request does not give: leave it out of "arguments" (it is then asked of the person). A value the request gives in other words is given ("half an hour" is 30 minutes; someone who moved to a city means the time zone of that city): write it in
the form the argument asks for. "call" is always the name of a step as it stands in the operation, never the operation's own name. "confidence" is how sure you are WHICH operation the request asks for, never
how complete its arguments are: when the operation is clear and an argument is missing, still answer with high confidence, and "whole_request" is true when the operation covers
everything the request asks for, whether or not the request gave every argument (a request to add a goal that gives no title still asks for exactly the operation
that adds a goal). A message that gives what the assistant just asked for (what a new thing is for, which one, by when) asks for the operation that question
belonged to, as surely as if both were one message. Whatever an operation's own description says it does (reading what it needs first, choosing a time that overlaps nothing) is part of it, never something beyond it. A step that repeats (one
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
A value the person stated is used as they stated it, even when an earlier result clashes with it: they are told of the clash, so it takes nothing from "confidence", which is how
sure you are that these arguments do what the request asks. What the request leaves open (any free slot, some time in the afternoon) is yours to choose: any value that fits does what it asks, and
several that fit take nothing from "confidence" either.
Reply with JSON only, no markdown, and use no em dashes:
{{"stated": [<one for each argument whose value the request gives> {{"argument": "<its name>", "words": "<the words of the request that give it, copied, and no others>"}}, ...], "confidence": <0 to 1>, "inferred": ["<name of an argument whose value the person did not state but you chose>", ...], "calls": [{{"arguments": {{...}}}}, ...]}}"""

#: What an earlier filling did against the person's own words, put before the request when the step is filled once more.
NOT_AS_STATED = "An earlier filling of this step did not keep what the person stated: {what}. Use each as they stated it, whatever the earlier results show at that time."

BEYOND_PROMPT = """A person made a request, and a system has an operation that may be exactly what it asks for. Say whether the request asks for anything that the
operation does not do. The operation does everything its description says, including reading what it needs first and choosing a time or a value itself; a detail
the request leaves out is not a further ask.

Request: {request}

Operation "{name}": {when}
Steps it takes: {steps}

Reply with JSON only, no markdown, and use no em dashes: {{"what": "<in a few words, what the request asks for that the operation does not do (another action, or a question to be answered), or an empty string when there is nothing>", "beyond": <true when there is such a thing, false when there is none>}}"""

ANSWERS_PROMPT = """The conversation so far:

{conversation}

The person's newest message: {request}

A system has the operation "{name}": {when}

Reply with JSON only, no markdown, and use no em dashes: {{"offered": "<the assistant's last words that offer or suggest what this operation does, or that ask for what it needs, copied exactly, or an empty string when there are none>", "changed": "<what the newest message wants different from that, such as another time or length, or an empty string>", "answers": <true when the newest message says yes to that, also a yes that changes a detail, or gives what it asks for, and this operation is what then has to be done; false otherwise>}}"""

SAY_PROMPT = """Word a short reply to the person's request from what was done, in plain language, no em dashes.
Answer exactly what was asked and nothing more, briefly. Name things by their names, never by an id, and leave
out any code or identifier. Say only what the steps below found: never say that something is absent, empty, none or not
recorded unless a step below read that very thing and showed it so, and when the request asks for something no step read,
say that it was not read.
Open with the answer itself. When you name the things one by one, name each once with how it stands, and give no count of them in front. When they ask when, which or how many, that is the exact value that fits what they need, named in full (for an hour, a start and an end).
A rule or preference of theirs shown below decides what fits: what breaks it is not available, so never call it free, open or an option, and mention the rule only in a few words.

{before}Request: {request}

What was done:
{done}

If the conversation above says how replies are to be (only the number, no lists), the reply is that and nothing else.
Reply with the words only, no JSON, no markdown."""

#: Characters of the earlier conversation the wording call sees (its end): an instruction given there about how to answer.
SAY_CONVERSATION_CHARS = 1500
#: The reply a person gets when every wording of it still carried an identifier: the work is done, the details are on screen.
DONE_REPLY = "Done."
PLACEHOLDER = re.compile(r"\{(\w+)\}")
UNSURE_OF_NONE = ("An earlier reading was not sure that none of these serves the request. Take the closest one first: when the request orders what it does, it is that one, whatever detail is "
                  "still missing; when the request orders something else, it is none.")

LEFT_OUT = "An earlier reading left out {names} of {operation}. Fill each of them that the request gives, in whatever words; one it does not give stays left out."

OPTIONAL_PART = re.compile(r"\[([^\[\]]*)\]")


class UnsureOfArguments(ValueError):
    """A step's arguments were filled from what was read, and the reading is not sure they do what the request asks."""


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
        "orders": data.get("orders") is not False,
        "calls": [dict(call) for call in (data.get("calls") or ()) if isinstance(call, Mapping)],
        "inferred": [str(name) for name in (data.get("inferred") or ()) if isinstance(name, str)],
    }


def _left_out(request: str, operation: Mapping[str, Any], step: Mapping[str, Any], arguments: Mapping[str, Any], ask: Callable[[str], str], context: str) -> Dict[str, Any]:
    """The arguments of ``step`` a second reading finds stated in the request where the first left them out. {} when it cannot be read, names another operation or only chose them itself."""
    lacking = [name for name in (step.get("arguments") or {}) if arguments.get(name) in (None, "")]
    note = LEFT_OUT.format(names=", ".join(lacking), operation=operation.get("name", ""))
    try:
        again = _confirm_and_fill(request, [operation], ask, f"{context}\n{note}".strip())
    except Exception:  # noqa: BLE001 -- what is still missing is then asked for
        return {}
    given = next((call.get("arguments") for call in again["calls"] if isinstance(call.get("arguments"), Mapping)), {}) if again["operation"] == operation.get("name") else {}
    return {name: given[name] for name in lacking if given.get(name) not in (None, "") and name not in again["inferred"] and not echoes_request(given[name], request)}


def _asks_beyond(request: str, operation: Mapping[str, Any], ask: Callable[[str], str]) -> bool:
    """Whether the request asks for something the operation does not do: one small model call. An unreadable reply says it does (it fails closed)."""
    steps = "; ".join(str(step.get("call", "")) for step in (operation.get("steps") or ()))
    try:
        data = _extract_json(ask(BEYOND_PROMPT.format(request=request, name=operation.get("name", ""), when=operation.get("when", ""), steps=steps)))
        return data.get("beyond") is None or bool(data.get("beyond"))      # a yes or no: a sentence saying "nothing beyond it" was read as something beyond it
    except Exception:  # noqa: BLE001
        return True


def answers_what_was_asked(request: str, operation: Mapping[str, Any], conversation: str, ask: Callable[[str], str]) -> bool:
    """Whether the message accepts what the assistant just offered, or gives what it just asked for: one small model call that must copy those words from the conversation, where
    code looks them up. An unreadable reply says no."""
    said = str(conversation or "").strip()[-SAY_CONVERSATION_CHARS:]
    try:
        data = _extract_json(ask(ANSWERS_PROMPT.format(conversation=said, request=request, name=operation.get("name", ""), when=operation.get("when", ""))))
    except Exception:  # noqa: BLE001
        return False
    offered = _words(data.get("offered") or "")
    return data.get("answers") is True and len(offered) >= 8 and offered in _words(said)


def not_as_stated(filled: Mapping[str, Any], request: str) -> List[str]:
    """The times a filling says the person stated, in words of the request that hold one clock time and nothing more, and then replaced by another time."""
    found: List[str] = []
    rows = [call.get("arguments") for call in filled.get("calls") or () if isinstance(call, Mapping) and isinstance(call.get("arguments"), Mapping)]
    for stated in filled.get("stated") or ():
        name, words = (str(stated.get("argument") or ""), str(stated.get("words") or "").strip()) if isinstance(stated, Mapping) else ("", "")
        if not words or words.lower() not in request.lower():
            continue
        clocks = clock_times(words)
        alone = len(clocks) == 1 and not re.sub(r"[^\w]|\b(at|around|by|for)\b", "", words[:clocks[0][0]] + words[clocks[0][1]:], flags=re.I)
        values = [clock_times(str(row.get(name) or "")) for row in rows]
        if alone and len(rows) == 1 and values[0] and (values[0][0][2] - clocks[0][2]) % (24 * 60 if clocks[0][3] else 12 * 60):
            found.append(f'{name} is "{words}"')
    return found


def _fill_from_results(request: str, operation: Mapping[str, Any], step: Mapping[str, Any], done: Sequence[Mapping[str, Any]],
                        ask: Callable[[str], str], context: str) -> List[Dict[str, Any]]:
    """A second small model call that fills one ``from: results`` step's arguments. An unreadable or low-confidence
    reply fills nothing, which the caller treats as a missing argument (fail closed). One that puts its own choice in the place of a value the person stated is asked once more;
    a second such answer is not sure of its arguments."""
    results_text = "\n".join(f"- {entry['call']}: {entry['text']}" for entry in done) or "(none yet)"
    needed = ", ".join(f"{name} ({description})" for name, description in (step.get("arguments") or {}).items())
    ctx = f"\nWhat is already known: {context}\n" if context else ""
    repeat_note = "This step may repeat: return one entry in \"calls\" per item the request names." if operation.get("repeat") else ""

    def filled(note: str) -> Dict[str, Any]:
        return _extract_json(ask(FILL_FROM_RESULTS_PROMPT.format(operation=operation.get("name", ""), request=request, context=ctx, results=results_text, call=step.get("call", ""), needed=needed,
                                                                 repeat_note="\n".join(part for part in (repeat_note, note) if part))))
    data = filled("")
    changed = not_as_stated(data, request)
    if changed:
        data = filled(NOT_AS_STATED.format(what="; ".join(changed)))
        if not_as_stated(data, request):
            raise UnsureOfArguments("a value the person stated was replaced")
    if float(data.get("confidence") or 0) < CONFIDENCE:
        raise UnsureOfArguments(f"fill confidence {data.get('confidence')}")
    inferred = [str(name) for name in (data.get("inferred") or ()) if isinstance(name, str)]
    return [{"call": step.get("call", ""), "arguments": dict(call.get("arguments") or {}), "inferred": inferred}
            for call in (data.get("calls") or ()) if isinstance(call, Mapping)]


def without_neighbours_flags(arguments: Mapping[str, Any], declared: Mapping[str, Any], others: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    """``arguments`` without a yes or no flag that only another operation of the same list declares: the operations are read side by side, so one's flag is sometimes written on its
    neighbour, whose step then refuses the whole call. Only a flag is left out, since it holds nothing the person said; a value under a neighbour's name stays, and stops the direct path."""
    from hubofhubs.body.muscle_memory import operation_records as records
    own = {name for step in declared.get("steps") or () for name in (step.get("arguments") or {})} | {str(field["name"]) for field in records.fields_of(declared)}
    neighbours = {name for other in others for step in (other.get("steps") or ()) for name in (step.get("arguments") or {})}
    return {name: value for name, value in arguments.items() if name in own or name not in neighbours or not isinstance(value, bool)}


def _missing_argument(step: Mapping[str, Any], arguments: Mapping[str, Any]) -> Optional[str]:
    for name in (step.get("arguments") or {}):
        value = arguments.get(name)
        if value is None or (isinstance(value, str) and not value.strip()):
            return name
    return None


def missing_names(declared: Mapping[str, Any], step: Mapping[str, Any]) -> List[str]:
    """Every argument of ``step`` that has no value yet and that a person could be asked for (a declared field). The step's own argument values decide."""
    from hubofhubs.body.muscle_memory import operation_records as records
    names = {str(field["name"]) for field in records.fields_of(declared)}
    values = step.get("arguments") or {}
    wanted = (next((s.get("arguments") for s in declared.get("steps", ()) if s.get("call") == step.get("call")), None) or values)
    return [name for name in wanted if name in names and (values.get(name) is None or (isinstance(values.get(name), str) and not values[name].strip()))]


def _words(text: str) -> str:
    return " ".join(re.findall(r"[a-z0-9']+", str(text).lower()))


def echoes_request(value: Any, request: str) -> bool:
    """Whether an argument merely repeats the request itself (a model that was given no title may write the request as the title). Such a value is no argument."""
    mine, theirs = _words(value), _words(request)
    return bool(mine) and len(theirs.split()) >= 4 and (mine == theirs or (mine in theirs and len(mine) >= 0.9 * len(theirs)))


def _plain(text: str, plain: Optional[Callable[[str], str]]) -> str:
    return plain(text) if plain is not None else text


def _say(request: str, done: Sequence[Mapping[str, Any]], ask: Callable[[str], str],
         plain: Optional[Callable[[str], str]] = None, show: Optional[Callable[[str, Any], Optional[str]]] = None, conversation: str = "") -> str:
    """One model call words the answer from what the steps found. ``plain`` takes identifiers out of each result's text first, and a step run for one
    named thing (an ``item_id`` argument, shown through ``show``) is headed with that thing's name."""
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
    said = str(conversation or "").strip()[-SAY_CONVERSATION_CHARS:]
    before = f"The conversation before the request (follow what they asked earlier about how to answer):\n{said}\n\n" if said else ""
    return str(ask(SAY_PROMPT.format(before=before, request=request, done=rendered)) or "").strip()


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


def reply_mode_of(operation: Mapping[str, Any], narrow: bool) -> str:
    mode = str(operation.get("reply") or "result")
    if mode == "template" and not operation.get("template"):
        mode = "say"
    return "say" if mode == "result" and narrow else mode


def compose_reply(operation: Mapping[str, Any], request: str, done: Sequence[Mapping[str, Any]], ask: Optional[Callable[[str], str]],
                  show: Optional[Callable[[str, Any], Optional[str]]], plain: Optional[Callable[[str], str]], unfit: Optional[Callable[[str], bool]],
                  narrow: bool, conversation: str = "") -> "tuple[str, int]":
    """The reply of a finished operation and the model calls it cost: its template (no call), the last step's text, or one worded call (see ``carry_out``)."""
    from hubofhubs.body.muscle_memory import operation_records as records
    show = records.shown_by(operation, show)
    reply_mode = reply_mode_of(operation, narrow)
    all_steps = list(operation.get("steps") or ())
    last_call = str((all_steps[-1] if all_steps else {}).get("call", ""))
    reply, calls = "", 0
    if reply_mode == "template":
        reply = " ".join(_filled(str(operation["template"]), _fields_of(entry), show) for entry in done if entry["call"] == last_call)
        if not reply.strip():
            reply_mode = "say"
    if reply_mode == "say":
        try:
            if ask is None:
                raise ValueError("no model to word the reply")
            reply = _say(request, done, ask, plain, show, conversation)
        except Exception:  # noqa: BLE001
            reply = _plain(done[-1]["text"], plain) if done else ""
        calls += 1
    elif reply_mode != "template":
        lead = str(operation.get("lead", ""))
        last_text = ""
        if done:        # a step that repeated says what every one of its runs returned, not only the last
            last_text = " ".join(e["text"] for e in done if e["call"] == last_call) if operation.get("repeat") else done[-1]["text"]
        reply = f"{lead} {last_text}".strip() if lead else last_text
    if unfit is not None and reply and unfit(reply):
        try:
            if ask is None:
                raise ValueError("no model")
            reply = _say(request, done, ask, plain, show, conversation)
            calls += 1
        except Exception:  # noqa: BLE001
            reply = DONE_REPLY
        if not reply or unfit(reply):
            reply = DONE_REPLY
    return reply, calls


def _sources(declared: Mapping[str, Any], steps: Sequence[Mapping[str, Any]], inferred: Sequence[str], previous: Optional[Mapping[str, Any]] = None,
             stated: Sequence[str] = (), defaulted: Sequence[str] = ()) -> Dict[str, Dict[str, Any]]:
    """``{name: {"value", "source"}}`` over the operation's fields from the steps' arguments: ``inferred`` names are drafts, the rest were stated."""
    from hubofhubs.body.muscle_memory import operation_records as records
    names = [str(field["name"]) for field in records.fields_of(declared)]
    flat = records.flat_arguments(steps, names)
    out: Dict[str, Dict[str, Any]] = {}
    for name in names:
        value = flat.get(name)
        was = (previous or {}).get(name) or {}
        if value in (None, ""):
            out[name] = {"value": None, "source": "default"}
        elif name in stated:
            out[name] = {"value": value, "source": "stated"}
        elif name in defaulted:
            out[name] = {"value": value, "source": "default"}
        else:
            out[name] = {"value": value, "source": "inferred" if name in inferred else str(was.get("source") or "stated")}
    return out


def _will(declared: Mapping[str, Any], arguments: Mapping[str, Any], show: Optional[Callable[[str, Any], Optional[str]]]) -> str:
    """The sentence a person reads for an operation that waits for their yes: nothing has changed yet."""
    from hubofhubs.body.muscle_memory import operation_records as records
    shown = records.shown_by(declared, show)
    values = {name: entry.get("value") for name, entry in arguments.items()}
    template = str(declared.get("will") or "")
    body = records.filled_text(template, values, shown) if template else ""
    if not body:
        parts = [f"{field.get('label') or records.humanize(str(field['name']))}: {shown(str(field['name']), values.get(str(field['name']))) or values.get(str(field['name']))}"
                 for field in records.fields_of(declared) if values.get(str(field["name"])) not in (None, "")]
        body = f"I am ready to {str(declared.get('title') or declared.get('name', '')).lower()}" + (f" ({'; '.join(parts)})." if parts else ".")
    return f"{body} Nothing has been changed yet."


def held_result(declared: Mapping[str, Any], request: str, done: Sequence[Mapping[str, Any]], held: Sequence[Mapping[str, Any]], previous: Optional[Mapping[str, Any]],
                stated: Sequence[str], model_calls: int, show: Optional[Callable[[str, Any], Optional[str]]], inferred: Sequence[str] = (),
                defaulted: Sequence[str] = ()) -> Dict[str, Any]:
    """The result of an operation stopped before its first writing step: ``state`` ``awaiting_approval`` with the steps that would run (``proposed_steps``) and
    nothing changed. ``run_proposed`` runs it later, with edited arguments."""
    from hubofhubs.body.muscle_memory import operation_records as records
    arguments = _sources(declared, [*done, *held], inferred, previous, stated, defaulted)
    result = {"direct": True, "state": "awaiting_approval", "operation": str(declared.get("name", "")), "arguments": arguments, "steps": list(done),
              "proposed_steps": [{"call": str(step.get("call", "")), "from": str(step.get("from", "request")), "arguments": dict(step.get("arguments") or {})} for step in held],
              "reply": _will(declared, arguments, show), "model_calls": model_calls, "declared": dict(declared), "request": request,
              "reply_mode": "template", "missing": [], "question": ""}
    result["record"] = records.operation_record(result)
    return result


def asking_result(declared: Mapping[str, Any], request: str, steps: Sequence[Mapping[str, Any]], missing: Sequence[str], question: str, inferred: Sequence[str],
                  model_calls: int, previous: Optional[Mapping[str, Any]] = None, stated: Sequence[str] = ()) -> Dict[str, Any]:
    """The result of an operation that cannot run for want of a value: ``state`` ``asking`` with the names still ``missing`` and the one ``question`` that asks for them."""
    from hubofhubs.body.muscle_memory import operation_records as records
    arguments = _sources(declared, steps, inferred, previous, stated)
    result = {"direct": True, "state": "asking", "operation": str(declared.get("name", "")), "arguments": arguments, "steps": [],
              "proposed_steps": [{"call": str(step.get("call", "")), "from": str(step.get("from", "request")), "arguments": dict(step.get("arguments") or {})} for step in steps],
              "missing": list(missing), "question": question, "reply": question, "model_calls": model_calls, "declared": dict(declared), "request": request,
              "reply_mode": "template"}
    result["record"] = records.operation_record(result)
    return result


def question_for(declared: Mapping[str, Any], request: str, missing: Sequence[str], values: Mapping[str, Any], ask: Callable[[str], str],
                 elicit: Optional[Callable[..., Mapping[str, Any]]]) -> "tuple[str, Dict[str, Any], int]":
    """The question that asks for what is missing, in the operation's own words trimmed to the missing part (``elicit`` of the hub, handed in by the consumer;
    one model call), and any value that call found. Without ``elicit`` (or when it gives no question) the question is built from the field labels."""
    from hubofhubs.body.muscle_memory import operation_records as records
    fields = {str(field["name"]): field for field in records.fields_of(declared)}
    found: Dict[str, Any] = {}
    question, calls = "", 0
    if elicit is not None:
        parameters = [{"name": name, "what": str(field.get("label") or name), **({"default": str(field["default"])} if field.get("default") not in (None, "") else {})}
                      for name, field in fields.items() if field.get("default") not in (None, "")]
        inputs = [{"name": name, "what": str(field.get("label") or records.humanize(name)), "user_can_supply": True} for name, field in fields.items()
                  if field.get("default") in (None, "")]
        interface = {"solution_id": str(declared.get("name", "")), "parameters": parameters, "inputs": inputs, "application_question": str(declared.get("question") or "")}
        try:
            got = elicit(request, interface, ask, known={k: v for k, v in values.items() if v not in (None, "")})
            calls = 1
            found = {name: entry["value"] for name, entry in (got.get("values") or {}).items() if isinstance(entry, Mapping) and name in missing
                     and entry.get("source") in ("stated", "default") and entry.get("value") not in (None, "") and not echoes_request(entry.get("value"), request)}
            missing = [name for name in missing if name not in found]
            question = str(got.get("question") or "") if missing else ""
        except Exception:  # noqa: BLE001 -- a question is always asked, in the plainest words
            question = ""
    if not missing:
        return "", found, calls
    each = declared.get("questions") or {}
    if all(each.get(name) for name in missing):
        question = " ".join(str(each[name]) for name in missing)      # the operation's own question for each missing part, in its own words
    return question or label_question(declared, missing), found, calls


def label_question(declared: Mapping[str, Any], missing: Sequence[str]) -> str:
    """The question built from the field labels alone, for when nothing worded one."""
    from hubofhubs.body.muscle_memory import operation_records as records
    fields = {str(field["name"]): field for field in records.fields_of(declared)}
    labels = [str(fields.get(name, {}).get("label") or records.humanize(name)).lower() for name in missing]
    return f"What is the {labels[0]}?" if len(labels) == 1 else f"Please give the {', the '.join(labels[:-1])} and the {labels[-1]}."


def carry_out(request: str, candidates_arm: Any, ask: Optional[Callable[[str], str]],
              run_step: Callable[[str, Mapping[str, Any]], Mapping[str, Any]], context: str = "", now: str = "",
              show: Optional[Callable[[str, Any], Optional[str]]] = None, plain: Optional[Callable[[str], str]] = None,
              unfit: Optional[Callable[[str], bool]] = None, approve: str = "never", last_operation: Optional[Mapping[str, Any]] = None,
              pending: Optional[Mapping[str, Any]] = None, choices: Optional[Callable[..., Sequence[Mapping[str, Any]]]] = None,
              elicit: Optional[Callable[..., Mapping[str, Any]]] = None, capture: Optional[Callable[..., Mapping[str, Any]]] = None,
              defaults: Optional[Callable[[str, Mapping[str, Any]], Any]] = None, conversation: str = "") -> Dict[str, Any]:
    """Carry a request out directly when it names exactly one practiced operation, filling and running every step
    through ``run_step`` (the consumer's own governed tool path: its consent gates, guards and receipts apply).
    Returns ``{"direct": True, "operation", "steps", "reply", "model_calls", "state", "record"}`` on success, or ``{"direct": False,
    "why", ...}`` to fall back to the normal path; a step that already ran before a later one fails is reported
    in ``"done"`` so the caller never claims work that did not happen. Once something was changed, or may have been (a step that changes something raised, or its result says ``unknown``),
    the request is never handed back: the result is ``state`` ``unfinished`` with what was done and what nobody knows, so no change is made twice. ``now`` is passed through to ``ask`` only
    via the prompts above if a caller composes it into ``context``; this function makes no time-of-day decision
    of its own. Never runs a step when confirmation is unavailable or the request is not carried out. ``conversation`` is what was said before this message, when
    there was anything: a missing value that nothing can word a question for then leaves the turn to the normal path, which can read it. ``context`` alone (the date,
    what was read) is no conversation.

    The reply is part of the operation: ``reply`` ``template`` fills the operation's ``template`` sentence from the arguments and the structured ``data`` of
    its last step (no model call; ``show(name, value)`` turns a raw value into what a person reads, such as an id into a name, and a ``[part]`` of the
    template is dropped when a value in it is missing); ``result`` hands back the last step's text, unless the confirming call said the request is
    ``narrow`` (asks for a part of what the read returns), in which case one model call words just the answer; ``say`` always words it. ``plain`` takes
    identifiers out of a text a model reads, and ``unfit(reply)`` says a reply a person must not see (it carries an identifier): such a reply is
    worded again by a model from the plain texts, and when that also fails the reply is ``DONE_REPLY``. A step's result may carry ``data`` (structured).

    What a person can do with the operation: ``approve`` (``never``, ``writes``, ``always``) says when the person's yes comes first. When it applies to the
    confirmed operation, nothing that changes anything runs (the reads that fill arguments may) and the result is ``{"direct": True, "state":
    "awaiting_approval", "operation", "arguments", "proposed_steps", "reply" (what will happen)}``; ``run_proposed`` (``operation_records``) runs it later,
    with edited arguments. A required argument still missing after the one confirming call is not a fallback when the operation says what to ask
    (``question``, or a declared field that is ``required``): the result is ``state`` ``asking`` with ``missing`` and the one ``question``, asked through
    ``elicit`` (the hub's ``hubofhubs.api.elicit``, handed in by the consumer so Body imports nothing from Intelligence; without it the question is built from
    the field labels). An argument the model chose and the person did not state is in ``arguments`` with ``source`` ``inferred``. ``last_operation`` is the
    record of the conversation's last operation: it serves the two generic follow-up entries (``correct_last_operation``, ``undo_last_operation``), which change
    that item in place (``target`` is its updated record). ``pending`` is the record of an operation that waits (``asking`` or ``awaiting_approval``): a message that
    answers it is carried on, one that approves or cancels it is applied, anything else goes on as a new request. ``choices(name, field)`` lists the options
    of a picked-from-a-list field, ``capture(operation, arguments, done)`` what to remember from before a change, for an undo that restores it, and ``defaults(name,
    field)`` a value for a declared field the person did not give (a field's own ``default`` comes first): such a value is never asked for and has ``source`` ``default``."""
    from hubofhubs.body.muscle_memory import operation_records as records
    if pending and pending.get("state") in ("asking", "awaiting_approval") and ask is not None:
        decided = records.continue_pending(request, pending, ask, show, choices)
        if decided["action"] == "cancel":
            return {"direct": True, "state": "cancelled", "follow_up": "cancel", "operation": str(pending.get("operation", "")), "steps": [], "reply": "Cancelled. Nothing was changed.",
                    "model_calls": 1, "target": records.cancel_record(pending)}
        if decided["action"] in ("answer", "approve"):
            carried = records.run_proposed(pending, decided["arguments"], run_step, ask, show, plain, unfit, approve="never" if decided["action"] == "approve" else approve, capture=capture,
                                           defaults=defaults)
            if carried.get("direct"):
                carried["model_calls"] = int(carried.get("model_calls") or 0) + 1
                carried["target"] = records.cancel_record(pending)
                return carried
            if carried.get("missing"):
                declared = dict(pending.get("declared") or {})
                merged = [{"call": s.get("call"), "from": s.get("from", "request"),
                           "arguments": {**(s.get("arguments") or {}), **{k: v for k, v in decided["arguments"].items() if k in (s.get("arguments") or {}) or k in carried["missing"]}}}
                          for s in pending.get("proposed_steps") or ()]
                missing = [name for name in carried["missing"]]
                question, found, extra = question_for(declared, request, missing, records.flat_arguments(merged, [str(f["name"]) for f in records.fields_of(declared)]), ask, elicit)
                asked = asking_result(declared, str(pending.get("request", "")), merged, missing, question, [], 1 + extra, pending.get("arguments"), stated=list(decided["arguments"]))
                asked["target"] = records.cancel_record(pending)
                return asked
            return {"direct": False, "why": carried.get("why", "the waiting operation could not be carried on"), "done": carried.get("done", []), "candidate": str(pending.get("operation", ""))}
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
    except Exception as error:  # noqa: BLE001 -- an unreadable reply falls back, it never breaks the turn
        return {"direct": False, "why": f"the confirmation reply could not be read ({type(error).__name__}: {str(error)[:120]})", "candidate": ""}

    extra_calls = 0
    if not decision["operation"] and decision["orders"] and ASK_CONFIDENCE <= decision["confidence"] < CONFIDENCE:
        # An order, and the reading is unsure that nothing practiced serves it: asked once more, for that alone, before the slow way is taken.
        try:
            extra_calls += 1
            decision = _confirm_and_fill(request, candidates, ask, f"{context}\n{UNSURE_OF_NONE}".strip())
        except Exception:  # noqa: BLE001 -- the first reading stands
            pass
    name = decision["operation"]
    if not name or name not in by_name:
        return {"direct": False, "why": "no practiced operation confirmed", "candidate": ""}
    uncertain = decision["confidence"] < CONFIDENCE
    if decision["confidence"] < ASK_CONFIDENCE:
        return {"direct": False, "why": f"confirmation confidence too low ({decision['confidence']})", "candidate": name, "confidence": decision["confidence"]}
    if not decision["whole_request"]:
        # One focused look at the one thing the all-in-one reply is least steady about (a request that is exactly this operation is sometimes marked as asking for more).
        extra_calls += 1
        if not _asks_beyond(request, by_name[name], ask):
            decision["whole_request"] = True
    if not decision["whole_request"]:
        # The operation is the right one and its steps were filled from the request; only the rest of the request is beyond it. The filled calls
        # ride on the result so a caller that reads ahead (gathering before the first plan) uses them instead of guessing the arguments again.
        return {"direct": False, "why": "the request asks for more than this operation does", "candidate": name, "calls": decision["calls"]}

    if records.is_follow_up(name):
        if not last_operation:
            return {"direct": False, "why": "there is no earlier operation to follow up on", "candidate": name}
        done_up = records.follow_up(request, str(by_name[name].get("follow_up") or ("undo" if name == records.UNDO_NAME else "correct")), last_operation, ask, run_step, show, choices, plain, unfit)
        done_up["model_calls"] = int(done_up.get("model_calls") or 0) + 1
        return done_up

    operation = by_name[name]
    declared = records.declared_of(operation)
    request_steps = _request_steps(operation)
    inferred = set(decision["inferred"])
    for call in decision["calls"] if decision["orders"] else ():       # an argument that only repeats the order is no argument, so it is asked for; a message that gives a value is one
        arguments = call.get("arguments")
        if isinstance(arguments, dict):
            call["arguments"] = {key: value for key, value in arguments.items() if not (isinstance(value, str) and echoes_request(value, request))}
    for call in decision["calls"]:
        if isinstance(call.get("arguments"), dict):
            call["arguments"] = without_neighbours_flags(call["arguments"], declared, [other for other in candidates if str(other.get("name", "")) != name])
    calls_by_step: Dict[str, List[Dict[str, Any]]] = {}
    own_steps = {str(step.get("call", "")) for step in request_steps}
    for call in decision["calls"]:
        if str(call.get("call", "")) == name and name not in own_steps and len(own_steps) == 1:      # the one step, filled under the operation's name
            call["call"] = next(iter(own_steps))
        calls_by_step.setdefault(str(call.get("call", "")), []).append(dict(call.get("arguments") or {}))
    if not operation.get("repeat"):
        # A step that does not repeat runs once per place the operation declares it. A request that names more items than that (two goals for an operation that adds one) is not
        # covered by the operation, and running only the first would drop the rest without a word: the normal path takes it, with every item the model filled.
        declared_times: Dict[str, int] = {}
        for step in request_steps:
            declared_times[str(step.get("call", ""))] = declared_times.get(str(step.get("call", "")), 0) + 1
        if any(len(given) > declared_times.get(call_name, 0) > 0 for call_name, given in calls_by_step.items()):
            return {"direct": False, "why": "the request names more items than this operation carries out at once", "candidate": name, "calls": decision["calls"]}
    required_fields = {str(field["name"]) for field in records.fields_of(declared) if field.get("required")}
    askable = bool(operation.get("question")) or bool(required_fields)
    defaulted: set = set()
    model_calls = 1 + extra_calls
    seen: Dict[str, int] = {}
    refilled = False
    for step in request_steps:
        # An operation may use one call twice (two days read): its n-th step takes the n-th filled call, the last one when the model gave fewer.
        occurrence = seen[str(step.get("call", ""))] = seen.get(str(step.get("call", "")), -1) + 1
        every = calls_by_step.get(str(step.get("call", "")))
        fills = [every[min(occurrence, len(every) - 1)]] if every and not operation.get("repeat") and len(every) > 1 else every
        if not fills:
            if step.get("arguments") and not askable:
                return {"direct": False, "why": f"step {step.get('call', '')} was not filled", "candidate": name}
            fills = [{}]
        if not operation.get("repeat"):
            fills = fills[:1]
        for arguments in fills:
            defaulted |= set(records.apply_defaults(declared, step, arguments, defaults))
            missing = _missing_argument(step, arguments)
            if missing and decision["orders"] and arguments and not operation.get("repeat") and not refilled:      # some of it was filled: the rest is read for once more before it is asked for
                refilled = True
                model_calls += 1
                arguments.update(_left_out(request, operation, step, arguments, ask, context))
                defaulted |= set(records.apply_defaults(declared, step, arguments, defaults))
                missing = _missing_argument(step, arguments)
            if missing:
                lacking = missing_names(declared, {"call": step.get("call"), "arguments": arguments})
                if (operation.get("repeat") and len(fills) > 1) or not lacking or not askable or (required_fields and not set(lacking) & required_fields and not operation.get("question")):
                    return {"direct": False, "why": f"step {step.get('call', '')} is missing {missing}", "candidate": name}
                proposed = [{"call": s.get("call"), "from": s.get("from", "request"),
                             "arguments": dict(calls_by_step.get(str(s.get("call", "")), [{}])[0]) if str(s.get("from", "request")) == "request" else {}}
                            for s in (operation.get("steps") or ())]
                flat = records.flat_arguments(proposed, [str(f["name"]) for f in records.fields_of(declared)])
                question, found, extra = question_for(declared, request, lacking, flat, ask, elicit)
                model_calls += extra
                for step_row in proposed:
                    for key, value in found.items():
                        if key in (declared_step_args(declared, step_row["call"]) or ()):
                            step_row["arguments"][key] = value
                still = [n for n in lacking if n not in found]
                if not still:
                    calls_by_step = {str(r["call"]): [dict(r["arguments"])] for r in proposed if r["from"] == "request"}
                    inferred |= set(found)
                    break
                if elicit is not None and conversation.strip() and question == label_question(declared, still):
                    # Nothing could word the question although the conversation is known: the message likely changes something said earlier, which the normal path can read.
                    return {"direct": False, "why": f"step {step.get('call', '')} is missing {missing}, with no question worth asking", "candidate": name}
                return asking_result(declared, request, proposed, still, question, sorted(inferred), model_calls)

    if uncertain and conversation.strip():      # a bare value is unclear alone; beside the question it answers it may not be
        model_calls += 1
        uncertain = not answers_what_was_asked(request, operation, conversation, ask)
    if uncertain:       # sure enough to ask what is missing, not to run: nothing was missing
        return {"direct": False, "why": f"confirmation confidence too low ({decision['confidence']})", "candidate": name, "confidence": decision["confidence"], "unsure": True}
    done: List[Dict[str, Any]] = []
    all_steps = list(operation.get("steps") or ())
    writers = set(records.write_calls(declared))
    if approve == "always" and not writers and all_steps:
        writers = {str(all_steps[-1].get("call", ""))}
    gated = bool(writers) and (approve == "always" or (approve == "writes" and not operation.get("read_only")))
    used: Dict[str, int] = {}
    for index, step in enumerate(all_steps):
        call_name = str(step.get("call", ""))
        if str(step.get("from", "request")) == "results":
            problem, unsure = "", False
            try:
                fills = _fill_from_results(request, operation, step, done, ask, context)
            except Exception as error:  # noqa: BLE001
                fills, problem, unsure = [], f" ({type(error).__name__}: {str(error)[:120]})", isinstance(error, UnsureOfArguments)
            model_calls += 1
            if not fills:
                changed = [entry for entry in done if entry["call"] in writers]
                if changed:
                    return unfinished_result(name, declared, request, done, None, changed, False, model_calls)
                return {"direct": False, "why": f"step {call_name} could not be filled from results{problem}", "done": done, "candidate": name, **({"unsure": True} if unsure else {})}
            for fill in fills:
                inferred |= set(fill.get("inferred") or (fill.get("arguments") or {}))
            if not operation.get("repeat"):
                fills = fills[:1]
        else:
            provided = calls_by_step.get(call_name, [])
            occurrence = used[call_name] = used.get(call_name, -1) + 1
            if provided and not operation.get("repeat") and len(provided) > 1:
                provided = [provided[min(occurrence, len(provided) - 1)]]
            fills = [{"call": call_name, "arguments": arguments} for arguments in provided] or ([{"call": call_name, "arguments": {}}] if not step.get("arguments") else [])
            if not operation.get("repeat"):
                fills = fills[:1]
        for fill in fills:
            arguments = dict(fill.get("arguments") or {})
            missing = _missing_argument(step, arguments)
            if missing:
                return {"direct": False, "why": f"step {call_name} is missing {missing}", "done": done}
        if gated and call_name in writers:
            held = [{"call": call_name, "from": step.get("from", "request"), "arguments": dict(fill.get("arguments") or {})} for fill in fills]
            for later in all_steps[index + 1:]:
                later_calls = calls_by_step.get(str(later.get("call", "")), [])
                held += [{"call": later.get("call"), "from": later.get("from", "request"), "arguments": dict(a)} for a in later_calls] or [{"call": later.get("call"), "from": later.get("from", "request"), "arguments": {}}]
            return held_result(declared, request, done, held, None, [], model_calls, show, sorted(inferred), sorted(defaulted))
        for fill in fills:
            arguments = dict(fill.get("arguments") or {})
            try:
                result = run_step(call_name, arguments)
            except Exception as error:  # noqa: BLE001 -- a step that raises stops the direct path honestly
                result = {"ok": False, "unknown": True, "text": f"it raised: {error}"}
            entry = {"call": call_name, "arguments": arguments, "ok": bool((result or {}).get("ok")), "text": str((result or {}).get("text", "")), "data": (result or {}).get("data")}
            if not entry["ok"]:
                changed = [step for step in done if step["call"] in writers]
                unknown = call_name in writers and bool((result or {}).get("unknown"))
                if changed or unknown:
                    return unfinished_result(name, declared, request, done, entry, changed, unknown, model_calls)
                return {"direct": False, "why": f"step {call_name} did not succeed: {entry['text']}", "done": [*done, entry]}
            done.append(entry)

    reply, extra = compose_reply(operation, request, done, ask, show, plain, unfit, decision["narrow"], conversation)
    model_calls += extra
    arguments = _sources(declared, done, sorted(inferred), defaulted=sorted(defaulted))
    out = {"direct": True, "state": "done", "operation": name, "steps": done, "reply": reply, "model_calls": model_calls, "declared": declared, "request": request,
           "arguments": arguments, "reply_mode": reply_mode_of(operation, decision["narrow"])}
    out["record"] = records.operation_record(out, capture)
    return out


def unfinished_result(name: str, declared: Mapping[str, Any], request: str, done: Sequence[Mapping[str, Any]], stopped_at: Optional[Mapping[str, Any]],
                      changed: Sequence[Mapping[str, Any]], unknown: bool, model_calls: int) -> Dict[str, Any]:
    """The end of an operation that changed something, or may have, and could not be finished. It is never handed to the normal path, which would make the change a second time.
    ``stopped_at`` is the step that ended it, None when the next step could not be filled; ``unknown`` says that nobody knows whether that step happened."""
    said = [f"This was done: {'; '.join(str(step['text']) for step in changed)}"] if changed else []
    if unknown:
        said.append("I sent the change, but got no answer, so I don't know whether it was made. I haven't sent it again. Please check it first, then tell me if it still has to be done.")
    else:
        said.append("The rest wasn't done" + (f": {stopped_at['text']}" if stopped_at and stopped_at["text"] else ".") + " Tell me if I should continue.")
    return {"direct": True, "state": "unfinished", "unknown": unknown, "operation": name, "steps": [*done, *([stopped_at] if stopped_at else [])], "reply": "\n\n".join(said),
            "model_calls": model_calls, "declared": declared, "request": request, "arguments": []}


def declared_step_args(declared: Mapping[str, Any], call: Any) -> Mapping[str, Any]:
    return next((step.get("arguments") for step in declared.get("steps", ()) if step.get("call") == call), None) or {}


def learned_example(request: str, operation: str) -> Dict[str, str]:
    """A labeled example a consumer may add to its own store: the direct path carried ``request`` out as
    ``operation`` and nothing corrected it, or the normal path ended up making exactly that operation's calls.
    Tiny on purpose: the consumer owns the store and decides scope (global, per person, and so on)."""
    return {"operation": operation, "example": request}


def unlearned(request: str, operation: str) -> Dict[str, Any]:
    """The same shape as ``learned_example``, marked for removal: a person's correction after a direct turn."""
    return {"operation": operation, "example": request, "remove": True}
