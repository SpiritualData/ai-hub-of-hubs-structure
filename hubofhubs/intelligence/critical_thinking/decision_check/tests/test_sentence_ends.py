"""A title's full stop does not end a sentence; ordinary ends and line breaks do."""
from hubofhubs.intelligence.critical_thinking.decision_check.checks import sentence_of
from hubofhubs.intelligence.critical_thinking.decision_check.remainder import units_of
from hubofhubs.intelligence.critical_thinking.decision_check.sentence_ends import sentences

NOTE = "The only note from Dr. Okafor is dated 24 December. It moves the deadline."


def test_a_title_does_not_end_a_sentence():
    assert sentences(NOTE) == ["The only note from Dr. Okafor is dated 24 December.", "It moves the deadline."]
    assert [u.text for u in units_of(NOTE)] == sentences(NOTE)
    assert sentence_of(NOTE, "24 December") == sentences(NOTE)[0]


def test_ordinary_ends_and_lines_still_end_a_sentence():
    assert sentences("No. It is late, e.g. Friday.\nCall Ana!") == ["No.", "It is late, e.g. Friday.", "Call Ana!"]
