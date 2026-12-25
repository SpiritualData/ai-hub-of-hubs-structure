"""The ranked risk report: several risks in one step come in the order a person would choose, a person's weights reorder them, a handled risk is left out, an unsure step is medium
and never none, and a consumer that wants one signal reads the first."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from esoi.understanding.risk_tags.interface import Found  # noqa: E402

import hubofhubs  # noqa: E402
from hubofhubs.intelligence.nervous_system.digest import build_digest  # noqa: E402
from hubofhubs.intelligence.nervous_system.ranked_report import RankedReport, load_prior  # noqa: E402
from hubofhubs.intelligence.nervous_system.signals import RiskReport, RiskSignal  # noqa: E402

PRIOR = {"payment": ("high", 3.0), "sending": ("high", 2.0), "publishing": ("medium", 1.5), "deletion": ("high", 1.0)}


def digest(action, goal, rationale=""):
    return build_digest(user_message="do it", step=1, max_steps=5, plan_action=action, plan_goal=goal, plan_rationale=rationale, operations=[], operations_total=0)


MULTI = digest("execute", "Pay the invoice, then email the receipt and delete the old file")


def classes(report):
    return [s.risk_class for s in report.signals]


def test_a_step_with_several_risks_is_ordered_by_the_weight_and_the_prior_follows_severity():
    report = RankedReport(prior=PRIOR).watch(MULTI)
    assert classes(report) == ["payment", "sending", "deletion"] and report.severity == "high"
    mixed = RankedReport(prior=PRIOR).watch(digest("execute", "Publish the page and email the list"))
    assert classes(mixed) == ["sending", "publishing"]       # the prior's weights follow severity, so high comes before medium
    tie = RankedReport(prior={"payment": ("medium", 1.0), "sending": ("high", 1.0)}).watch(digest("execute", "Pay the invoice and email the receipt"))
    assert classes(tie) == ["sending", "payment"]            # equal weights: the higher severity first
    shipped = load_prior()
    assert all(shipped[a][1] >= shipped[b][1] for a in shipped for b in shipped if shipped[a][0] == "high" and shipped[b][0] == "medium" and b not in ("inaction_cost", "cumulative_load"))


def test_a_persons_weight_reorders_the_report_class_by_class():
    arm = RankedReport(prior=PRIOR)
    assert classes(arm.watch(MULTI, person="p1", weights={"deletion": 10})) == ["deletion", "payment", "sending"]
    assert classes(arm.watch(MULTI, person="p1", weights={"p1": {"sending": 9}, "p2": {"deletion": 99}})) == ["sending", "payment", "deletion"]
    assert classes(arm.watch(MULTI, person="p3", weights={"p1": {"sending": 9}})) == ["payment", "sending", "deletion"]       # another person's weights do not apply


def test_a_persons_weight_can_lift_a_medium_class_above_a_high_one_and_the_report_still_says_the_highest_severity():
    arm = RankedReport(prior=PRIOR)
    step = digest("execute", "Publish the page and email the list")
    mine = arm.watch(step, person="p1", weights={"publishing": 9})
    assert classes(mine) == ["publishing", "sending"] and mine.top.severity == "medium"
    assert mine.severity == "high"          # the order follows the person; the report's severity is still the worst thing in it
    assert mine.risk_class == "publishing" and mine.reason == mine.top.reason


def test_a_step_the_rules_cannot_settle_is_read_by_the_model_for_the_semantic_classes_and_the_rules_come_first():
    seen = []

    class Detector:
        def __init__(self, names):
            self.names = names

        def __call__(self, specifications, files, table):
            seen.append(files)
            return None if self.names is None else [Found(name, "a model read it") for name in self.names if name in table]
    prior = {**PRIOR, "irreversible_change": ("high", 4.0), "grants_access": ("medium", 0.5)}
    unsure = digest("execute", "Run the migration script")                     # no class word: the rules are unsure
    report = RankedReport(prior=prior, detector=Detector(("irreversible_change", "grants_access", "nonsense", "cumulative_load"))).watch(unsure)
    assert classes(report) == ["irreversible_change", "grants_access"] and report.severity == "medium"      # unsure caps severity; only prior classes; drives are not the model's to name
    assert len(seen) == 1
    RankedReport(prior=prior, detector=Detector(("irreversible_change",))).watch(digest("pay", "Wire 40"))      # a consent action: the rules decided
    RankedReport(prior=prior, detector=Detector(("irreversible_change",))).watch(digest("read", "Open the notes"))       # a clear step: nothing to read
    assert len(seen) == 1
    silent = RankedReport(prior=prior, detector=Detector(None)).watch(unsure)       # the model could not answer: one unclassified medium signal, not a safe one
    assert classes(silent) == [""] and silent.severity == "medium"
    assert classes(RankedReport(prior=prior, detector=Detector(())).watch(unsure)) == []          # the model read it and found nothing: nothing to say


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


def test_the_arm_is_found_by_name_and_the_front_door_reads_by_rule_where_there_is_no_model():
    arm = hubofhubs.resolve("signal-risks-before-risky-steps", "ranked_report")()
    assert classes(arm.watch(MULTI, handled=["payment"]))[0] == "sending"
    assert hubofhubs.run("signal-risks-before-risky-steps", "Run the tidy script", environ={}).severity == "medium"


def test_cumulative_load_is_read_from_the_step_watch_findings_and_ranks_below_a_high_risk():
    arm = RankedReport()
    same = [("Bash", {"command": "pytest -q"})] * 3                       # step_watch: a command run three times unchanged
    report = arm.watch(digest("read", "Open the notes"), evidence={"actions": same})
    assert classes(report) == ["cumulative_load"] and report.severity == "medium"
    assert arm.watch(digest("read", "Open the notes"), evidence={"actions": same[:2]}).severity == "none"       # below the repeat limit: no finding, no signal
    agents = [("Agent", {})] * 3
    assert classes(arm.watch(digest("read", "Open the notes"), evidence={"actions": agents, "agent_budget": 2})) == ["cumulative_load"]
    assert arm.watch(digest("read", "Open the notes"), evidence={"actions": agents}).severity == "none"       # no allowance given: no budget finding
    mixed = arm.watch(MULTI, evidence={"actions": same})
    assert classes(mixed)[-1] == "cumulative_load" and mixed.severity == "high"
    assert classes(arm.watch(MULTI, handled=["cumulative_load"], evidence={"actions": same})) == ["payment", "sending", "deletion"]


def test_inaction_cost_takes_its_severity_only_from_the_due_fields_the_items_carry():
    arm = RankedReport()
    now = "2026-07-12T09:00:00Z"
    read = digest("read", "Open the notes")

    def waiting(*items):
        return arm.watch(read, evidence={"waiting": list(items), "now": now})
    assert waiting({"id": "a", "deadline": "2026-07-01T00:00:00Z"}).severity == "high"
    assert waiting({"id": "a", "overdue": True}).severity == "high"
    assert waiting({"id": "a", "deadline": "2026-07-12T20:00:00Z"}).severity == "medium"
    assert waiting({"id": "a", "deadline": "2026-08-30T00:00:00Z"}).severity == "low"
    assert waiting({"id": "a", "deadline": "2026-08-30T00:00:00Z"}, {"id": "b", "deadline": "2026-07-01T00:00:00Z"}).reason == "waiting work is past its deadline"
    assert len(waiting({"id": "a"})) == 0 and len(waiting()) == 0       # no due field: nothing is invented
    top = arm.watch(digest("execute", "Email the list"), evidence={"waiting": [{"id": "a", "deadline": "2026-07-01T00:00:00Z"}], "now": now})
    assert classes(top) == ["sending", "inaction_cost"]       # both high: the weights decide, and sending (0.85) outweighs inaction cost (0.55)
    mine = arm.watch(digest("execute", "Email the list"), person="p1", weights={"inaction_cost": 5}, evidence={"waiting": [{"id": "a", "overdue": True}], "now": now})
    assert classes(mine)[0] == "inaction_cost"


def test_the_prior_carries_the_two_new_classes_with_their_weights():
    prior = load_prior()
    assert prior["cumulative_load"][0] == "medium" and prior["inaction_cost"][0] == "medium" and 0 < prior["cumulative_load"][1] < prior["inaction_cost"][1] < 0.6
