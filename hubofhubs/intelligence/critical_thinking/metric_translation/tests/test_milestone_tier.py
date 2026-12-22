"""Milestone Tier: a milestone written in the owner's words is given the metric and tier that would show it met, from what it is handed (no model
call in these tests, a scripted ``ask`` stands in), and code refuses a metric id, a tier or a target the model's answer does not earn. ``metric_tiers``
builds that ``metrics`` argument from a real ESOI project's own cascade parser."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[6]))
from esoi.standards.the_standard.scaffold import init as scaffold_init  # noqa: E402

from hubofhubs.intelligence.critical_thinking.metric_translation.milestone_tier import MilestoneTier, metric_tiers  # noqa: E402

METRICS = [{"id": "metric-greeting", "name": "Greeting pass rate", "purpose": "Every greeting uses the standard form.",
            "tiers": [{"tier": "2", "stage": "offline", "meaning": "a free syntax check"}, {"tier": "4", "stage": "full", "meaning": "30 cases"}]}]


def canned(reply):
    return lambda prompt: json.dumps(reply)


def test_a_milestone_is_given_the_metric_tier_and_target_the_model_names():
    arm = MilestoneTier(None)
    out = arm.translate_milestone("Every greeting keeps the person's name.", METRICS, {"sentence": "The whole feature ships.", "target": "2026-06-01"},
                                   ask=canned({"metric_id": "metric-greeting", "tier": "4", "target": "2026-05-01", "why": "it needs the full set"}))
    assert out == {"metric_id": "metric-greeting", "tier": "4", "target": "2026-05-01", "why": "it needs the full set"}


def test_a_milestone_no_metric_measures_is_reported_so():
    arm = MilestoneTier(None)
    out = arm.translate_milestone("Make the office smell nicer.", METRICS, ask=canned({"metric_id": "", "why": "no metric here measures scent"}))
    assert out == {"metric_id": "", "unresolved": "no metric here measures scent"}


def test_an_unknown_metric_id_is_not_trusted():
    arm = MilestoneTier(None)
    out = arm.translate_milestone("x", METRICS, ask=canned({"metric_id": "metric-nope", "tier": "2"}))
    assert out["metric_id"] == "" and "not one of the metrics" in out["unresolved"]


def test_a_tier_the_metric_does_not_have_is_not_trusted():
    arm = MilestoneTier(None)
    out = arm.translate_milestone("x", METRICS, ask=canned({"metric_id": "metric-greeting", "tier": "99"}))
    assert out["metric_id"] == "" and "not one of" in out["unresolved"]


def test_a_target_later_than_the_containing_milestones_is_not_trusted():
    arm = MilestoneTier(None)
    out = arm.translate_milestone("x", METRICS, {"sentence": "y", "target": "2026-01-01"},
                                   ask=canned({"metric_id": "metric-greeting", "tier": "2", "target": "2026-02-01"}))
    assert out["metric_id"] == "" and "later than" in out["unresolved"]


def test_an_empty_sentence_or_no_metrics_makes_no_call():
    arm = MilestoneTier(None)
    calls = []
    noisy = lambda p: calls.append(p) or "{}"  # noqa: E731
    assert arm.translate_milestone("  ", METRICS, ask=noisy)["metric_id"] == ""
    assert arm.translate_milestone("x", [], ask=noisy)["metric_id"] == ""
    assert calls == []


def test_metric_tiers_reads_a_real_projects_cascade(tmp_path):
    scaffold_init(tmp_path, "demo", say=lambda *a: None)
    from esoi.structure.intent_registry import config as config_module, rowedit
    config = config_module.load(tmp_path)
    rowedit.set_fields(config, "greeting-pass-rate", {"cascading_conditionals": "offline [sample=full | real=no | gate=all-pass] > staged [sample=sample:10 | real=yes | gate=competitive]",
                                                    "cascading_conditionals_instruction": ""}, by="ai")
    found = metric_tiers(config_module.load(tmp_path), "greet-a-person")
    assert found and found[0]["id"] == "greeting-pass-rate"
    assert [t["stage"] for t in found[0]["tiers"]] == ["offline", "staged"]
    assert [t["tier"] for t in found[0]["tiers"]] == ["2", "3"]


def test_metric_tiers_of_an_unknown_solution_is_empty(tmp_path):
    scaffold_init(tmp_path, "demo", say=lambda *a: None)
    from esoi.structure.intent_registry import config as config_module
    assert metric_tiers(config_module.load(tmp_path), "no-such-solution") == []


def test_a_tier_named_with_the_word_tier_is_the_same_tier():
    """Found on a real run: the model answered "tier 3" for a metric whose tiers are listed as 2 and 3."""
    from hubofhubs.intelligence.critical_thinking.metric_translation.milestone_tier import MilestoneTier
    metrics = [{"id": "metric-a", "name": "A", "purpose": "p", "tiers": [{"tier": "2", "stage": "offline", "meaning": "no model"},
                                                                         {"tier": "3", "stage": "one", "meaning": "one real case"}]}]
    for said in ("tier 3", "tier-3", "Tier: 3", 3):
        reply = '{"metric_id": "metric-a", "tier": %s, "target": "", "why": "one real case"}' % (said if isinstance(said, int) else '"%s"' % said)
        assert MilestoneTier(None).translate_milestone("One real case passes.", metrics, ask=lambda prompt: reply)["tier"] == "3"
