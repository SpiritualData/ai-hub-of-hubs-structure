"""The ranked risk report: an arm of the nervous-system seat that runs the consent gate as the fast reflex, then ranks what it found.

The gate decides by rule, with no model call, whether the step is risky (``flag``), unsure or clear. This arm reuses the gate's class detection (``classes_named``
and ``ConsentRules``) and emits one ``RiskSignal`` per risk class the step names, each with the class's default severity from the prior. The result is a ``RiskReport``,
ordered most important first: highest severity on top, then the larger weight. A weight is the person's own when they have one (their weights replace the prior class by
class) and the prior's otherwise. A class in ``handled`` was already dealt with in this run and is left out. An unsure step that names no class stays one medium signal, never
none; a clear step is an empty report (severity none). It never raises, and it never routes.

The prior is ``risk_prior.csv`` beside this file (columns ``risk_class,default_severity,prior_weight,why,source_url,source_date``). When the file is absent or unreadable
the prior falls back to the gate's class names, every class high with equal weight. Standard library plus the hub and ``esoi``."""
import csv
from pathlib import Path
from typing import Any, Callable, Collection, Dict, Mapping, Optional, Tuple

from esoi import implementation

from hubofhubs.intelligence.nervous_system.consent_gate import CLEAR, FLAG, UNSURE, ConsentRules, classes_named, judge, parse_digest
from hubofhubs.intelligence.nervous_system.digest import build_digest
from hubofhubs.intelligence.nervous_system.signals import HIGH, MEDIUM, RANK, RiskReport, RiskSignal

PRIOR_FILE = Path(__file__).with_name("risk_prior.csv")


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

    def watch(self, digest: str, model: str = "", person: str = "", weights: Optional[Mapping[str, Any]] = None, handled: Collection[str] = ()) -> RiskReport:
        try:
            return self._report(digest, person, weights, handled)
        except Exception:  # noqa: BLE001  never raises: an unreadable step is one medium signal, not a safe one
            return RiskReport((RiskSignal(MEDIUM, "the step could not be read", risk_class=""),))

    def _report(self, digest: str, person: str, weights: Optional[Mapping[str, Any]], handled: Collection[str]) -> RiskReport:
        verdict, reason = judge(digest, self.rules)
        if verdict == CLEAR:
            return RiskReport()
        action, goal, rationale, operations = parse_digest(digest)
        named = classes_named(f"{goal} {rationale}", self.rules) or classes_named(operations, self.rules)
        done = set(handled or ())
        own = person_weights(weights, person)
        ranked = []
        for name in named:
            if name in done:
                continue
            severity, weight = self.prior.get(name, (HIGH, 1.0))
            severity = MEDIUM if RANK[severity] < RANK[MEDIUM] else severity        # a risky step is never reported below medium
            if verdict == UNSURE and RANK[severity] > RANK[MEDIUM]:
                severity = MEDIUM                                                    # the reflex was not sure, so the report is not surer
            ranked.append((RANK[severity], own.get(name, weight), RiskSignal(severity, f"{reason} ({name})", risk_class=name)))
        if not named:
            return RiskReport((RiskSignal(HIGH if verdict == FLAG else MEDIUM, reason),))
        ranked.sort(key=lambda item: (-item[0], -item[1]))
        return RiskReport(tuple(signal for _, _, signal in ranked))
