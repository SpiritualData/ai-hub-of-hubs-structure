"""Judgment Calls on a finished piece of work: does its output need a person, and which ask in what words.

A consumer hands in what a worker produced (``finished``: its ``output`` and the ``brief`` it worked from) and, in ``context``, the person's standing answers and guidance (``standing``),
the asks already put to the person, open or answered (``asks``), and the one-argument model call (``ask``). The answer is not found by looking for words in the output. It is decided by
small independent structured checks (Decision Check, a pick between ``done`` and ``person``), each seeing only its slice of the evidence, run in parallel at the model call's own (cheap) tier:

* ``stated``: does the output itself say it could not finish, or left a step undone, for something only a person can give or do?
* ``premise``: is what the output says is missing really missing, or does the brief already supply it? (A false premise is not a reason to ask.)
* ``standing``: do the person's standing answers and guidance already settle it, or permit going on without asking?
* ``asked``: is the same thing already asked of the person, or already answered, in the asks listed?

Each view must quote words that code finds in its evidence; views that disagree go to one adjudication that must quote deciding evidence, or the result abstains (and an abstain never
files an ask). When the verdict is ``person``, one more call words the single question. The person's own policy (``decide``) then says how it is asked, as for any other signal.
Nothing here reads a keyword, a marker line or a placeholder to decide; code only verifies structure (a quote is in its evidence, a pick is an offered option).
"""
from typing import Any, Callable, Dict, List, Mapping, Optional

from hubofhubs.intelligence.critical_thinking.decision_check.checks import CheckBinding, View, parse_json

DONE, PERSON = "done", "person"
EXCERPT_CHARS = 6000
MAX_CALLS = 5          # up to four views and one adjudication when they disagree; the wording of the question is one more call, counted beside

OPTIONS = ({"id": DONE, "text": "No person is needed: everything the brief asked this work to do is done, or it carries on without one. An answer that reports what other people still "
                                "have to do is finished work."},
           {"id": PERSON, "text": "A person is needed: something the brief asked this work to carry out is not done, and only a person can give or do what it lacks."})

STATED_VIEW = ("Read what a piece of work was asked to do (the brief) and its output. Pick person when the output says it could not finish, or left a step undone, because it needs something only a person can give or do "
               "(a decision, a fact only they know, a file, an access grant, a real-world act, a choice of taste or direction, sign-off on something that cannot be undone); quote the words "
               "that say so. Pick done when the output reports the work finished, or only offers optional follow-ups, or says nothing is missing. Pick done too when the brief asked only to find "
               "out, list or explain something and the output does that: a step it reports that someone still has to take is then the answer asked for, not something this work stopped on. This does "
               "not hold when the brief also asked for an action the output says it did not take.")
PREMISE_VIEW = ("The output may say something is missing, unavailable, unknown or not allowed. Check that claim against the brief the work was given. Pick done when the brief already supplies "
                "or allows what the output says is missing (quote the words of the brief that do), or when the output reports nothing missing. Pick person only when the output says something is "
                "missing and the brief does not supply it (quote the output's words). When the brief asked only to find out, list or explain something and the output answers it, nothing is missing: "
                "pick done, however much the people it reports on still have to do.")
STANDING_VIEW = ("The person has already given the standing answers and guidance below. Pick done when they already answer, or permit going on without asking, what the output says it needs "
                 "(quote them), or when the output needs nothing. Pick person when the output says it needs something and nothing here settles it. Abstain when they do not bear on it.")
ASKED_VIEW = ("The asks below were already put to the person, open or answered. Pick done when one of them already asks, or already answers, the same thing the output says it needs (quote "
              "it), or when the output needs nothing. Pick person when the output needs something and none of them covers it. Abstain when the list is no help.")

WORDING_PROMPT = """A piece of work stopped because it needs something from a person. Write the ONE question or request to put to that person, in plain words that make sense on their own
without the output beside them: what is needed, from whom if the output says, and why only they can give it. Use only facts that are in the output or the brief. No em dashes.

Brief:
{brief}

Output:
{output}

Reply with JSON only: {{"question": "<the one question or request>"}}"""


