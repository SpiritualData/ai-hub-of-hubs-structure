"""Critical data: a goal is not met while data the answer depends on was declared and not consulted, and a request that declares nothing is unchanged."""
from hubofhubs.the_intelligence.critical_thinking.goal_completion import critical_data, stop_rule
from hubofhubs.the_intelligence.critical_thinking.goal_completion.goal_completion import EvidenceStandard, IndependentReview

DEPENDENT = {"text": "Eighty-five goals are done.", "critical_data": [{"source": "waiting-on-people", "why": "who waits on a person", "consulted": False}]}


def test_an_unread_declared_source_leaves_the_goal_open_and_is_named():
    verdict = EvidenceStandard().check("who is blocking", "", DEPENDENT)
    assert verdict["met"] is False and "waiting-on-people" in verdict["reason"]


def test_a_read_declared_source_or_none_declared_changes_nothing():
    arm = EvidenceStandard()
    assert arm.check("g", "", {"text": "x", "critical_data": [{"source": "a", "consulted": True}]})["met"] is True
    assert arm.check("g", "", {"text": "x", "critical_data": []})["met"] is True
    assert arm.check("g", "", {"text": "x"})["met"] is True
    assert arm.check("g", "", {"text": "x", "critical_data": "malformed"})["met"] is True


def test_the_answer_must_address_the_request_when_the_check_says_it_does_not():
    assert EvidenceStandard().check("g", "", {"text": "x", "answers_request": False, "missing": "who"})["met"] is False
    assert EvidenceStandard().check("g", "", {"text": "x", "answers_request": None})["met"] is True


def test_the_stop_decision_continues_by_naming_the_unread_source_and_asks_when_it_cannot_be_read():
    history = {"iterations": [{"verdict": False, "outcome": DEPENDENT, "changed": 0}], "metric": None}
    decision = stop_rule.decide(history)
    assert decision["decision"] == "continue" and decision["code"] == "critical_unread" and decision["untried"] == ["waiting-on-people"]
    unreadable = {"iterations": [{"verdict": False, "outcome": {"text": "x", "critical_data": [{"source": "waiting-on-people", "consulted": False, "unreadable": True}]}, "changed": 0}]}
    assert stop_rule.decide(unreadable)["decision"] == "ask"
    assert IndependentReview().decide_stop(history)["code"] == "critical_unread"


def test_the_helpers_read_structure_only():
    assert critical_data.unread_sources(["a", {"source": "b", "consulted": True}, {"nothing": 1}]) == ["a"]
    assert critical_data.unread_sources(None) == []
