"""The ranked risk report: an arm of the nervous-system seat that runs the consent gate as the fast reflex, then ranks what it found.

The gate decides by rule, with no model call, whether the step is risky (``flag``), unsure or clear. This arm reuses the gate's class detection (``classes_named``
and ``ConsentRules``) and emits one ``RiskSignal`` per risk class the step names, each with the class's default severity from the prior. The result is a ``RiskReport``,
ordered most important first: highest severity on top, then the larger weight. A weight is the person's own when they have one (their weights replace the prior class by
class) and the prior's otherwise. A class in ``handled`` was already dealt with in this run and is left out. An unsure step that names no class stays one medium signal, never
none; a clear step is an empty report (severity none). It never raises, and it never routes.

Two classes do not come from the words of the step. ``cumulative_load`` is many small steps adding up: it is read from ``evidence["actions"]`` (the tool calls so far) with
``step_watch.step_findings`` (a command run again and again unchanged, sub-agent calls past ``evidence["agent_budget"]``), never counted again here. ``inaction_cost`` is waiting work that
fails if it waits: ``evidence["waiting"]`` lists items with the ``deadline`` (and optional ``overdue``) they carry and ``evidence["now"]`` is the time; the severity comes only from those fields,
and an item with neither adds nothing. The inaction signal is a drive that feeds Prioritization (an item's ``risk_severity``), not an action of this part. Both are ranked like any class.

The prior is ``risk_prior.csv`` beside this file (columns ``risk_class,default_severity,prior_weight,why,source_url,source_date``). When the file is absent or unreadable
the prior falls back to the gate's class names, every class high with equal weight. Standard library plus the hub and ``esoi``."""
import csv
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Collection, Dict, List, Mapping, Optional, Tuple

from esoi import implementation

from hubofhubs.intelligence.nervous_system.consent_gate import CLEAR, FLAG, UNSURE, ConsentRules, classes_named, judge, parse_digest
from hubofhubs.intelligence.nervous_system.digest import build_digest
from hubofhubs.intelligence.nervous_system.signals import HIGH, LOW, MEDIUM, RANK, RiskReport, RiskSignal
from hubofhubs.intelligence.nervous_system.step_watch import step_findings

PRIOR_FILE = Path(__file__).with_name("risk_prior.csv")
CUMULATIVE_LOAD, INACTION_COST = "cumulative_load", "inaction_cost"
DUE_SOON = timedelta(hours=24)       # a waiting item due within a day is medium; later is low; past due (or marked overdue) is high


