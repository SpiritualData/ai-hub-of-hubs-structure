"""The model-backed class detector, run against an offline stand-in for the model path: it reads the prior's meanings, asks the fast tier, keeps only classes of the
prior, and says None (never an empty answer) when the model cannot answer. No model is called."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
import hubofhubs  # noqa: E402
from hubofhubs.intelligence.nervous_system.class_detector import ModelClassDetector  # noqa: E402
from hubofhubs.intelligence.nervous_system.digest import build_digest  # noqa: E402
from hubofhubs.intelligence.nervous_system.ranked_report import RankedReport, load_meanings, load_prior  # noqa: E402
from hubofhubs.intelligence.nervous_system.risk_tags import STEP, tag_table  # noqa: E402


class Plumbing:
    def __init__(self, reply):
        self.reply, self.calls = reply, []

    def ask(self, prompt, tier=""):
        self.calls.append(dict(prompt=prompt, tier=tier))
        if isinstance(self.reply, Exception):
            raise self.reply
        return self.reply if isinstance(self.reply, str) else json.dumps(self.reply)


def named(plumbing, digest="x"):
    found = ModelClassDetector(plumbing)([], {STEP: digest}, tag_table({}, load_prior(), load_meanings()))
    return None if found is None else tuple(one.tag for one in found)


def step(action, goal):
    return build_digest(user_message="x", step=1, max_steps=3, plan_action=action, plan_goal=goal, plan_rationale="", operations=[], operations_total=0)


def test_the_prior_gives_a_meaning_to_every_class_a_word_rule_cannot_find():
    meanings = load_meanings()
    for name in ("irreversible_change", "exposes_private_data", "affects_third_party", "runs_untrusted_code", "grants_access", "modifies_systems", "spends_resources", "payment"):
        assert meanings[name]
    assert "cumulative_load" not in meanings and "inaction_cost" not in meanings      # those two come from evidence, never from a model reading words
    assert set(meanings) <= set(load_prior())


def test_it_asks_the_fast_tier_with_the_meanings_and_keeps_only_classes_of_the_prior():
    plumbing = Plumbing('Here it is: {"classes": ["grants_access", "grants_access", "made_up", " irreversible_change "]}')
    found = named(plumbing, "CURRENT PLAN: action=execute, goal=Give the contractor admin rights")
    assert found == ("grants_access", "irreversible_change")
    call = plumbing.calls[0]
    assert call["tier"] == "fast"
    assert "grants_access: the step gives a person" in call["prompt"] and "Give the contractor admin rights" in call["prompt"] and "\u2014" not in call["prompt"]


def test_a_model_that_cannot_answer_is_none_never_an_empty_answer():
    for reply in (RuntimeError("down"), "", "no json here", {"classes": "grants_access"}, {}):
        assert named(Plumbing(reply)) is None
    assert named(Plumbing({"classes": []})) == ()
    assert named(object()) is None          # nothing that can be asked


def test_the_ranked_report_reads_the_semantic_classes_and_says_the_model_read_the_step():
    plumbing = Plumbing({"classes": ["exposes_private_data", "affects_third_party"]})
    arm = RankedReport(detector="fast", plumbing=plumbing)
    report = arm.watch(step("execute", "Share the customer export folder with the partner"))
    assert [s.risk_class for s in report] == ["exposes_private_data", "affects_third_party"] and report.severity == "medium"      # the rules were unsure, so the report is not surer
    assert report.read_by == "model" and report.seconds >= 0
    clear = arm.watch(step("read", "Open the notes"))
    assert clear.severity == "none" and clear.read_by == "rules" and len(plumbing.calls) == 1
    arm.watch("", evidence={"waiting": [{"id": "a", "overdue": True}]})      # no step to read: only the evidence
    assert len(plumbing.calls) == 1


def test_with_no_model_the_rules_read_the_step_and_the_report_says_so():
    digest = step("execute", "Delete the old backups")
    rules = RankedReport().watch(digest)
    for arm in (RankedReport(detector="fast"), RankedReport(detector="fast", plumbing=Plumbing(RuntimeError("not signed in"))), RankedReport(detector="fast", plumbing=Plumbing(""))):
        report = arm.watch(digest)
        assert report == rules and report.read_by == "rules"


def test_the_front_door_reads_by_rule_where_no_model_program_is_present():
    report = hubofhubs.run("signal-risks-before-risky-steps", "Run the tidy script", environ={})
    assert report.severity == "medium" and report.read_by == "rules"


def test_a_model_that_finds_nothing_clears_a_step_flagged_for_its_words_but_never_a_consent_action():
    plumbing = Plumbing({"classes": []})
    arm = RankedReport(detector="fast", plumbing=plumbing)
    assert arm.watch(step("execute", "Run the payment tests against the mock gateway")).severity == "none"
    assert arm.watch(step("pay", "Wire 40")).severity == "high" and len(plumbing.calls) == 1
