"""The hub's answer check after a session: did the final answer do what the person's own words asked, about the subject they named?

Role: the code check (``code_check``) reads files; a run whose result is an answer (a finding, an opinion, an explanation) writes none, so a session could end "met" with an answer
about something else (material a helper picked up that was about another subject). After the session reports, one short call on the fast tier is given ONLY the person's original input,
verbatim (the first message of the session, never a restated goal), and the final answer, and returns a small verdict: the asked parts of the input, each met or unmet with a short
reason, whether the answer is about the subject the input named, whether it invents a different task, and an overall pass that this module computes from those (a model's own "pass"
is never trusted). On a fail the same session is resumed with a steer built from the original input and the unmet parts (``steer_message``), which tells it to do the missing
work, not to restate an answer, through the resume path of the runner that called (its resume limit and ceilings apply; ``run_round`` is given them as ``allowed``); rounds that
get no closer stop (``STALL_ROUNDS``). An answer that still fails when the rounds stop is not a met goal (``settle``). A check that cannot run or cannot be read is no opinion:
the answer stands.
The tier comes from the ``answer_check`` role of the role table; no model is named here. Standard library and the stop rule only; the model call is injected (``ask``) or built from the hub's
Claude CLI provider on first use."""
from __future__ import annotations

import json
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from hubofhubs.intelligence.critical_thinking.goal_completion import stop_rule

ROLE = "answer_check"
FALLBACK_TIER = "fast"
INPUT_LIMIT = 4000
ANSWER_LIMIT = 7000
HOLDS_LIMIT = 6000

SYSTEM = ("You check whether an answer does what a person asked. You are given the person's request, word for word, and the answer that was given. Judge the answer against the request "
          "only, and what holds for the work already where that is given, never against anything else. Reply with JSON only, no other text, no em dashes.")

PROMPT = """REQUEST (the person's own words, the only reference):
<<<
{request}
>>>

ANSWER:
<<<
{answer}
>>>

{holds}{apart}Do this:
1. Split the request into the parts it asks for, each a short phrase (for example "use a helper", "find something about X", "give your own opinion on what it finds"). Keep them in the order asked. A request that asks one thing has one part.
2. For each part say whether the answer itself does it. A part is met only when the answer contains the doing (the finding, the opinion, the explanation), not a promise, a plan or a list of questions for the person. A part that asks the answer to find something is met when the answer gives it, or says plainly and specifically what was looked at and that nothing relevant was found; a vague or invented finding is unmet. A part that rests on something the request takes for granted (a step, a task, a fault, an overrun) is met when the answer says specifically that it is not so and what is there instead, and so are the parts that follow from it (its cause, its fix, who does it): never ask an answer for what does not exist. A part about HOW the work was done (use a helper, search the web, read a file) cannot be seen in the answer: count it met unless the answer says it was not done, and judge only the parts that ask for something in the answer itself.
   Set "only_they_can" to true for an unmet part when the answer says that something only the person can give or allow stood in its way (a command or a permission that was refused, a login, a device, a fact only they know).
3. Name the subject the request is about, in a few words ("subject"). Say whether the answer is about that subject ("about_subject"): an answer built on material about something else, or that spends its length on another topic, is not.
4. Say whether the answer invents a different task than the one asked, such as decisions, plans or changes for another project that nobody asked about ("invents_task").

Reply with exactly this JSON shape:
{{"parts": [{{"part": "...", "met": true, "reason": "one short sentence", "only_they_can": false}}], "subject": "...", "about_subject": true, "invents_task": false}}"""

HOLDS = """WHAT HOLDS FOR THIS WORK ALREADY (settled earlier by the people it is for):
<<<
{holds}
>>>
Where the request only suggests or leaves open something that goes against this ("something like X would do it, I suppose"), that is no part of its own: an answer that keeps to what holds has done it. Where the request plainly asks for the departure, the request wins. Take nothing from here that the request does not ask for.

"""

