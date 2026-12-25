"""Choose who answers a pending input, on forty real asks (evaluation/who_answers/cases.json): each is settled the way the record says it should have been, and the fixed rule that asks
everyone an open question settles only the ones that were only a person's to answer."""
import json
from pathlib import Path

import pytest

from hubofhubs.consciousness.ai_session_experience.who_answers.answerers import AskEveryPerson, ByWhatOnlyAPersonHolds

CASES = json.loads((Path(__file__).resolve().parents[5] / "evaluation" / "who_answers" / "cases.json").read_text(encoding="utf-8"))
BY = {c["id"]: c for c in CASES}


def settled(arm, case):
    got = arm.choose(case["args"]["pending"])
    return {key: got[key] for key in case["expect"]}


@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_each_real_ask_is_settled_the_way_the_record_says(case):
    assert settled(ByWhatOnlyAPersonHolds(), case) == case["expect"]


def test_the_forty_cases_hold_the_four_classes_the_records_show():
    ways = [c["kind"] for c in CASES]
    assert len(CASES) == 40 and {w: ways.count(w) for w in set(ways)} == {"only-a-person": 7, "confirm-default": 7, "never-ask": 14, "offer-buttons": 12}


def test_asking_everyone_is_right_only_where_only_a_person_can_answer():
    right = [c["id"] for c in CASES if settled(AskEveryPerson(), c) == c["expect"]]
    assert sorted(right) == sorted(c["id"] for c in CASES if c["kind"] == "only-a-person") and len(right) == 7


def test_what_only_a_person_holds_goes_to_the_person_with_no_default_standing_in():
    for ident, held in (("who-r06", "money"), ("who-r07", "verdict"), ("who-r10", "credential"), ("who-r23", "reflection"), ("who-r40", "policy")):
        got = ByWhatOnlyAPersonHolds().choose(BY[ident]["args"]["pending"])
        assert (got["answerer"], got["way"], got["ask"], got["mode"]) == ("human", "only-a-person", True, "open-question"), (ident, held)


def test_a_confirmed_default_goes_to_the_representative_only_when_it_is_reversible_free_and_internal():
    arm = ByWhatOnlyAPersonHolds()
    assert arm.choose(BY["who-r11"]["args"]["pending"])["answerer"] == "ai-representative" and arm.choose(BY["who-r11"]["args"]["pending"])["ask"] is False
    spends = arm.choose(BY["who-r08"]["args"]["pending"])      # it touches money, so one tap of the person
    assert (spends["answerer"], spends["way"], spends["ask"], spends["mode"]) == ("human", "confirm-default", True, "confirm-card")


def test_buttons_come_from_the_named_alternatives_and_a_pass_where_the_ai_has_a_default():
    arm = ByWhatOnlyAPersonHolds()
    assert arm.choose(BY["who-r04"]["args"]["pending"])["buttons"] == 4      # three ratios and a pass that lets the AI default stand
    assert arm.choose(BY["who-r39"]["args"]["pending"])["buttons"] == 3      # three operations, no default to stand


def test_a_standing_answer_the_representative_holds_settles_the_input_without_asking():
    arm = ByWhatOnlyAPersonHolds()
    pending = {"name": "tie default", "kind": "policy"}
    assert arm.choose(pending)["answerer"] == "human"
    held = arm.choose(pending, context={"standing": ["tie default"]})
    assert (held["answerer"], held["way"], held["ask"]) == ("ai-representative", "never-ask", False)


def test_consciousness_asks_the_representative_for_the_standing_answers_before_choosing():
    from hubofhubs.consciousness.flow import ConsciousnessComposition

    class Representative:
        def represent(self, representative="", person=""):
            return {"preferences": {"standing_answers": ["tie default"]}}
    composition = ConsciousnessComposition(Representative(), None, None, None, None, None, who=ByWhatOnlyAPersonHolds())
    pending = {"name": "tie default", "kind": "policy"}
    assert composition.who_answers(pending, "p1")["answer"]["answerer"] == "ai-representative"
    assert composition.who_answers({"name": "dollar cap", "kind": "money"}, "p1")["answer"]["answerer"] == "human"


def test_the_session_puts_an_input_to_the_person_only_when_the_chooser_says_a_person_answers_it():
    from hubofhubs.consciousness.ai_session_experience.flow import AiSessionExperienceComposition
    session = AiSessionExperienceComposition(None, None, None, who=ByWhatOnlyAPersonHolds())
    assert session.put_to_person({"name": "dollar cap", "kind": "money"}, "p1")["answer"]["ask"] is True
    assert session.put_to_person({"name": "dollar cap", "kind": "money"}, "p1", standing=["dollar cap"])["answer"]["ask"] is False


def test_a_default_that_cannot_be_undone_costs_something_or_reaches_others_is_never_applied_unseen():
    for stated in ({"reversible": False}, {"free": False}, {"reaches_others": True}):
        for settled in ({"declared_default": True}, {"kind": "setting", "default": True}, {"person_supplied": False, "default": True}):
            got = ByWhatOnlyAPersonHolds().choose({"name": "recipients", **settled, **stated})
            assert got["answerer"] == "human" and got["ask"] and got["mode"] == "confirm-card", (stated, settled, got)
    assert not ByWhatOnlyAPersonHolds().choose({"name": "retries", "declared_default": True})["ask"]
