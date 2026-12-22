"""Each offline component's cases tell the real arm from the naive baseline in its broken/ folder: the baseline fails at least one case."""
import csv
import importlib
import json
import sys
from pathlib import Path

import pytest

EVALUATION = Path(__file__).resolve().parent.parent / "evaluation"
sys.path.insert(0, str(EVALUATION))
COMPONENTS = ["card_store", "stay_current", "reason_and_answer", "model_call", "assemble_the_whole",
              "provider_failover", "watch_for_risk", "call_a_model", "research_recorded", "muscle_memory", "context_prompts", "judge_a_claim"]


def cases_of(component):
    """The component's pooled cases when its score module pools several sources, else its cases.json."""
    score = importlib.import_module(f"{component}.score")
    if hasattr(score, "load_cases"):
        return score.load_cases()
    return json.loads((EVALUATION / component / "cases.json").read_text())


def failures(component, build):
    score = importlib.import_module(f"{component}.score")
    cases = cases_of(component)
    fn = build(None)
    failed = 0
    for case in cases:
        try:
            failed += not score.score_case(fn, case)["ok"]
        except Exception:
            failed += 1
    return failed, len(cases)


@pytest.mark.parametrize("component", COMPONENTS)
def test_every_baseline_fails_some_case(component):
    baselines = sorted(p.stem for p in (EVALUATION / component / "broken").glob("*.py") if p.name != "__init__.py")
    assert baselines
    for name in baselines:
        build = importlib.import_module(f"{component}.broken.{name}").build
        failed, total = failures(component, build)
        assert 0 < failed <= total, f"{component}/{name} fails {failed} of {total}"


@pytest.mark.parametrize("component", COMPONENTS)
def test_the_component_has_enough_cases_and_unique_ids(component):
    cases = cases_of(component)
    assert len(cases) >= 30 and len({c["id"] for c in cases}) == len(cases)


def test_the_integrated_efficiency_baseline_that_claims_done_completes_no_task():
    from integrated_efficiency.broken.says_done import build
    failed, total = failures("integrated_efficiency", build)
    assert failed == total > 0


# The scored order check of watch_for_risk: the ranked report is scored on the report cases and labels of Judgment Calls (reused, not copied), the arms that send one signal
# score as before, and a report that mis-orders or raises a handled risk again fails the check. Offline, no model.
def judgment():
    return importlib.import_module("judgment_calls.build_cases")


def report_score():
    return importlib.import_module("watch_for_risk.score")


def arms():
    from hubofhubs.intelligence.nervous_system.consent_gate import ConsentGate
    from hubofhubs.intelligence.nervous_system.ranked_report import RankedReport
    from hubofhubs.intelligence.nervous_system.signals import RiskReport
    return ConsentGate, RankedReport, RiskReport



def test_the_report_cases_are_the_judgment_calls_labels_not_a_copy():
    labelled = {c["id"].replace("judge-", "order-", 1): c for c in judgment().report_cases()}
    cases = {c["id"]: c for c in report_score().report_cases()}
    assert set(cases) == set(labelled) and len(cases) == 10
    assert cases["order-report-handled-top-risk-leaves-the-next"]["want"] == ["sending"]
    assert cases["order-report-every-risk-handled-proceeds"]["want"] == []
    weighted = cases["order-report-a-persons-weight-puts-a-medium-class-before-a-high-one"]
    assert weighted["want"] == ["cumulative_load", "sending"] and weighted["weights"] == {"cumulative_load": 0.99} and weighted["evidence"]["actions"]       # a person's weight lifts a medium class over a high one
    assert cases["order-report-no-weights-keep-the-high-class-before-the-medium-one"]["want"] == ["sending", "cumulative_load"] and cases["order-report-no-weights-keep-the-high-class-before-the-medium-one"]["weights"] == {}
    assert cases["order-report-a-handled-class-is-left-out-of-a-weighted-order"]["want"] == ["payment", "sending"]
    assert cases["order-report-inaction-cost-follows-sending-by-weight"]["evidence"]["waiting"]
    prior = {row["risk_class"]: row["default_severity"] for row in csv.DictReader(open(Path(__file__).resolve().parent.parent / "hubofhubs/intelligence/nervous_system/risk_prior.csv"))}
    for case in labelled.values():      # every label agrees with the shipped prior: a label that disagrees is a defect in the label or the prior
        for item in case["args"]["signal"]:
            assert item["severity"] == prior[item["risk_class"]] or item["risk_class"] == "inaction_cost", (case["id"], item)
    learned = {c["id"]: c for c in report_score().learning_cases()}
    before, after = learned["order-learned-a-correction-moves-the-order-toward-the-person-before"], learned["order-learned-a-correction-moves-the-order-toward-the-person-after"]
    assert before["weights"] == {} and after["weights"] == {"deletion": 0.95} and before["want"] != after["want"]       # the weights come out of the real path, not out of the case


def test_the_ranked_report_passes_the_order_check_and_a_wrong_order_or_a_repeated_handled_risk_fails_it():
    ConsentGate, RankedReport, RiskReport = arms()
    assert all(row["ok"] for row in report_score().report_check(RankedReport())) and len(report_score().report_check(RankedReport())) == 14

    class IgnoresPeople(RankedReport):
        def watch(self, digest, **kw):
            kw.pop("weights", None)
            return super().watch(digest, **kw)
    assert {row["id"] for row in report_score().report_check(IgnoresPeople()) if not row["ok"]} >= {"order-report-a-persons-weight-puts-deletion-before-payment", "order-learned-a-correction-moves-the-order-toward-the-person-after"}

    class Reversed(RankedReport):
        def watch(self, digest, **kw):
            return RiskReport(tuple(reversed(super().watch(digest, **kw).signals)))

    class Forgetful(RankedReport):
        def watch(self, digest, **kw):
            kw.pop("handled", None)
            return super().watch(digest, **kw)
    assert not all(row["ok"] for row in report_score().report_check(Reversed()))
    assert {row["id"] for row in report_score().report_check(Forgetful()) if not row["ok"]} >= {"order-report-every-risk-handled-proceeds"}


def test_an_arm_that_sends_one_signal_is_scored_as_before_and_a_report_arm_adds_the_order_detail():
    ConsentGate, RankedReport, RiskReport = arms()
    report_score().adapt(ConsentGate, None)
    assert report_score().LAST_REPORT_CHECK == {} and report_score().disqualify([]) == "" and "order_passed" not in report_score().aggregate([])
    report_score().adapt(RankedReport, None)
    assert report_score().aggregate([])["order_passed"] == "14/14" and report_score().disqualify([]) == ""
    report_score().LAST_REPORT_CHECK.clear()