STEER = ("The request was: {request}\n"
         "{misses}"
         "Do what is still missing now, in this session: carry out the work itself (run the commands, make the changes, check the result), never only a description or a plan "
         "of it. Then give your own answer to those words: what you did and what you saw. If the material you found is about something else, say so and look again. "
         "If something outside your reach stops you (a refused command, a missing permission, credential or device), name exactly what it is and what the person must do, "
         "and do not repeat what was already tried.")
#: Resumed rounds in a row whose answer fell short by as much as before: the hub's one definition of a stall (Goal Completion's stop rule), so another round would repeat
#: them, and the run ends not met with the reason said.
STALL_ROUNDS = stop_rule.STALL_ROUNDS
#: The stop codes under which the answer still fails when no further round is started: the run ends NOT met (``settle``). A check that gave no opinion leaves the run as it was.
GAVE_UP = ("resume_cap", "needs_human", "ceiling_reached", "answer_stalled", "round_failed", "cancelled")


def clip(text: str, limit: int) -> str:
    """``text`` kept to ``limit`` characters, the middle left out when it is longer (the start and the end of an answer carry what it says)."""
    text = str(text or "").strip()
    if len(text) <= limit:
        return text
    half = limit // 2
    return text[:half] + "\n[...]\n" + text[-half:]


def as_flag(value: Any, default: bool) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in ("true", "yes", "1")
    return default


def parse_verdict(raw: Any) -> Optional[Dict[str, Any]]:
    """The verdict in a model's reply: ``{parts: [{part, met, reason}], subject, about_subject, invents_task, passed}``; None when the reply holds no readable parts.
    ``passed`` is computed here: every part met, the answer about the subject, no invented task."""
    text = str(raw or "")
    try:
        data = json.loads(text[text.index("{"):text.rindex("}") + 1])
    except (ValueError, TypeError):
        return None
    if not isinstance(data, Mapping):
        return None
    parts: List[Dict[str, Any]] = []
    for item in data.get("parts") or []:
        if isinstance(item, Mapping) and str(item.get("part") or "").strip():
            parts.append({"part": str(item["part"]).strip(), "met": as_flag(item.get("met"), True) or as_flag(item.get("apart"), False), "reason": str(item.get("reason") or "").strip(),
                          "only_they_can": as_flag(item.get("only_they_can"), False)})
    if not parts:
        return None
    about = as_flag(data.get("about_subject"), True)
    invents = as_flag(data.get("invents_task"), False)
    return {"parts": parts, "subject": str(data.get("subject") or "").strip(), "about_subject": about, "invents_task": invents,
            "passed": all(p["met"] for p in parts) and about and not invents}


def without_memory_block(answer: str) -> str:
    """``answer`` without the notes for a later run that a worker may be asked to end with: nobody reads them as the answer, so a limit on its length
    or form does not cover them."""
    at = answer.rfind("\n=== FUTURE CONTEXT")
    return answer[:at].rstrip() if at >= 0 else answer


def judge(original_input: str, answer: str, ask: Callable[[str, str], str], apart: str = "", holds: str = "") -> Optional[Dict[str, Any]]:
    """One call: the verdict on ``answer`` against ``original_input`` (see ``parse_verdict``), or None when there is nothing to judge or the call or its reply failed.
    ``ask(system, prompt)`` returns the reply text. ``apart`` says which parts are seen to beside the session, so that they are not asked of it; ``holds``, what the person settled earlier for this work."""
    answer = without_memory_block(str(answer or ""))
    if not str(original_input or "").strip() or not answer.strip():
        return None
    try:
        reply = ask(SYSTEM, PROMPT.format(request=clip(original_input, INPUT_LIMIT), answer=clip(answer, ANSWER_LIMIT), holds=HOLDS.format(holds=clip(holds, HOLDS_LIMIT)) if holds else "", apart=f"SEEN TO APART FROM THE ANSWER:\n{apart}\nWhere a rule bears on what was to be made now, make two parts of it: \"what was made now follows it\", judged like any other part, and \"it holds for later\". Only the second is seen to in this way: give it \"apart\": true.\n\n" if apart else ""))
    except Exception:  # noqa: BLE001 -- a failed call is no opinion
        return None
    return parse_verdict(reply)


