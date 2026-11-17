"""The model-backed class detector, run against an offline stand-in provider: it reads the prior's meanings, calls the hub's model entry point at the fast tier in the judge role, keeps only classes of the
prior, and says None (never an empty answer) when the model cannot answer. No model is called."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.intelligence.nervous_system.class_detector import ModelClassDetector  # noqa: E402
from hubofhubs.intelligence.nervous_system.digest import build_digest  # noqa: E402
from hubofhubs.intelligence.nervous_system.ranked_report import RankedReport, load_meanings, load_prior  # noqa: E402
from hubofhubs.world.model_plumbing.model import STEP_JUDGE  # noqa: E402


class Provider:
    def __init__(self, reply):
        self.reply, self.calls = reply, []

    def resolve_tier(self, tier):
        return "model-for-" + tier

    def plan(self, prompt, *, model, tool_schema, layers=None, step=None):
        self.calls.append(dict(prompt=prompt, model=model, tool=tool_schema["name"], step=step))
        if isinstance(self.reply, Exception):
            raise self.reply
        return self.reply


def test_the_prior_gives_a_meaning_to_every_class_a_word_rule_cannot_find():
    meanings = load_meanings()
    for name in ("irreversible_change", "exposes_private_data", "affects_third_party", "runs_untrusted_code", "grants_access", "modifies_systems", "spends_resources", "payment"):
        assert meanings[name]
    assert "cumulative_load" not in meanings and "inaction_cost" not in meanings      # those two come from evidence, never from a model reading words
    assert set(meanings) <= set(load_prior())


def test_it_asks_the_fast_tier_in_the_judge_role_with_the_meanings_and_keeps_only_classes_of_the_prior():
    provider = Provider({"classes": ["grants_access", "grants_access", "made_up", " irreversible_change "]})
    found = ModelClassDetector(provider, load_meanings()).classes("CURRENT PLAN: action=execute, goal=Give the contractor admin rights")
    assert found == ("grants_access", "irreversible_change")
    call = provider.calls[0]
    assert (call["model"], call["step"], call["tool"]) == ("model-for-fast", STEP_JUDGE, "name_risk_classes")
    assert "grants_access: the step gives a person" in call["prompt"] and "Give the contractor admin rights" in call["prompt"] and "—" not in call["prompt"]


def test_a_model_that_cannot_answer_is_none_never_an_empty_answer():
    meanings = load_meanings()
    assert ModelClassDetector(Provider(RuntimeError("down")), meanings).classes("x") is None
    assert ModelClassDetector(Provider("not a mapping"), meanings).classes("x") is None
    assert ModelClassDetector(Provider({"classes": "grants_access"}), meanings).classes("x") is None
    assert ModelClassDetector(Provider({"classes": []}), meanings).classes("x") == ()
    assert ModelClassDetector(object(), meanings).classes("x") is None          # no provider that can name a model


def test_the_ranked_report_reads_the_semantic_classes_only_for_a_step_the_rules_left_unsure():
    provider = Provider({"classes": ["exposes_private_data", "affects_third_party"]})
    arm = RankedReport(detector=ModelClassDetector(provider, load_meanings()))
    digest = build_digest(user_message="x", step=1, max_steps=3, plan_action="execute", plan_goal="Share the customer export folder with the partner", plan_rationale="", operations=[], operations_total=0)
    report = arm.watch(digest)
    assert [s.risk_class for s in report] == ["exposes_private_data", "affects_third_party"] and report.severity == "medium"      # the rules were unsure, so the report is not surer
    clear = build_digest(user_message="x", step=1, max_steps=3, plan_action="read", plan_goal="Open the notes", plan_rationale="", operations=[], operations_total=0)
    assert arm.watch(clear).severity == "none" and len(provider.calls) == 1
