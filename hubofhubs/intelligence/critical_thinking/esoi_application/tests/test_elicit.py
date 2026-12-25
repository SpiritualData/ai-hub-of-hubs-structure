"""Eliciting the values of a solution's interface: every rule of the Application Question flow, with a scripted ``ask``."""
import json

import pytest

from hubofhubs.intelligence.critical_thinking.esoi_application import certainty as certainty_module
from hubofhubs.intelligence.critical_thinking.esoi_application.tests.standin_scale import StandIn

from hubofhubs.intelligence.critical_thinking.esoi_application.elicit import elicit, elicit_together, interface_of, clarify_first, open_to_experiment, safe_to_act, use_record, what_follows
from hubofhubs.intelligence.critical_thinking.esoi_application.certainty import certainty_from_words

@pytest.fixture(autouse=True)
def stand_in_scale(monkeypatch):
    monkeypatch.setattr(certainty_module, "load_scale", StandIn)      # ESOI's own scale replaces this once its library carries it


INTERFACE = {"solution_id": "plan-a-trip", "application_question": "Where do you want to go, and how many days can you stay?",
             "parameters": [{"name": "days", "what": "how many days", "default": "7"}],
             "inputs": [{"name": "place", "what": "the place to visit", "user_can_supply": True},
                        {"name": "saved_trips", "what": "kept earlier trips", "user_can_supply": False},
                        {"name": "budget", "what": "money to spend", "user_can_supply": True, "optional": True}]}


def scripted(reply, calls=None):
    def ask(prompt):
        if calls is not None:
            calls.append(prompt)
        return reply if isinstance(reply, str) else json.dumps(reply)
    return ask


def test_stated_values_are_taken_and_nothing_is_missing():
    out = elicit("I want to go to Lisbon for 5 days", INTERFACE, scripted({"values": {"place": {"value": "Lisbon", "how": "stated"}, "days": {"value": "5", "how": "stated"}}}))
    assert out["values"]["place"] == {"value": "Lisbon", "source": "stated"} and out["values"]["days"]["source"] == "stated"
    assert out["missing"] == [] and out["question"] == "" and out["drafts"] == []


def test_a_default_is_not_missing_and_the_question_is_trimmed_to_the_missing_clause():
    out = elicit("plan a trip", INTERFACE, scripted({"values": {}, "asked_by": {"place": 1, "days": 2}}))
    assert out["values"]["days"] == {"value": "7", "source": "default"}
    assert out["missing"] == ["place"] and out["question"] == "Where do you want to go?"


def test_what_a_person_says_is_added_to_a_list_that_the_records_fill_in_part():
    calls, face = [], {"solution_id": "s", "parameters": [], "inputs": [{"name": "limits", "what": "hard limits", "prompt": "Any limits?", "optional": True, "many": True}]}
    held = {"limits": "Done by 10 January"}
    out = elicit("no more than 6,000 dollars", face, scripted({"values": {"limits": {"value": "No more than 6,000 dollars", "how": "stated"}}}, calls), known=held)
    assert out["values"]["limits"] == {"value": "Done by 10 January\nNo more than 6,000 dollars", "source": "stated"} and "10 January" not in calls[0]
    same = elicit("all done by 10 January", face, scripted({"values": {"limits": {"value": "All done by 10 January", "how": "stated"}}}), known=held)
    assert same["values"]["limits"]["value"] == "All done by 10 January"
    listed = elicit("no more than 6,000 dollars", face, scripted({"values": {"limits": {"value": ["No more than 6,000 dollars"], "how": "stated"}}}), known=held)
    assert listed["values"]["limits"]["value"].endswith("6,000 dollars")
    for said in ({}, {"limits": {"value": "Nothing noisy", "how": "inferred"}}):
        assert elicit("paint it", face, scripted({"values": said}), known=held)["values"]["limits"] == {"value": "Done by 10 January", "source": "known"}


def test_inputs_the_person_cannot_supply_and_optional_inputs_are_never_asked_for():
    calls = []
    out = elicit("go to Lisbon", INTERFACE, scripted({"values": {"place": {"value": "Lisbon", "how": "stated"}}}, calls))
    assert "saved_trips" not in out["values"] and "saved_trips" not in out["missing"] and "budget" not in out["missing"]
    assert "saved_trips" not in calls[0] and "budget" in calls[0]