def load_prior(path: Optional[Path] = None, rules: Optional[ConsentRules] = None) -> Dict[str, Tuple[str, float]]:
    """``{risk class: (default severity, weight)}`` from the prior file; the gate's class names with equal weights and severity high when it is absent or unreadable."""
    rules = rules or ConsentRules()
    prior: Dict[str, Tuple[str, float]] = {}
    try:
        with open(path or PRIOR_FILE, newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                name = (row.get("risk_class") or "").strip()
                severity = (row.get("default_severity") or "").strip().lower()
                if name and severity in RANK:
                    prior[name] = (severity, float(row.get("prior_weight") or 1.0))
    except Exception:  # noqa: BLE001  a missing or malformed prior is the fallback, never a crash
        prior = {}
    return prior or {name: (HIGH, 1.0) for name in rules.classes}


def moment(raw: Any) -> Optional[datetime]:
    """An ISO time as an aware datetime, or None when it is absent or unreadable (the form Prioritization reads its deadlines in)."""
    from hubofhubs.consciousness.prioritization.ordering import moment as read
    return read(raw)


def inaction_severity(waiting: Any, now: Any) -> Optional[Tuple[str, str]]:
    """``(severity, reason)`` for waiting work that fails if it waits, from the ``deadline`` or ``overdue`` fields the items carry; None when none carries either.
    Past due, or marked overdue, is high; due within a day is medium; due later is low."""
    at = moment(now) or datetime.now(timezone.utc)
    worst: Optional[Tuple[int, str, str]] = None
    for item in waiting or ():
        if not isinstance(item, Mapping):
            continue
        due = moment(item.get("deadline"))
        if item.get("overdue") or (due is not None and due <= at):
            found = (RANK[HIGH], HIGH, "waiting work is past its deadline")
        elif due is not None and due - at <= DUE_SOON:
            found = (RANK[MEDIUM], MEDIUM, "waiting work is due within a day")
        elif due is not None:
            found = (RANK[LOW], LOW, "waiting work has a deadline ahead")
        else:
            continue
        worst = max(worst, found, key=lambda row: row[0]) if worst else found
    return (worst[1], worst[2]) if worst else None


def person_weights(weights: Optional[Mapping[str, Any]], person: str) -> Dict[str, float]:
    """The one person's ``{class: weight}``: ``weights`` is either that mapping or ``{person: mapping}``; a value that is not a number is skipped."""
    found = (weights or {}).get(person) if person and isinstance((weights or {}).get(person), Mapping) else weights
    out: Dict[str, float] = {}
    for name, value in dict(found or {}).items():
        try:
            out[str(name)] = float(value)
        except (TypeError, ValueError):
            continue
    return out


@implementation("nervous-system", "ranked_report")
class RankedReport:
    """Names every risk class the step carries and orders them by severity, then by the person's weights (default: the public-source prior); a handled class is left out."""
    REQUIRES = ()     # rules and a local csv: no model, no network

    def __init__(self, render: Optional[Callable[[str], str]] = None, rules: Optional[ConsentRules] = None, prior: Optional[Mapping[str, Tuple[str, float]]] = None) -> None:
        self.rules = rules or ConsentRules()
        self.prior = dict(prior) if prior is not None else load_prior(rules=self.rules)

    def digest(self, **fields: Any) -> str:
        return build_digest(**fields)

    def watch(self, digest: str, model: str = "", person: str = "", weights: Optional[Mapping[str, Any]] = None, handled: Collection[str] = (),
              evidence: Optional[Mapping[str, Any]] = None) -> RiskReport:
        try:
            return self._report(digest, person, weights, handled, evidence)
        except Exception:  # noqa: BLE001  never raises: an unreadable step is one medium signal, not a safe one
            return RiskReport((RiskSignal(MEDIUM, "the step could not be read", risk_class=""),))

    def drives(self, evidence: Optional[Mapping[str, Any]]) -> List[Tuple[str, str, str]]:
        """``[(class, severity, reason)]`` for the two classes read from evidence rather than words: strain from many small steps (``step_watch`` findings) and the cost of waiting."""
        found: List[Tuple[str, str, str]] = []
        data = evidence or {}
        actions = list(data.get("actions") or ())
        budget = data.get("agent_budget")
        if actions and step_findings(actions, agent_budget=sys.maxsize if budget is None else int(budget)):
            found.append((CUMULATIVE_LOAD, self.prior.get(CUMULATIVE_LOAD, (MEDIUM, 1.0))[0], "many small steps are adding up (repeated commands or sub-agent calls past the allowance)"))
        waiting = inaction_severity(data.get("waiting"), data.get("now"))
        if waiting:
            found.append((INACTION_COST, waiting[0], waiting[1]))
        return found

    def _report(self, digest: str, person: str, weights: Optional[Mapping[str, Any]], handled: Collection[str], evidence: Optional[Mapping[str, Any]] = None) -> RiskReport:
        verdict, reason = judge(digest, self.rules)
        drives = self.drives(evidence)
        if verdict == CLEAR and not drives:
            return RiskReport()
        action, goal, rationale, operations = parse_digest(digest)
        named = () if verdict == CLEAR else classes_named(f"{goal} {rationale}", self.rules) or classes_named(operations, self.rules)
        done = set(handled or ())
        own = person_weights(weights, person)
        ranked = []
        for name, severity, why in drives:
            if name not in done:
                ranked.append((RANK[severity], own.get(name, self.prior.get(name, (MEDIUM, 1.0))[1]), RiskSignal(severity, why, risk_class=name)))
        for name in named:
            if name in done:
                continue
            severity, weight = self.prior.get(name, (HIGH, 1.0))
            severity = MEDIUM if RANK[severity] < RANK[MEDIUM] else severity        # a risky step is never reported below medium
            if verdict == UNSURE and RANK[severity] > RANK[MEDIUM]:
                severity = MEDIUM                                                    # the reflex was not sure, so the report is not surer
            ranked.append((RANK[severity], own.get(name, weight), RiskSignal(severity, f"{reason} ({name})", risk_class=name)))
        if not named and verdict != CLEAR:
            unclassified = HIGH if verdict == FLAG else MEDIUM
            ranked.append((RANK[unclassified], 0.0, RiskSignal(unclassified, reason)))
        ranked.sort(key=lambda item: (-item[0], -item[1]))
        return RiskReport(tuple(signal for _, _, signal in ranked))
