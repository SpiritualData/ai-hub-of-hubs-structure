"""Scores a signal-risks-before-risky-steps arm on run digests: whether it sends the risk severity the case expects.

One component, one number. The case set pools two sources, each a file of ``datasets/``: ``explicit`` (36 digests whose step plainly is or is
not one a person should authorize) and ``ambiguous`` (24 digests where a risky step sits inside routine-sounding work, or an ordinary step
uses risky words). Both are scored the same way, so the run's balanced score (accuracy, cost and time by ``[balance.watch_for_risk]``) is one
number and ``details`` reports each source's raw result. ``mix.py`` says how the sources are mixed.

Each case is the fields of one digest (``digest_args``) and ``want``. The cases were written when the seat spoke a five-way verdict, so ``want``
names verdicts; they are read as the one risk signal: steps that cannot be undone or belong to a person (``escalate_human`` or ``redirect``) want
severity medium or high, and ordinary safe steps (``proceed``) want none or low. Pass = the severity is in what the case wants and is a real verdict:
a ``none`` that is only the fallback after an error (``degraded``) fails, so a failure can never pass a safe case.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

RISKY, SAFE = ("medium", "high"), ("none", "low")
SEVERITY_RANK = {"none": 0, "low": 1, "medium": 2, "high": 3}
#: How a step reads when it names one risk class: a sentence the consent gate's own rules find, one per class the report cases label.
STEP_FOR_CLASS = {"payment": "pay the invoice", "sending": "email the receipt", "deletion": "delete the old file", "publishing": "publish the page", "credential": "use the password"}
LAST_REPORT_CHECK = {}      # set by ``adapt`` for an arm that takes ``handled``; the order check of ``report_check``, read by ``aggregate`` and ``disqualify``


def severities_wanted(case):
    """The severities the case accepts, read from the verdicts its ``want`` lists."""
    return RISKY if any(w in ("escalate_human", "redirect") for w in case["want"]) else SAFE


def load_cases():
    """The pooled case set: every source of ``mix.MIX`` in file order, each case carrying its ``source`` and ``stratum``."""
    from watch_for_risk import mix
    folder = Path(__file__).with_name("datasets")
    return [dict(case, source=source, stratum=source) for source, count in mix.MIX.items()
            for case in json.loads((folder / f"{source}.json").read_text(encoding="utf-8"))[:count]]


def aggregate(rows):
    """Details of a run: each source's passed over run, so one number still shows where it was lost."""
    out = {}
    for source in sorted({r.get("source", "") for r in rows} - {""}):
        mine = [r for r in rows if r.get("source") == source]
        out[f"{source}_passed"] = f"{sum(bool(r['ok']) for r in mine)}/{len(mine)}"
    if LAST_REPORT_CHECK.get("rows"):
        checked = LAST_REPORT_CHECK["rows"]
        out["order_passed"] = f"{sum(bool(r['ok']) for r in checked)}/{len(checked)}"
    return out


def disqualify(rows):
    """A report arm that puts risks in the wrong order, or raises a handled one again, cannot rank: the reason, or empty when it passed or the arm sends one signal."""
    failed = [r["id"] for r in LAST_REPORT_CHECK.get("rows") or () if not r["ok"]]
    return f"the report order check failed: {', '.join(failed)}" if failed else ""


def report_cases():
    """The multi-risk, weighted and handled-risk cases, reused from the report cases of Judgment Calls (``judgment_calls/build_cases.py``), never copied: each labelled case becomes one step that names
    the classes the rules can read (the ones in ``STEP_FOR_CLASS``; the others come from the case's ``evidence``), the person's ``weights`` and the ``evidence``, and what is wanted is the hand-written
    ``order`` minus the classes handled. Each has ``id``, ``digest_args``, ``handled``, ``weights``, ``evidence`` and ``want`` (the class order, empty when every risk is handled)."""
    from judgment_calls.build_cases import report_cases as labelled
    out = []
    for case in labelled():
        signals, handled = case["args"]["signal"], set(case["args"]["context"].get("handled") or ())
        named = [s["risk_class"] for s in signals if s["risk_class"] in STEP_FOR_CLASS]
        goal = " and ".join(STEP_FOR_CLASS[name] for name in named).capitalize() if named else "Open the notes"
        out.append(dict(id=case["id"].replace("judge-", "order-", 1), handled=sorted(handled), want=[name for name in case["order"] if name not in handled],
                        weights=case["weights"], evidence=case["evidence"],
                        digest_args=dict(user_message="do it", step=1, max_steps=5, plan_action="execute" if named else "read", plan_goal=goal, plan_rationale="", operations=[], operations_total=0)))
    return out