def test_known_values_count_and_a_call_is_skipped_when_known_covers_everything():
    calls = []
    out = elicit("anything", INTERFACE, scripted({}, calls), known={"place": "Oslo", "days": "3", "budget": "low"})
    assert calls == [] and out["values"]["place"] == {"value": "Oslo", "source": "known"} and out["missing"] == []


def test_an_inferred_value_is_a_draft_and_so_is_a_stated_one_no_word_of_which_was_said():
    out = elicit("somewhere warm for a week", INTERFACE, scripted({"values": {"place": {"value": "Lisbon", "how": "inferred"}, "days": {"value": "seven", "how": "stated"}}}))
    assert out["values"]["place"]["source"] == "inferred" and out["values"]["days"]["source"] == "inferred"
    assert out["drafts"] == ["days", "place"] and out["missing"] == []


def test_at_most_one_model_call():
    calls = []
    elicit("x", INTERFACE, scripted({"values": {}}, calls))
    assert len(calls) == 1


@pytest.mark.parametrize("reply", ["not json at all", "[]", "", None])
def test_an_unreadable_reply_asks_for_everything_with_the_full_question(reply):
    out = elicit("go somewhere", INTERFACE, scripted(reply or ""))
    assert out["missing"] == ["place"] and out["question"] == INTERFACE["application_question"] and out["drafts"] == []
    assert out["values"]["days"]["source"] == "default"


def test_a_raising_ask_never_raises():
    def broken(prompt):
        raise RuntimeError("down")
    assert elicit("go somewhere", INTERFACE, broken)["question"] == INTERFACE["application_question"]
    assert elicit("go", None, broken)["missing"] == []


def test_certainty_and_unplaced_words_are_reported():
    out = elicit("Lisbon or Porto, I am not sure", INTERFACE, scripted({"values": {"place": {"value": "Lisbon", "how": "stated"}}, "certainty": "Between a few", "unplaced": ["a window seat"]}))
    assert out["certainty"] == 0.5 and out["findings"][0]["kind"] == "unplaced"


def test_a_spec_without_a_question_or_an_interface_is_a_finding_not_an_error():
    bare = {"solution_id": "s", "parameters": [], "inputs": [{"name": "thing", "what": "a thing"}], "application_question": ""}
    out = elicit("hello", bare, scripted({"values": {}}))
    assert out["missing"] == ["thing"] and out["question"] == "" and out["findings"][0]["kind"] == "no_application_question"
    empty = elicit("hello", {"solution_id": "s", "parameters": [], "inputs": [], "application_question": "What?"}, scripted({"values": {}}))
    assert empty["findings"][0]["kind"] == "no_interface"


def test_a_model_that_cannot_say_which_clause_asks_gets_the_full_question():
    out = elicit("plan a trip", INTERFACE, scripted({"values": {}}))
    assert out["question"] == INTERFACE["application_question"]


def test_interface_of_reads_defaults_names_and_the_request_input():
    row = {"solution_id": "s", "parameters": "limit (solutions before their chains, default 5); depth (levels of the chain, default 3).",
           "inputs": "The request; where the consumer's records are kept; optionally one person.", "application_question": "What do you want?"}
    face = interface_of(row)
    assert [(p["name"], p["default"]) for p in face["parameters"]] == [("limit", "5"), ("depth", "3")]
    # nothing is guessed from an input's other words: only the request itself is not the person's to supply, and an item with no prompt is judged by elicit's rule
    assert [i["user_can_supply"] for i in face["inputs"]] == [False, True, True] and face["inputs"][2]["optional"]
    two = interface_of({"parameters": "How many steps are offered (4 when none is given) and how many of them may run ahead (3 when none is given).", "inputs": "None."})
    assert [p["default"] for p in two["parameters"]] == ["4", "3"] and two["inputs"] == []


def test_use_record_keeps_the_answer_per_use_and_uncertainty_stays_open():
    got = elicit("go to Lisbon", INTERFACE, scripted({"values": {"place": {"value": "Lisbon", "how": "stated"}}}))
    record = use_record("plan-a-trip", got["values"], "between a few", "person")
    assert record["values"]["place"] == "Lisbon" and record["sources"]["days"] == "default" and open_to_experiment(record)
    assert (record["certainty"], record["certainty_name"]) == (0.5, "Between a few") and what_follows(record) == "meaning of Between a few"
    assert not open_to_experiment(use_record("plan-a-trip", {"place": "Lisbon"}, "decided", "person"))
    assert use_record("s", {}, 0.75, "person")["certainty_name"] == "Leaning" and open_to_experiment(use_record("s", {}, "0.75", "person"))
    assert use_record("s", {}, "not sure", "person")["certainty"] == 0.0
    for bad in ((0.3, "person"), ("n/a", "person"), ("decided", "robot"), (None, "person")):
        with pytest.raises(ValueError):
            use_record("s", {}, *bad)


