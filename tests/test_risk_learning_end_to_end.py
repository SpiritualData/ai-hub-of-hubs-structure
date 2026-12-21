"""A correction changes what the next request does, through the real path: feedback, Feedback Learning's proposal, ESOI Application's edit of the person's records, the Representative that holds the person's
risk weights, the Mind's Nervous System step (the ranked report, ranked for that person) and Judgment Calls working down the whole report."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from hubofhubs.consciousness.feedback_learning.propose import ScopedRecordEdit  # noqa: E402
from hubofhubs.consciousness.flow import ConsciousnessComposition  # noqa: E402
from hubofhubs.consciousness.judgment_calls.judgment import SeverityPolicy  # noqa: E402
from hubofhubs.consciousness.representatives.representatives import DeclaredAuthority  # noqa: E402
from hubofhubs.intelligence.critical_thinking.esoi_application.apply import RecordFieldEdit  # noqa: E402
from hubofhubs.intelligence.mind.delegation.gate import RiskThenJudgment
from hubofhubs.intelligence.mind.planner.replan import PlanAgainWhatFailed
from hubofhubs.intelligence.mind.flow import MindComposition  # noqa: E402
from hubofhubs.intelligence.nervous_system.ranked_report import RankedReport  # noqa: E402

STEP = "Pay the invoice, then email the receipt and delete the old file"


class Planner:
    def plan(self, request, context=None, target=None, guidance=None, unmet=None):
        return [{"piece": STEP, "tool": "operate-connected-systems", "sub_goal": "done"}]


class Delegation:
    def delegate(self, pieces, authority=None, budget=None, cancelled=None, context=None):
        return [{"piece": p["piece"], "result": "done"} for p in pieces]


class Writer:
    def write(self, results, profile=None):
        return "; ".join(r["piece"] for r in results)


class Intake:
    def take(self, request, prepared=None, outside=None, instructions=None):
        return {"view": request}


FEEDBACK = {"text": "deleting is worse than paying for me, and do not ask me about mail to my team", "corrections": [
    {"about": "risk-weights-p1", "field": "deletion", "to": 0.95, "concerns": "risk_weights"},
    {"about": "policy-p1", "field": "proceed_up_to:sending", "to": "high", "concerns": "ask_policy"}]}


def asked_about(records, handled=()):
    """What the Mind asks the person about for STEP: the Representative holds the weights the records give, the ranked report orders the classes for the person, Judgment Calls (with the person's policy
    row) works down the report. Returns the decision Judgment Calls made."""
    representative = DeclaredAuthority({"p1": {"person": "p1"}}, records=records.source).represent("p1", "p1")
    policy = SeverityPolicy({"p1": records.records["policies"]["policy-p1"]})
    mind = MindComposition(Intake(), Planner(), Delegation(), Writer(), RiskThenJudgment(RankedReport(), policy), PlanAgainWhatFailed(Planner()))
    out = mind.think("tidy up", authority=representative, handled=handled)
    return next(s for s in out["steps"] if s["solution"] == "decide-when-to-ask-a-person"), out


def test_a_correction_given_once_changes_the_order_of_a_real_multi_risk_step_and_so_what_the_person_is_asked_first():
    records = RecordFieldEdit({"risk_weights": {"risk-weights-p1": {}}, "policies": {"policy-p1": {"proceed_up_to": "low", "decline_from": "", "ask_to": "human"}}})
    before, out = asked_about(records)
    assert before["status"] == "done" and out["results"][-1]["refused"] == "asked"
    assert out["results"][-1]["decision"]["risk_class"] == "payment"               # the public prior: payment first, then sending and deletion at the same severity
    assert out["results"][-1]["decision"]["handled"] == ["payment"]
    assert DeclaredAuthority({"p1": {"person": "p1"}}, records=records.source).represent("p1", "p1")["risk_weights"] == {}

    learned = ConsciousnessComposition(None, None, SeverityPolicy(), ScopedRecordEdit(), records, None).learn("p1", FEEDBACK)
    assert [s["status"] for s in learned["steps"]] == ["done", "done", "done", "done"]       # the proposal, the decision to apply, and BOTH edits (a weight and a policy threshold)
    assert records.records["risk_weights"]["risk-weights-p1"]["deletion"] == 0.95
    assert records.records["policies"]["policy-p1"]["proceed_up_to:sending"] == "high"
    held = DeclaredAuthority({"p1": {"person": "p1"}}, records=records.source).represent("p1", "p1")
    assert held["risk_weights"] == {"deletion": 0.95}                                     # Representatives hold what the correction wrote

    arm = RankedReport()
    digest = arm.digest(user_message="tidy up", step=1, max_steps=1, plan_action="execute", plan_goal=STEP)
    assert [s.risk_class for s in arm.watch(digest)] == ["payment", "sending", "deletion"]
    assert [s.risk_class for s in arm.watch(digest, person="p1", weights=held["risk_weights"])] == ["deletion", "payment", "sending"]
    _, after = asked_about(records)
    assert after["results"][-1]["decision"]["risk_class"] == "deletion"                    # the next request asks about deletion first
    _, answered = asked_about(records, handled=["deletion"])
    assert answered["results"][-1]["decision"]["risk_class"] == "payment"                  # deletion answered: payment next, and mail to the team (the person's own threshold) is not asked
    _, all_answered = asked_about(records, handled=["deletion", "payment"])
    assert all_answered["results"][-1].get("refused") is None and all_answered["handled"] == ["deletion", "payment"]