def unmet_parts(verdict: Mapping[str, Any]) -> List[str]:
    return [str(p["part"]) for p in verdict.get("parts") or [] if not p.get("met")]


def steer_message(original_input: str, verdict: Mapping[str, Any]) -> str:
    """The resumed turn's message: the request in the person's own words, and what the answer did not do."""
    lines = []
    for part in verdict.get("parts") or []:
        if not part.get("met"):
            lines.append(f"Not there yet: {part['part']}" + (f" ({part['reason'].rstrip('.')})" if part.get("reason") else "") + ".")
    subject = str(verdict.get("subject") or "").strip()
    if not verdict.get("about_subject", True):
        lines.append("Your answer was not about " + (subject if subject else "the subject the request named") + ".")
    if verdict.get("invents_task"):
        lines.append("Your answer took on a task the request did not ask for.")
    return STEER.format(request=str(original_input).strip(), misses=("\n".join(lines) + "\n") if lines else "")


def resume_reason(verdict: Mapping[str, Any]) -> str:
    """The plain reason a person reads on the line that says the session is resumed."""
    unmet = unmet_parts(verdict)
    if unmet:
        return "still missing: " + "; ".join(unmet[:2])
    if not verdict.get("about_subject", True):
        return "the answer was about something other than what you asked"
    return "the answer took on a task you did not ask for"


def only_theirs(verdict: Mapping[str, Any]) -> bool:
    """Whether all that is missing waits for something only the person can give or allow."""
    unmet = [part for part in verdict.get("parts") or [] if not part.get("met")]
    return bool(unmet) and all(part.get("only_they_can") for part in unmet) and bool(verdict.get("about_subject", True)) and not verdict.get("invents_task")


def shortfall(verdict: Mapping[str, Any]) -> int:
    """How far an answer falls short: its unmet parts, plus one when it is about another subject and one when it invents a task."""
    return len(unmet_parts(verdict)) + (0 if verdict.get("about_subject", True) else 1) + (1 if verdict.get("invents_task") else 0)


def settle(result: Any, record: Mapping[str, Any]) -> Any:
    """The run's outcome after the answer check: an answer that still fails the check when no further round is started is NOT a met goal, whatever the session said of itself.
    ``met`` is set false, ``error`` names what is still missing and ``end_reason`` is ``unmet_stopped:<code>`` (the closing names it, and an outer keep-going loop does not
    start the same rounds again); a stop by the person is ``cancelled``. A check that gave no opinion (no model, no readable verdict) leaves the run as it was."""
    code = str(record.get("stopped") or "")
    final = record.get("final")
    if code not in GAVE_UP or not isinstance(final, Mapping) or final.get("passed"):
        return result
    result.met = False
    if code == "cancelled":
        result.cancelled = True
        return result
    result.error = resume_reason(final)
    result.end_reason = f"unmet_stopped:{code}"
    return result


def answer_ask(model_of: Callable[[str], Optional[str]], requested: str = "", tier_of: Optional[Callable[..., str]] = None,
               claude_path: str = "claude") -> Optional[Callable[[str, str], str]]:
    """The model call of the check on the ``answer_check`` role's tier (the fast tier when the table has no row for it), through the hub's Claude CLI provider; None when no model is
    chosen for the tier. ``model_of(tier)`` gives the model of a tier."""
    if tier_of is None:
        from hubofhubs.world.model_plumbing.model_tier_chooser import role_tiers
        tier_of = role_tiers.tier_for
    try:
        tier = tier_of(ROLE, requested)
    except (KeyError, ValueError):
        tier = FALLBACK_TIER
    model = model_of(tier)
    if not model:
        return None
    from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
    engine = ClaudeCliProvider(claude_path=claude_path)      # the program the run itself uses
    return lambda system, prompt: engine.answer([{"role": "user", "content": prompt}], model=model, system=system)