def test_an_unseen_ai_draft_has_no_certainty_of_the_person():
    draft = use_record("s", {"place": {"value": "Lisbon", "source": "inferred"}}, "decided", "ai draft")
    assert draft["certainty"] is None and draft["certainty_name"] is None and open_to_experiment(draft) and "Show the draft" in what_follows(draft)


def test_certainty_from_words_reads_a_level_and_fails_closed():
    def said(level):
        return {"level": level, "sureness": {"level": "Leaning"}}
    assert certainty_from_words("probably Lisbon", scripted(said("Leaning"))) == "Leaning"
    assert certainty_from_words("no idea", scripted('```json\n' + json.dumps(said("open")) + '\n```')) == "Open"
    assert certainty_from_words("Lisbon", scripted(said(None))) is None
    assert certainty_from_words("Lisbon", scripted(said("Maybe"))) is None and certainty_from_words("x", scripted("garbage")) is None
    assert certainty_from_words("", scripted(said("Decided"))) is None

    def broken(prompt):
        raise RuntimeError("down")
    assert certainty_from_words("sure", broken) is None


def test_safe_to_act_reads_the_pass_level_and_leaning_is_still_open_to_experiment():
    leaning, decided, guessing = (use_record("s", {}, level, "person") for level in (0.75, 1, 0.25))
    assert safe_to_act(leaning) and safe_to_act(decided) and not safe_to_act(guessing)
    assert open_to_experiment(leaning) and not open_to_experiment(decided)
    assert not safe_to_act(use_record("s", {}, 1, "ai draft"))

    class NoPass(StandIn):
        pass_level = None
    assert not safe_to_act(decided, NoPass())


def test_clarify_first_puts_unseen_drafts_then_the_lowest_certainty_first():
    drafts = use_record("draft", {}, None, "ai draft")
    low, mid, high = (use_record(name, {}, level, "person") for name, level in (("low", 0), ("mid", 0.5), ("high", 1)))
    assert [r["solution_id"] for r in clarify_first([high, mid, drafts, low])] == ["draft", "low", "mid", "high"]


OWN = {"solution_id": "own", "application_question": "What do you want, where are you, how do you work?", "parameters": [],
       "inputs": [{"name": "vision", "what": "the end state", "prompt": "What do you want to achieve?"}, {"name": "state", "what": "where they are", "prompt": "Where are you now?"},
                  {"name": "kept", "what": "earlier quests the system keeps"}]}


def thin_if(*thin):
    return lambda item, value: value not in thin


def test_a_known_value_that_is_too_thin_is_still_asked_and_a_default_is_never_checked():
    calls = []
    out = elicit("x", OWN, scripted({}, calls), known={"vision": "get fit", "state": "I walk twice a week and my knee hurts on stairs"}, sufficient=thin_if("get fit"))
    assert calls == [] and out["missing"] == ["vision"] and out["thin"] == ["vision"] and out["question"] == "What do you want to achieve?"
    assert out["values"]["vision"] == {"value": "get fit", "source": "known"}
    days = elicit("x", INTERFACE, scripted({"values": {"place": {"value": "Lisbon", "how": "stated"}}}), sufficient=lambda item, value: False if value == "7" else True)
    assert days["thin"] == [] and days["values"]["days"]["source"] == "default"


def test_a_check_may_return_a_score_none_or_raise_and_an_optional_item_is_never_asked_for_being_thin():
    scored = elicit_together("x", [OWN], scripted({}), {"own": {"vision": "get fit", "state": "ok"}}, lambda item, value: {"sufficient": False, "score": 0.2})
    assert [(q["name"], q["certainty"]) for q in scored["questions"]] == [("vision", 0.2), ("state", 0.2)]
    assert elicit("x", OWN, scripted({}), known={"vision": "v", "state": "s"}, sufficient=lambda item, value: None)["missing"] == []

    def broken(item, value):
        raise RuntimeError("down")
    out = elicit("x", OWN, scripted({}), known={"vision": "v", "state": "s"}, sufficient=broken)
    assert out["missing"] == [] and out["findings"][0]["kind"] == "sufficiency_check_failed"
    assert elicit("x", INTERFACE, scripted({"values": {"place": {"value": "Lisbon", "how": "stated"}}}), known={"budget": "low"}, sufficient=lambda i, v: False)["thin"] == ["place"]


