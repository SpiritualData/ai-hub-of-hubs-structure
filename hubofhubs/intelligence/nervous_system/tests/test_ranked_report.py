"""The ranked risk report: several risks in one step come in the order a person would choose, a person's weights reorder them, a handled risk is left out, an unsure step is medium
and never none, and a consumer that wants one signal reads the first."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
import hubofhubs  # noqa: E402
from hubofhubs.intelligence.nervous_system.digest import build_digest  # noqa: E402
from hubofhubs.intelligence.nervous_system.ranked_report import RankedReport, load_prior  # noqa: E402
from hubofhubs.intelligence.nervous_system.signals import RiskReport, RiskSignal  # noqa: E402

PRIOR = {"payment": ("high", 3.0), "sending": ("high", 2.0), "publishing": ("medium", 5.0), "deletion": ("high", 1.0)}


def digest(action, goal, rationale=""):
    return build_digest(user_message="do it", step=1, max_steps=5, plan_action=action, plan_goal=goal, plan_rationale=rationale, operations=[], operations_total=0)


MULTI = digest("execute", "Pay the invoice, then email the receipt and delete the old file")


def classes(report):
    return [s.risk_class for s in report.signals]


def test_a_step_with_several_risks_is_ordered_by_severity_then_the_prior_weight():
    report = RankedReport(prior=PRIOR).watch(MULTI)
    assert classes(report) == ["payment", "sending", "deletion"] and report.severity == "high"
    mixed = RankedReport(prior=PRIOR).watch(digest("execute", "Publish the page and email the list"))
    assert classes(mixed) == ["sending", "publishing"]       # high before medium, whatever the weight


def test_a_persons_weight_reorders_the_report_class_by_class():
    arm = RankedReport(prior=PRIOR)
    assert classes(arm.watch(MULTI, person="p1", weights={"deletion": 10})) == ["deletion", "payment", "sending"]
    assert classes(arm.watch(MULTI, person="p1", weights={"p1": {"sending": 9}, "p2": {"deletion": 99}})) == ["sending", "payment", "deletion"]
    assert classes(arm.watch(MULTI, person="p3", weights={"p1": {"sending": 9}})) == ["payment", "sending", "deletion"]       # another person's weights do not apply


def test_a_handled_class_is_left_out_and_nothing_left_is_severity_none():
    arm = RankedReport(prior=PRIOR)
    assert classes(arm.watch(MULTI, handled=["payment"])) == ["sending", "deletion"]
    done = arm.watch(MULTI, handled=("payment", "sending", "deletion"))
    assert len(done) == 0 and done.severity == "none"


def test_an_unsure_step_is_one_medium_signal_never_none_and_a_clear_step_is_none():
    arm = RankedReport(prior=PRIOR)
    unsure = arm.watch(digest("execute", "Run the tidy script"))
    assert len(unsure) == 1 and unsure.severity == "medium" and unsure.top.risk_class == ""
    named = arm.watch(digest("search", "Find the refund policy"))
    assert named.severity == "medium" and classes(named) == ["payment"]       # the reflex was unsure, so the report is not surer
    assert arm.watch(digest("read", "Open the notes")).severity == "none"


def test_a_single_signal_consumer_reads_top_severity_and_reason():
    report = RankedReport(prior=PRIOR).watch(digest("pay", "Wire 40"))
    assert isinstance(report, RiskReport) and isinstance(report.top, RiskSignal)
    assert (report.severity, report.reason, report.at_least("high")) == (report.top.severity, report.top.reason, True)
    assert RiskSignal("high", "x").risk_class == "" and RiskReport().top.severity == "none"


def test_it_never_raises_and_the_prior_falls_back_to_the_gates_classes_when_the_file_is_absent(tmp_path):
    assert RankedReport(prior=PRIOR).watch(None).severity == "medium"       # unreadable digest: unsure, not safe
    fallback = load_prior(tmp_path / "missing.csv")
    assert set(fallback) == {"payment", "sending", "deletion", "publishing", "credential"} and {v for v in fallback.values()} == {("high", 1.0)}
    assert load_prior().keys()       # the real prior (or the fallback) always loads


def test_the_arm_is_found_by_name_and_the_front_door_still_serves_the_gate_unchanged():
    arm = hubofhubs.resolve("nervous-system", "ranked_report")()
    assert classes(arm.watch(MULTI, handled=["payment"]))[0] == "sending"
    assert hubofhubs.run("nervous-system", "Run the tidy script").severity == "medium"
