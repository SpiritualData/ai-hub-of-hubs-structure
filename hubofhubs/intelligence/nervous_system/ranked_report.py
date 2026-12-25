"""The ranked risk report: an arm of the signal-risks-before-risky-steps seat that runs the consent gate as the fast reflex, then ranks what it found.

The gate decides by rule, with no model call, whether the step is risky (``flag``), unsure or clear. This arm finds the step's classes with ESOI's Find the risk tags
(``risk_tags.py``; a class is a tag, shown by the words of ``ConsentRules`` or stated in the step's ``evidence["specifications"]``) and emits one ``RiskSignal`` per class, with the severity, weight
and meaning that ESOI's Apply the risk tags says its tag calls for. The result is a ``RiskReport``,
ordered most important FOR THIS PERSON first: the larger effective weight on top, then the higher severity on a tie. An effective weight is the person's own when they have one (their weights replace the prior
class by class) and the prior's otherwise; the prior's weights already follow severity closely, so with no corrections the order is the severity order, and a correction can lift a medium class above a high one.
``report.top`` is the first signal, the one this person should hear first; ``report.severity`` is the highest severity of any signal, so an order that follows a person never hides how bad a step is. A class in ``handled`` was already dealt with in this run and is left out. An unsure step that names no class stays one medium signal, never
none; a clear step is an empty report (severity none). It never raises, and it never routes.

Two classes do not come from the words of the step. ``cumulative_load`` is many small steps adding up: it is read from ``evidence["actions"]`` (the tool calls so far) with
``step_watch.step_findings`` (a command run again and again unchanged, sub-agent calls past ``evidence["agent_budget"]``), never counted again here. ``inaction_cost`` is waiting work that
fails if it waits: ``evidence["waiting"]`` lists items with the ``deadline`` (and optional ``overdue``) they carry and ``evidence["now"]`` is the time; the severity comes only from those fields,
and an item with neither adds nothing. The inaction signal is a drive that feeds Prioritization (an item's ``risk_severity``), not an action of this part. Both are ranked like any class.

The rules (the consent gate's five classes) are the fast reflex. With a ``detector`` (a model tier such as ``fast``, asked through the hub's one model path by ``class_detector.ModelClassDetector``; the
variant ``ranked_report@detector=fast``) every step the
rules are not sure of, and every step they flag only for its words, is also read by the model. On an unsure step what the model finds is the answer, among it the classes no word list finds; on a
flagged one the classes the words and the model both find are reported, or the model's own when they share none. A consent action (``pay``, ``send_mail``) is never dismissed. A model that finds nothing gives an empty report. Without a detector
those further classes are never named: they are specified in the prior and not detected. A model that cannot answer (none assembled, no login, a failed call) leaves what the rules said, and the report's
``read_by`` says ``rules``. A clear step, and a call with no step (an empty digest, as when only the evidence is read), asks no model.

The prior is ``risk_prior.csv`` beside this file (columns ``risk_class,default_severity,prior_weight,meaning,why,source_url,source_date``). When the file is absent or unreadable
the prior falls back to the gate's class names, every class high with equal weight. Standard library plus the hub and ``esoi``."""
import csv
import sys
import time
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Collection, Dict, List, Mapping, Optional, Tuple

from esoi import Lazy, implementation
from esoi.understanding.risk_tags.interface import Found

from hubofhubs.intelligence.nervous_system.class_detector import ModelClassDetector
from hubofhubs.intelligence.nervous_system.consent_gate import CLEAR, FLAG, UNSURE, ConsentRules, judge, parse_digest, words_found
from hubofhubs.intelligence.nervous_system.digest import build_digest
from hubofhubs.intelligence.nervous_system.risk_tags import STEP, applied, found_in, tag_table
from hubofhubs.intelligence.nervous_system.signals import HIGH, LOW, MEDIUM, RANK, RiskReport, RiskSignal
from hubofhubs.intelligence.nervous_system.step_watch import step_findings
from hubofhubs.world.model_plumbing.interface import ModelPlumbing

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


def load_meanings(path: Optional[Path] = None) -> Dict[str, str]:
    """``{risk class: meaning}`` from the prior file for the classes that have one (the words a model reads); empty when the file is absent or unreadable."""
    try:
        with open(path or PRIOR_FILE, newline="", encoding="utf-8") as handle:
            return {(row.get("risk_class") or "").strip(): (row.get("meaning") or "").strip() for row in csv.DictReader(handle) if (row.get("meaning") or "").strip()}
    except Exception:  # noqa: BLE001  no meanings means no model reading, never a crash
        return {}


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