def test_an_item_with_a_prompt_is_the_persons_and_one_without_is_not_when_the_interface_has_prompts():
    out = elicit("hello", OWN, scripted({"values": {}}))
    assert out["missing"] == ["vision", "state"] and out["question"] == "What do you want to achieve? Where are you now?" and "kept" not in out["values"]
    legacy = {"solution_id": "t", "application_question": "Where to?", "parameters": [], "inputs": [{"name": "place", "what": "the place"}, {"name": "kept", "what": "kept trips", "user_can_supply": False}]}
    assert elicit("hello", legacy, scripted({"values": {}}))["missing"] == ["place"]


def test_interface_of_reads_a_prompt_written_in_quotes_and_guesses_nothing_from_other_words():
    face = interface_of({"solution_id": "s", "parameters": "None.", "inputs": "The request; the place to visit \"Where do you want to go?\"; records the system keeps."})
    assert [(i["name"], i["user_can_supply"], i.get("prompt", "")) for i in face["inputs"]] == [("request", False, ""), ("place_visit", True, "Where do you want to go?"), ("records_system_keeps", True, "")]
    assert elicit("hi", face, scripted({"values": {}}))["missing"] == ["place_visit"]


def test_several_interfaces_are_read_in_one_call_and_asked_together_drafts_then_unknown_then_thin():
    calls = []
    reply = {"values": {"own.state": {"value": "I run twice a week", "how": "inferred"}}}
    out = elicit_together("I run twice a week", [OWN, INTERFACE], scripted(reply, calls), {"own": {"vision": "get fit"}}, lambda item, value: {"sufficient": value != "get fit", "score": 0.3})
    assert len(calls) == 1 and "own.state" in calls[0] and "plan-a-trip.place" in calls[0] and out["model_calls"] == 1
    assert [(q["solution_id"], q["name"], q["reason"]) for q in out["questions"]] == [("own", "state", "draft"), ("plan-a-trip", "", "missing"), ("own", "vision", "thin")]
    assert out["question"] == "Where are you now? " + INTERFACE["application_question"] + " What do you want to achieve?"
    assert elicit_together("x", [OWN], scripted({}, calls), {"own": {"vision": "a plan", "state": "now"}})["questions"] == []
    assert len(calls) == 1      # nothing was open, so nothing was asked of the model


    def down(prompt):
        raise RuntimeError("down")
    assert elicit_together("x", [OWN], down)["questions"][0]["reason"] == "missing"


def test_a_setting_no_parameter_takes_becomes_a_proposed_parameter_once():
    from hubofhubs.intelligence.critical_thinking.esoi_application.elicit import parameter_change
    out = elicit("Lisbon, nothing before 10am", INTERFACE, scripted({"values": {"place": {"value": "Lisbon", "how": "stated"}}, "unplaced": ["nothing before 10am"]}))
    said = next(f["said"] for f in out["findings"] if f["kind"] == "unplaced")
    row = {"solution_id": "plan-a-trip", "parameters": "limit (how many options, default 3)", "inputs": "place (where)"}
    change = parameter_change(row, said, "earliest hour")
    assert change["field"] == "parameters" and change["value"].startswith("limit (how many options, default 3)\nearliest_hour (") and "nothing before 10am" in change["value"]
    assert parameter_change(dict(row, parameters=change["value"]), said, "earliest hour") is None and parameter_change(row, " ") is None
    assert parameter_change(dict(row, parameters="None."), said)["value"].startswith("nothing_before_10am (")


def test_a_value_called_stated_that_the_reader_doubts_is_a_draft():
    def read(sure):
        return elicit("can you plan a trip for me", INTERFACE, scripted({"values": {"place": {"value": "a trip", "how": "stated", "sure": sure}}}))
    assert read(0.5)["drafts"] == ["place"] and read(0.5)["values"]["place"]["source"] == "inferred"
    assert read(0.75)["values"]["place"]["source"] == "stated" and read(None)["values"]["place"]["source"] == "stated"
