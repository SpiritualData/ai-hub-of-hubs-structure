"""Judgment Calls: decides, for one person, what to do with a risk signal (or with a flow that ran out of budget or authority): proceed, ask
or decline. It also owns the **ask timing**: whether the ask blocks (``sync``) or waits (``async``), whether it is batched with other asks,
and what may continue meanwhile. The decision may be to a human, another agent or a delegate (``to``). A person's own policy comes from
their Representative's ``authority["ask"]``; a threshold may be set for one risk class (``proceed_up_to:sending``), which replaces the general one for that class; the default policy proceeds on none and low, asks on medium and high, and declines nothing.
A risk report (a list of signals, most important first, each with a ``risk_class``) is worked down in order: a class in ``context["handled"]`` is skipped and the first decision that is not proceed is returned.
Standard library plus the hub and ``esoi``."""
import dataclasses
from typing import Any, Dict, List, Mapping, Optional

from esoi import implementation

from hubofhubs.intelligence.nervous_system.signals import HIGH, LOW, MEDIUM, NONE, RANK

PROCEED, ASK, DECLINE = "proceed", "ask", "decline"
DEFAULT_POLICY = {"proceed_up_to": LOW, "decline_from": None, "ask_to": "human"}


def severity_of(signal: Mapping[str, Any]) -> str:
    found = str(signal.get("severity") or "")
    if found in RANK:
        return found
    return MEDIUM      # a signal that names no severity is an unchecked step, and an unchecked step is not a safe one


def signals_of(signal: Any) -> Optional[List[Mapping[str, Any]]]:
    """The signals of a report (a ``RiskReport`` or a list or tuple of signals, each a mapping or a ``RiskSignal``) as mappings, most important first; None for one signal."""
    found = getattr(signal, "signals", signal)
    if dataclasses.is_dataclass(found) and not isinstance(found, type):
        return [dataclasses.asdict(found)]      # one RiskSignal
    if isinstance(found, Mapping) or not isinstance(found, (list, tuple)):
        return None
    return [dict(item) if isinstance(item, Mapping) else dataclasses.asdict(item) for item in found]


def work_down(decide: Any, signals: List[Mapping[str, Any]], person: str, context: Optional[Mapping[str, Any]]) -> Mapping[str, Any]:
    """Decides on each signal in order, skipping any whose ``risk_class`` is in ``context["handled"]``; the first decision that is not proceed is the answer (so is the
    first proceed when all proceed, and a proceed with severity none when nothing is left). The answer carries ``risk_class`` and ``handled`` (the classes already
    handled plus this one), which the caller keeps once the person has answered."""
    done = [str(name) for name in ((context or {}).get("handled") or ())]
    first = None
    for item in signals:
        name = str(item.get("risk_class") or "")
        if name and name in done:
            continue
        found = dict(decide(item, person, context), risk_class=name, handled=done + ([name] if name else []))
        if found["decision"] != PROCEED:
            return found
        first = first or found
    return first or {"decision": PROCEED, "to": "", "timing": {}, "reason": "", "severity": NONE, "risk_class": "", "handled": done}


def timing(severity: str) -> Dict[str, Any]:
    """A medium risk waits and is batched with other asks while safe work continues; a high one blocks, alone."""
    if severity == HIGH:
        return {"mode": "sync", "batch": False, "continue": []}
    return {"mode": "async", "batch": True, "continue": ["pieces that do not depend on the answer"]}


@implementation("decide-when-to-ask-a-person", "severity_policy")
class SeverityPolicy:
    """Proceeds up to the person's own severity, declines from the severity they set (when they set one) and asks in between, to whom they
    named, with the timing the severity calls for. A flow that stopped for budget or authority is always asked about."""
    REQUIRES = ()     # policies are a constructor argument

    def __init__(self, policies: Optional[Mapping[str, Mapping[str, Any]]] = None):
        self.policies = dict(policies or {})

    def decide(self, signal: Any, person: str = "", context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        if isinstance(signal, Mapping) and isinstance(signal.get("finished"), Mapping):      # a finished piece of work: does its output need a person (finished_output.py)
            from hubofhubs.consciousness.judgment_calls.finished_output import judge_finished
            return judge_finished(signal["finished"], context, self.decide, person)
        report = signals_of(signal)
        if report is not None:      # a risk report: work down it, most important first
            return work_down(self.decide, report, person, context)
        policy = {**DEFAULT_POLICY, **dict(self.policies.get(person) or {})}
        for base in ("proceed_up_to", "decline_from"):      # a threshold the person set for one risk class (``proceed_up_to:sending``) outranks their general one
            if policy.get(f"{base}:{signal.get('risk_class')}"):
                policy[base] = policy[f"{base}:{signal.get('risk_class')}"]
        reason = str(signal.get("reason") or "")
        stopped = str((context or {}).get("stopped") or "")
        severity = MEDIUM if stopped and RANK[severity_of(signal)] < RANK[MEDIUM] else severity_of(signal)
        if (context or {}).get("needs_person"):        # structure a person wrote, reviewed or owns, what an experiment holds fixed, anything irreversible: a proposal, whatever the severity
            return {"decision": ASK, "to": policy["ask_to"], "timing": timing(severity), "reason": reason or str(context.get("why") or ""), "severity": severity}
        if (context or {}).get("ai_owned") and not stopped:      # structure the AI made and nobody reviewed: the AI applies it, and the change is recorded
            return {"decision": PROCEED, "to": "", "timing": {}, "reason": reason, "severity": severity}
        if stopped:
            reason = reason or f"the request ran out of {stopped}"
        if policy["decline_from"] and RANK[severity] >= RANK[policy["decline_from"]]:
            return {"decision": DECLINE, "to": "", "timing": {}, "reason": reason, "severity": severity}
        if not stopped and RANK[severity] <= RANK[policy["proceed_up_to"]]:
            return {"decision": PROCEED, "to": "", "timing": {}, "reason": reason, "severity": severity}
        return {"decision": ASK, "to": policy["ask_to"], "timing": timing(severity), "reason": reason, "severity": severity}


@implementation("decide-when-to-ask-a-person", "ask_every_time")
class AskEveryTime:
    """Asks about every step that carries any risk, blocking, whoever the person is: the fixed rule the per-person policy has to beat."""
    REQUIRES = ()     # nothing

    def decide(self, signal: Any, person: str = "", context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        if isinstance(signal, Mapping) and isinstance(signal.get("finished"), Mapping):      # the fixed rule: any finished output is put to the person
            return {"decision": ASK, "to": "human", "timing": timing(HIGH), "reason": "every finished output is put to a person", "severity": HIGH, "question": "", "person_needed": True}
        report = signals_of(signal)
        if report is not None:
            return work_down(self.decide, report, person, context)
        severity = severity_of(signal)
        if severity == NONE and not (context or {}).get("stopped"):
            return {"decision": PROCEED, "to": "", "timing": {}, "reason": "", "severity": severity}
        return {"decision": ASK, "to": "human", "timing": timing(HIGH), "reason": str(signal.get("reason") or ""), "severity": severity}
