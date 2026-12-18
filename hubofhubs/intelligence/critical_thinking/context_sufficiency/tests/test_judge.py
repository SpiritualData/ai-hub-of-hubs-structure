"""Judge whether context is sufficient: the line rule, the verdict, and the check handed to Elicit."""
import pytest

from hubofhubs.intelligence.critical_thinking.context_sufficiency.judge import ScoredAgainstALine, agreement, line_from_cases
from hubofhubs.intelligence.critical_thinking.esoi_application.elicit import elicit


def test_the_line_is_read_from_the_cases_and_not_assumed():
    points = [(54, False), (45, False), (70, True), (75, True), (54, True)]
    line = line_from_cases(points)
    assert line == 54.0 and agreement(points, line) == (4, 5)
    assert line_from_cases([]) == float("inf")


def test_a_scorer_that_states_its_own_verdict_needs_no_line_and_no_line_otherwise_refuses():
    arm = ScoredAgainstALine({"vision": lambda v: {"score": 60, "sufficient": False}, "state": lambda v: 90})
    assert arm.judge({"name": "vision"}, "x") == {"sufficient": False, "score": 0.6}
    with pytest.raises(ValueError):
        arm.judge({"name": "state"}, "x")
    assert ScoredAgainstALine({"state": lambda v: 90}, line=70).judge({"name": "state"}, "x") == {"sufficient": True, "score": 0.9}
    assert ScoredAgainstALine({}).judge({"name": "other"}, "x") == {"sufficient": True, "score": None}


def test_the_judge_is_the_sufficient_check_of_elicit():
    interface = {"solution_id": "own", "application_question": "What do you want?", "parameters": [], "inputs": [{"name": "vision", "what": "the end state", "prompt": "What do you want to achieve?"}]}
    arm = ScoredAgainstALine({"vision": lambda v: len(v.split()) * 20}, line=60)
    thin = elicit("x", interface, lambda p: "{}", known={"vision": "get fit"}, sufficient=arm.judge)
    enough = elicit("x", interface, lambda p: "{}", known={"vision": "run a marathon in under four hours"}, sufficient=arm.judge)
    assert thin["missing"] == ["vision"] and thin["thin"] == ["vision"] and enough["missing"] == []
