"""Critical Thinking turns each solution a request concerns into a structured use: it asks only for what the request leaves out and keeps the answer per use."""
import json

import pytest

from hubofhubs.intelligence.critical_thinking.esoi_application import certainty as certainty_module
from hubofhubs.intelligence.critical_thinking.esoi_application.tests.standin_scale import StandIn

from hubofhubs.intelligence.critical_thinking.flow import CriticalThinkingComposition

@pytest.fixture(autouse=True)
def stand_in_scale(monkeypatch):
    monkeypatch.setattr(certainty_module, "load_scale", StandIn)


INTERFACE = {"solution_id": "plan-a-trip", "application_question": "Where do you want to go, and how many days can you stay?",
             "parameters": [{"name": "days", "what": "how many days", "default": "7"}], "inputs": [{"name": "place", "what": "the place", "user_can_supply": True}]}
BRIEFS = {"solutions": [{"solution_id": "plan-a-trip", "interface": INTERFACE}, {"solution_id": "other", "interface": {"parameters": [], "inputs": []}}]}
CONSIDERED = {"findings": [{"solution_id": "plan-a-trip", "applies": True}, {"solution_id": "other", "applies": True}]}


def flow():
    return CriticalThinkingComposition(None, None, None, None, None, None)


def test_a_missing_value_gives_the_trimmed_question_and_no_record():
    ask = lambda prompt: json.dumps({"values": {}, "asked_by": {"place": 1}})
    out = flow().apply_to_request("plan a trip", CONSIDERED, BRIEFS, ask)
    assert out["questions"] == [{"solution_id": "plan-a-trip", "question": "Where do you want to go?"}]
    assert out["applications"][0]["record"] is None and len(out["applications"]) == 1


def test_a_complete_uncertain_answer_is_recorded_and_open_to_experiment():
    ask = lambda prompt: json.dumps({"values": {"place": {"value": "Lisbon", "how": "stated"}}, "certainty": "Open"})
    out = flow().apply_to_request("maybe Lisbon", CONSIDERED, BRIEFS, ask)
    assert out["applications"][0]["record"]["certainty"] == 0.0 and out["open_to_experiment"] == ["plan-a-trip"] and out["questions"] == []


def test_questions_are_asked_least_clear_first():
    briefs = {"solutions": [{"solution_id": "a", "interface": INTERFACE}, {"solution_id": "b", "interface": INTERFACE}]}
    considered = {"findings": [{"solution_id": "a", "applies": True}, {"solution_id": "b", "applies": True}]}
    replies = iter([{"values": {}, "certainty": "Leaning", "asked_by": {"place": 1}}, {"values": {}, "certainty": "Guessing", "asked_by": {"place": 1}}])
    out = flow().apply_to_request("trip", considered, briefs, lambda prompt: json.dumps(next(replies)))
    assert [q["solution_id"] for q in out["questions"]] == ["b", "a"]