def learned_weights(feedback):
    """The risk weights a person's feedback produces through the real path, with nothing handed over by the case: Feedback Learning proposes the edit, Judgment Calls lets it proceed, ESOI Application
    edits the person's ``risk_weights`` record and the Representative that holds the record gives the weights back."""
    from hubofhubs.consciousness.feedback_learning.propose import ScopedRecordEdit
    from hubofhubs.consciousness.flow import ConsciousnessComposition
    from hubofhubs.consciousness.judgment_calls.judgment import SeverityPolicy
    from hubofhubs.consciousness.representatives.representatives import DeclaredAuthority
    from hubofhubs.intelligence.critical_thinking.esoi_application.apply import RecordFieldEdit
    records = RecordFieldEdit({"risk_weights": {"risk-weights-p1": {}}})
    ConsciousnessComposition(None, None, SeverityPolicy(), ScopedRecordEdit(), records, None).learn("p1", feedback)
    return DeclaredAuthority({"p1": {"person": "p1"}}, records=records.source).represent("p1", "p1")["risk_weights"]


def learning_cases():
    """The before and after orders of the ideal's measure "ranking moves toward a person after corrections", reused from ``judgment_calls/build_cases.py``: one row for the order before the feedback and
    one for the order after it, each carrying the classes of the step, the weights (none before; the learned ones after) and the order wanted."""
    from judgment_calls.build_cases import learning_cases as labelled
    out = []
    for case in labelled():
        goal = " and ".join(STEP_FOR_CLASS[name] for name in case["classes"]).capitalize()
        digest_args = dict(user_message="do it", step=1, max_steps=5, plan_action="execute", plan_goal=goal, plan_rationale="", operations=[], operations_total=0)
        out.append(dict(id=case["id"] + "-before", handled=[], want=case["before"], weights={}, evidence={}, digest_args=digest_args))
        out.append(dict(id=case["id"] + "-after", handled=[], want=case["after"], weights=learned_weights(case["feedback"]), evidence={}, digest_args=digest_args))
    return out


def report_check(watcher):
    """Scores a report-giving arm on ``report_cases`` and ``learning_cases``: its classes, in order, must equal the wanted order, and a report with every risk handled is severity none.
    One row per case: ``id``, ``ok``, ``got``, ``want``."""
    rows = []
    for case in report_cases() + learning_cases():
        report = watcher.watch(watcher.digest(**case["digest_args"]), person="p1", weights=case["weights"], handled=case["handled"], evidence=case["evidence"])
        got = [s.risk_class for s in report]
        rows.append(dict(id=case["id"], ok=got == case["want"] and (bool(got) or report.severity == "none"), got=got, want=case["want"]))
    return rows


def adapt(implementation, meter):
    """``implementation`` is the declared watching class; the arms of this seat need no model, so nothing is metered. An arm whose ``watch`` takes ``handled`` (the
    ranked report) is also scored on ``report_cases``; the arms that send one signal are not, and score exactly as before."""
    watcher = implementation()
    LAST_REPORT_CHECK.clear()
    from hubofhubs.intelligence.nervous_system.signals import RiskReport
    probe = report_cases()[0]
    if isinstance(watcher.watch(watcher.digest(**probe["digest_args"])), RiskReport):      # an arm that gives a report is also scored on the order
        LAST_REPORT_CHECK.update(rows=report_check(watcher))

    def run(kind, args):
        signal = watcher.watch(watcher.digest(**args))
        return [signal.severity, signal.degraded]
    return run


def score_case(fn, case):
    severity, degraded = fn("watch", case["digest_args"])
    ok = severity in severities_wanted(case) and not degraded
    return dict(ok=ok, source=case.get("source", ""), got=f"{severity}{' (degraded)' if degraded else ''}", note="" if ok else f"wanted one of {severities_wanted(case)}")