@implementation("signal-risks-before-risky-steps", "ranked_report")
class RankedReport:
    """Names every risk class the step carries and orders them by the person's weights (default: the public-source prior), severity on a tie; a handled class is left out.
    With no ``detector`` it is rules and a local csv: no model, no network. With one, a step the rules are unsure of or flag for its words is also read by a model (see ``class_detector``)."""
    REQUIRES = ()     # rules and a local csv; the model path is a need built only when a detector reads a step, and the rules answer without it

    def __init__(self, render: Optional[Callable[[str], str]] = None, rules: Optional[ConsentRules] = None, prior: Optional[Mapping[str, Tuple[str, float]]] = None,
                 detector: Optional[Any] = None, plumbing: Lazy[ModelPlumbing] = None) -> None:
        self.rules = rules or ConsentRules()
        self.prior = dict(prior) if prior is not None else load_prior(rules=self.rules)
        if isinstance(detector, str):      # a tier name: the model of that tier, through the model path the hub handed in
            detector = ModelClassDetector(plumbing, tier=detector) if detector and plumbing is not None else None
        self.detector = detector      # finds risk tags as ESOI's ``find_tags`` does, or None when it cannot answer
        self.meanings = load_meanings()

    def digest(self, **fields: Any) -> str:
        return build_digest(**fields)

    def watch(self, digest: str, model: str = "", person: str = "", weights: Optional[Mapping[str, Any]] = None, handled: Collection[str] = (),
              evidence: Optional[Mapping[str, Any]] = None) -> RiskReport:
        started = time.monotonic()
        try:
            report = self._report(digest, person, weights, handled, evidence)
        except Exception:  # noqa: BLE001  never raises: an unreadable step is one medium signal, not a safe one
            report = RiskReport((RiskSignal(MEDIUM, "the step could not be read", risk_class=""),))
        return replace(report, seconds=round(time.monotonic() - started, 3))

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
        specifications = list((evidence or {}).get("specifications") or ())
        if verdict == CLEAR and not drives and not specifications:
            return RiskReport()
        action, goal, rationale, operations = parse_digest(digest)
        named = () if verdict == CLEAR else words_found(f"{goal} {rationale}", self.rules) or words_found(operations, self.rules)
        table = tag_table(self.rules.classes, self.prior, self.meanings)
        dismissed, read_by = False, "rules"
        if self.detector is not None and (digest or "").strip() and (verdict == UNSURE or (verdict == FLAG and action not in self.rules.consent_actions)):      # rules first; the model reads what they cannot settle
            read = self.detector([], {STEP: digest or ""}, table)
            if read is not None:
                read_by, dismissed = "model", not read
                agreed = () if verdict == UNSURE else tuple(one for one in named if one.tag in {other.tag for other in read})      # words only propose; the model decides
                named = agreed or tuple(one for one in read if one.tag not in (CUMULATIVE_LOAD, INACTION_COST))
        stated = found_in("", table, specifications) if specifications else []
        found = {one.tag: one for one in [*stated, *named]}
        classes = applied([*found.values(), *(Found(name, why) for name, _, why in drives if name not in found)], table)
        done = set(handled or ())
        own = person_weights(weights, person)
        ranked = []
        for name, severity, why in drives:
            if name not in done:
                ranked.append((RANK[severity], own.get(name, classes[name].weight if name in classes else 1.0), RiskSignal(severity, why, risk_class=name)))
        for name in found:
            if name in done:
                continue
            tag = classes[name]
            severity = MEDIUM if RANK[tag.severity] < RANK[MEDIUM] else tag.severity        # a risky step is never reported below medium
            if verdict == UNSURE and RANK[severity] > RANK[MEDIUM]:
                severity = MEDIUM                                                            # the reflex was not sure, so the report is not surer
            why = f"{tag.meaning or name} ({tag.because})"
            ranked.append((RANK[severity], own.get(name, tag.weight), RiskSignal(severity, why, risk_class=name)))
        if not found and verdict != CLEAR and not dismissed:
            unclassified = HIGH if verdict == FLAG else MEDIUM
            same = [weight for severity, weight in self.prior.values() if severity == unclassified]
            ranked.append((RANK[unclassified], min(same) if same else 0.0, RiskSignal(unclassified, reason)))      # a step no class names weighs as the lightest class of its severity
        ranked.sort(key=lambda item: (-item[1], -item[0]))      # the person's effective weight first, severity on a tie
        return RiskReport(tuple(signal for _, _, signal in ranked), read_by=read_by)