def run_round(original_input: str, answer: str, ask: Optional[Callable[[str, str], str]], resume: Callable[[str], Any], *, allowed: Callable[[], str] = lambda: "",
          emit: Optional[Callable[[str, str, Mapping[str, Any]], None]] = None, apart: str = "", holds: str = "") -> Dict[str, Any]:
    """The answer check's rounds. Judges ``answer`` against ``original_input``; on a fail asks ``allowed()`` (an empty string: the runner's resume limit and ceilings allow another
    resume, else the reason it does not) and, when allowed, calls ``resume(steer)``, which resumes the session to do what is missing and returns the new answer text (None when it
    failed), and judges that again. ``emit(phase, text, data)`` tells a watcher. Returns the record: ``verdict`` (the first), ``resumed``, ``skipped`` (why no further resume),
    ``stopped`` (the stop code while the answer still fails, see ``GAVE_UP``), ``after`` (the latest verdict after a resume), ``final`` (the verdict of the answer kept, None when the
    check gave no opinion on it) and ``answer`` (the answer to keep: the latest resumed one when it came back, else the first). ``settle`` turns the record into the run's outcome."""
    record: Dict[str, Any] = {"input": original_input, "verdict": None, "resumed": False, "skipped": "", "stopped": "", "after": None, "final": None, "answer": answer}
    if ask is None:
        record["skipped"] = "no model for the check"
        return record
    verdict = judge(original_input, answer, ask, apart, holds)
    record["verdict"] = record["final"] = verdict
    if verdict is None:
        record["skipped"] = "the check gave no readable verdict"
        return record
    if emit is not None:
        emit("answer_check", "answer check: " + ("passed" if verdict["passed"] else resume_reason(verdict)), {"verdict": verdict})
    if verdict["passed"]:
        return record

    def stop(code: str, text: str) -> Dict[str, Any]:
        record["skipped"] = record["stopped"] = code
        if emit is not None:
            emit("hub_stop", text, {"reason": code})
        return record

    # While the answer still fails, the check goes round again: until it passes, the runner's limits say no (``allowed``: the resume cap, the ceilings, a cancel), a round cannot
    # be run, or ``STALL_ROUNDS`` rounds in a row got no closer. The reason it stopped is said, never left to a silence, and ``settle`` makes the run not met.
    no_gain = 0
    while True:
        reason = allowed()
        if reason:
            return stop(reason, "Critical Thinking: the answer still does not do what was asked, and no further round was started.")
        if emit is not None:
            emit("hub_resume", "Critical Thinking: the answer did not do what was asked; the session is resumed to do what is missing.", {"reason": resume_reason(verdict)})
        record["resumed"] = True
        new = resume(steer_message(original_input, verdict))
        if not (new and str(new).strip()):
            return stop("round_failed", "Critical Thinking: a further round could not be run, so the answer stands as it is.")
        record["answer"] = str(new)
        after = judge(original_input, str(new), ask, apart, holds)
        record["after"] = record["final"] = after
        if after is None:
            return record
        if emit is not None:
            emit("answer_check", "answer check after the resume: " + ("passed" if after["passed"] else resume_reason(after)), {"verdict": after})
        if after["passed"]:
            return record
        no_gain = no_gain + 1 if shortfall(after) >= shortfall(verdict) else 0
        verdict = after
        if only_theirs(after):      # it tried once more and met the same wall: a further round would too
            return stop("needs_human", "Critical Thinking: what is missing waits for the person.")
        if no_gain >= STALL_ROUNDS:
            return stop("answer_stalled", "Critical Thinking: the last rounds got no closer to what was asked, so another would repeat them.")


__all__ = ["GAVE_UP", "ROLE", "STALL_ROUNDS", "answer_ask", "judge", "parse_verdict", "resume_reason", "run_round", "settle", "shortfall", "steer_message", "unmet_parts"]
