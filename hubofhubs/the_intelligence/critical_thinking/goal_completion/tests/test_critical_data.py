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


def test_a_source_is_declared_only_when_both_views_name_it_and_nothing_is_declared_without_a_menu_or_on_an_outage():
    menu = [{"id": "waiting-on-people", "what": "asks that wait on a person"}, {"id": "calendar", "what": "events"}]

    def both(prompt):
        return '{"needed": ["waiting-on-people", "invented"]}' if "WITHOUT reading" in prompt else '{"about": ["waiting-on-people", "calendar"]}'
    named = critical_data.declare("who is blocked?", menu, both)
    assert [i["source"] for i in named] == ["waiting-on-people"] and named[0]["consulted"] is False
    assert critical_data.declare("when is the page due?", menu, lambda prompt: '{"needed": [], "about": ["waiting-on-people"]}') == []      # one view alone does not declare it
    assert critical_data.declare("anything", [], lambda prompt: "must not be called") == []

    def outage(prompt):
        raise RuntimeError("down")
    assert critical_data.declare("who is blocked?", menu, outage) == []


def test_the_answer_judgment_is_structured_and_an_unusable_reply_is_not_judged():
    assert critical_data.judge_answer("who", "figures", lambda p: '{"answers_request": false, "missing": "who is blocking"}') == {"answers_request": False, "missing": "who is blocking"}
    assert critical_data.judge_answer("who", "Zee", lambda p: '{"answers_request": true}')["answers_request"] is True
    assert critical_data.judge_answer("who", "Zee", lambda p: "no idea")["answers_request"] is None
    assert critical_data.judge_answer("who", "", lambda p: '{"answers_request": true}')["answers_request"] is None