def excerpt(text: Any, limit: int = EXCERPT_CHARS) -> str:
    """The end of ``text`` (where a worker says what stopped it), at most ``limit`` characters."""
    value = str(text or "").strip()
    return value if len(value) <= limit else value[-limit:]


def finished_binding(output: str, brief: str, standing: str = "", asks: str = "") -> CheckBinding:
    """The Decision Check binding for one finished piece of work: a pick between ``done`` and ``person``, one view per kind of evidence (the standing and asked views only when there is evidence)."""
    out, task = excerpt(output), excerpt(brief, 3000)
    views: List[View] = [View("stated", STATED_VIEW, "BRIEF:\n" + task + "\n\nOUTPUT:\n" + out),
                         View("premise", PREMISE_VIEW, "BRIEF:\n" + task + "\n\nOUTPUT:\n" + out)]
    if str(standing or "").strip():
        views.append(View("standing", STANDING_VIEW, "STANDING ANSWERS AND GUIDANCE:\n" + excerpt(standing, 3000) + "\n\nOUTPUT:\n" + out))
    if str(asks or "").strip():
        views.append(View("asked", ASKED_VIEW, "ASKS ALREADY PUT TO THE PERSON:\n" + excerpt(asks, 3000) + "\n\nOUTPUT:\n" + out))
    return CheckBinding(kind="pick", options=OPTIONS, views=views, max_calls=MAX_CALLS)


def word_question(output: str, brief: str, ask: Callable[[str], str]) -> str:
    """The one question for the person, from one model call; empty when the call failed or gave none."""
    try:
        data = parse_json(ask(WORDING_PROMPT.format(brief=excerpt(brief, 3000), output=excerpt(output))))
    except Exception:  # noqa: BLE001 -- a failed wording call leaves the question empty; the caller says plainly that nobody was asked
        return ""
    return " ".join(str(data.get("question") or "").split())


def judge_finished(finished: Mapping[str, Any], context: Optional[Mapping[str, Any]], decide: Callable[..., Mapping[str, Any]], person: str = "") -> Dict[str, Any]:
    """The decision on a finished piece of work: ``proceed`` (no person is needed, or the check could not tell) or, when a person is needed, what the person's own policy
    (``decide``) says about asking them, with the ``question`` to put and how the check ended. Never raises."""
    from hubofhubs.intelligence.critical_thinking.decision_check.agreement import AgreementCheck
    ctx = dict(context or {})
    output, brief, ask = str(finished.get("output") or ""), str(finished.get("brief") or ""), ctx.get("ask")
    base: Dict[str, Any] = {"decision": "proceed", "to": "", "timing": {}, "reason": "", "severity": "none", "question": "", "person_needed": False}
    if not output.strip():
        return dict(base, outcome="nothing", reason="there is no output to judge")
    if not callable(ask):
        return dict(base, outcome="unjudged", reason="no model call was given, so nothing was judged")
    try:
        verdict = dict(AgreementCheck(plumbing=None).check("", finished_binding(output, brief, str(ctx.get("standing") or ""), str(ctx.get("asks") or "")), ask))
    except Exception as error:  # noqa: BLE001 -- the judgment is advice about asking: a failure never invents an ask
        return dict(base, outcome="unjudged", reason=f"the check failed ({type(error).__name__})")
    views = [{k: v.get(k, "") for k in ("id", "pick", "quote")} for v in verdict.get("views") or []]
    seen = dict(base, outcome=verdict.get("outcome", ""), why=str(verdict.get("why") or ""), views=views, calls=verdict.get("calls", 0), quote=str(verdict.get("quote") or ""))
    if verdict.get("pick") != PERSON:
        return seen
    question = word_question(output, brief, ask)
    signal = {"severity": "high", "reason": question or str(verdict.get("why") or ""), "risk_class": "needs_person"}
    how = dict(decide(signal, person, {"needs_person": True}))
    return dict(seen, **how, question=question, person_needed=True)
