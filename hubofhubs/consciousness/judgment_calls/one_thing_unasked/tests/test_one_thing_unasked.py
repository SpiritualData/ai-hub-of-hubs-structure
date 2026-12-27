"""One thing is offered, whole, or none is; what they did with earlier offers reaches the choice."""
import json

from hubofhubs.consciousness.judgment_calls.one_thing_unasked.choosing import OneCallOverTheirDays

WHOLE = {"say": "Bring three bowls to the landlord at 15:00.", "why": "You meet today, and they have not seen your work.", "offer": "Pick the three", "ask": "Which three bowls should I bring to the landlord at three?"}


def offered(reply, around="Mon (today): 15:00 Meet the landlord", **more):
    asked = []
    said = OneCallOverTheirDays().offer(around, "Monday, 08:10", lambda prompt: asked.append(prompt) or reply, **more)
    return said, asked


def test_a_whole_offer_is_given_as_it_is():
    said, asked = offered(json.dumps(WHOLE))
    assert said == {**WHOLE, "noticed": [], "look_up": [], "quiet": ""} and "15:00 Meet the landlord" in asked[0] and "Monday, 08:10" in asked[0]


def test_part_of_an_offer_or_none_is_quiet():
    for reply in (json.dumps({**WHOLE, "why": ""}), json.dumps({**WHOLE, "offer": "x" * 80}), json.dumps({"quiet": "a free day"}), "no idea", ""):
        said, _ = offered(reply)
        assert said["quiet"] and not said["say"]


def test_nothing_around_them_costs_no_call():
    said, asked = offered(json.dumps(WHOLE), around=" ")
    assert said["quiet"] and asked == []


def test_what_they_did_with_earlier_offers_is_told():
    _, asked = offered(json.dumps(WHOLE), earlier=[{"at": "2026-01-04", "say": "Sort the shed", "outcome": "passed"}])
    assert "Sort the shed (they put it aside)" in asked[0]


def test_what_was_noticed_is_given_also_when_nothing_is_offered():
    said, _ = offered(json.dumps({"noticed": ["You sold more each month.", "x" * 901, 3], "quiet": "a free day"}))
    assert said["noticed"] == ["You sold more each month.", "3"] and said["quiet"]


def test_at_most_two_questions_to_the_web_come_with_what_was_noticed():
    said, _ = offered(json.dumps({**WHOLE, "look_up": ["How much may a runner add in a week?", "", "What is the tax?", "A third?"]}))
    assert said["look_up"] == ["How much may a runner add in a week?", "What is the tax?"]


def test_an_answer_that_cannot_be_read_is_asked_for_once_more():
    replies, asked = ['{"noticed": ["Ask: "How much?""]}', json.dumps({**WHOLE, "noticed": ["You sold more."]})], []
    said = OneCallOverTheirDays().offer("Mon", "Monday, 08:10", lambda prompt: asked.append(prompt) or replies[len(asked) - 1])
    assert said["say"] == WHOLE["say"] and said["noticed"] == ["You sold more."] and len(asked) == 2 and "could not be read" in asked[1]
