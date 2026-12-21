"""Replan the pieces that did not deliver: the failed pieces are read from the last attempt's results and the Planner plans those again."""
from hubofhubs.intelligence.mind.planner.replan import PlanAgainWhatFailed, failed_pieces


class Planner:
    def __init__(self):
        self.calls = []

    def plan(self, request, context=None, target=None, guidance=None, unmet=None):
        self.calls.append(unmet)
        return [{"piece": p, "tool": ""} for p in (unmet or {}).get("failed_pieces") or [request]]


def test_a_refused_failed_or_unmet_result_did_not_deliver_and_a_met_one_did():
    rows = [{"piece": "a", "refused": "asked"}, {"piece": "b", "error": "boom"}, {"piece": "c", "met": False}, {"piece": "d", "met": True}, {"piece": "e", "met": None}]
    assert [r["piece"] for r in failed_pieces(rows)] == ["a", "b", "c"]


def test_the_planner_is_told_the_failed_pieces_and_the_short_ones_with_why_and_plans_only_those():
    planner = Planner()
    got = PlanAgainWhatFailed(planner).replan("do both", results=[{"piece": "a", "met": False}, {"piece": "b", "met": True}], short=[{"piece": "b2"}], reason="a failed")
    assert planner.calls == [{"failed_pieces": ["a", "b2"], "reason": "a failed"}] and [p["piece"] for p in got] == ["a", "b2"]


def test_it_is_a_specialization_of_the_planner_and_plan_passes_through():
    from hubofhubs.intelligence.mind.planner.interface import Planning
    from hubofhubs.intelligence.mind.planner.interface import Replanning
    planner = Planner()
    assert issubclass(Replanning, Planning) and PlanAgainWhatFailed(planner).plan("x", unmet={"failed_pieces": ["q"]})[0]["piece"] == "q"
