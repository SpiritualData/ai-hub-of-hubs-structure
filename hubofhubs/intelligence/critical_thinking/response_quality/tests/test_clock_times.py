"""A clock time is one moment however it is written, so a reply that restates the evidence's times on the other clock keeps its sentences."""
from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import clock_times, strip_unsupported

EVIDENCE = "Tuesday 2030-03-12\n07:00-08:30 Long walk\n12:00-13:00 Write the outline\n15:00-16:00 Class\nNot placed: Reply to letters"


def minutes(text):
    return [moment for _, _, moment, _ in clock_times(text)]


def test_twelve_and_twenty_four_hour_forms_are_the_same_moment():
    assert minutes("15:00") == minutes("3:00 PM") == minutes("3 pm") == [15 * 60]
    assert minutes("3:00 to 4:00 PM") == [15 * 60, 16 * 60]
    assert minutes("12:00 to 1:00 PM") == [12 * 60, 13 * 60]
    assert minutes("11:00 to 1:00 PM") == [11 * 60, 13 * 60]
    assert minutes("12:30 am") == [30] and minutes("12 pm") == [12 * 60]
    assert minutes("in 3 days, chapter 4") == []          # a bare number is not a time


def test_a_reply_that_restates_times_on_the_other_clock_keeps_every_line():
    reply = "You have three items:\n\n- 7:00 to 8:30 AM: Long walk\n- 12:00 to 1:00 PM: Write the outline\n- 3:00 to 4:00 PM: Class\nOne is not placed."
    assert strip_unsupported(reply, EVIDENCE) == (reply, [])
    assert strip_unsupported("Class runs 15:00 to 16:00.\nThen rest.", "3:00 PM to 4:00 PM Class") == ("Class runs 15:00 to 16:00.\nThen rest.", [])


def test_a_time_the_evidence_does_not_hold_is_still_cut():
    reply = "You have two items:\n- 3:00 to 4:00 PM: Class\n- 9:00 to 9:45 PM: Dinner"
    kept, dropped = strip_unsupported(reply, EVIDENCE)
    assert "Dinner" not in kept and "Class" in kept and dropped


def test_a_time_converted_between_two_named_zones_is_supported_and_any_other_time_is_not():
    asked = "a supplier in dubai wants to call at 6pm their time on wednesday. what time is that for me?\ntime zone: Asia/Kolkata"
    right = "That is 7:30 PM for you on Wednesday. India is 1.5 hours ahead of Dubai (UTC+5:30 and UTC+4)."
    assert strip_unsupported(right, asked) == (right, [])
    assert strip_unsupported("I can help with that.\nThat is 8:15 PM for you.", asked)[0] == "I can help with that."
    assert strip_unsupported("I can help with that.\nThat is 7:30 PM for you.", "a call at 6pm on wednesday")[0] == "I can help with that."      # no zones named, nothing to convert
