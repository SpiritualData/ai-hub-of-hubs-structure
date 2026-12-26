"""A doubted remark beside the point of a list item is left out; anything that may be what was asked is written again."""
from hubofhubs.intelligence.mind.request_flow import without_side_remarks
from hubofhubs.intelligence.mind.request_record import REQUEST, TRUTH, Finding, Version

REPLY = "Goals and habits are yours to do.\n\n- **Goal:** one thing to finish. You mark it done once. It has a day.\n- **Habit:** something you repeat."


def left(words, text=REPLY, about=TRUTH):
    return without_side_remarks(Version(text, (Finding(about, "The record does not show this", words),), True))


def test_a_side_remark_is_left_out_and_the_rest_stands():
    assert left("You mark it done once.") == REPLY.replace(" You mark it done once.", "")
    assert left("It has a day.") == REPLY.replace(" It has a day.", "")


def test_a_paragraph_loses_only_the_remark():
    assert left("Everything builds on it.", "Start a quest. Everything builds on it.\n\n1. Open it.") == "Start a quest.\n\n1. Open it."
    assert left("It builds up.", "Start a quest. It builds up. Then rest.") == "Start a quest. Then rest."


def test_what_may_be_the_answer_is_never_left_out():
    assert left("Goals and habits are yours to do.") == ""                                   # the point of its paragraph
    assert left("**Goal:** one thing to finish.") == left("**Habit:** something you repeat.") == ""      # the point of its item
    assert left("You spent 340.", "- **Launch:** over the cap. You spent 340.") == ""        # a figure
    assert left("Tap Add.", "1. Open Today. Tap Add.") == ""                                 # a step
    assert left("You mark it done once.", about=REQUEST) == "" and left("Not in it.") == ""
