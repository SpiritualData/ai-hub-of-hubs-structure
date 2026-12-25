"""The record of a request keeps the person's words, what was read and done, and the best version of the reply."""
from hubofhubs.api import Asked, Finding, Passage, Receipt, RequestRecord


def test_every_step_is_shown_the_words_beside_their_meaning_and_who_wrote_what_was_read():
    record = RequestRecord(Asked("How many words have I got so far?"), meaning="Count the words of the chapter file.")
    record = record.received((Receipt("search_notes", "done", passages=(Passage("The deadline moved to 3 Nov.", where="note", written_by="the person", written_on="2026-10-28"),)),))
    view = record.view()
    assert "How many words have I got so far?" in view and "which decide" in view and "written by the person" in view and "Nothing arrived with this message." in view


def test_a_failed_read_and_a_partial_read_are_not_an_empty_one_until_a_later_read_makes_them_good():
    record = RequestRecord(Asked("which cost most?"))
    record = record.received([Receipt("search_entries", "failed", why="the index did not answer"), Receipt("read_entries", "done", passages=(Passage("a"),), total=2)])
    assert [r.operation for r in record.not_read()] == ["search_entries", "read_entries"]
    assert "not the same as finding nothing" in record.view() and "1 of 2" in record.view()
    record = record.received((Receipt("read_entries", "done", passages=(Passage("a"), Passage("b")), total=2),))
    assert [r.operation for r in record.not_read()] == ["search_entries"]


def test_the_reply_accounts_for_what_was_changed_waits_or_was_handed_on_and_for_what_did_not_happen():
    record = RequestRecord(Asked("add a field and export it"))
    record = record.received([Receipt("add_field", "done", effect="changes", said="Run Log has a text field Weather."),
                        Receipt("hand_on", "refused", effect="hands_on", why="no environment is connected")])
    assert [r.operation for r in record.changed()] == ["add_field"] and [r.operation for r in record.not_done()] == ["hand_on"]


def test_a_shorter_rewrite_that_loses_the_answer_is_not_sent():
    record = RequestRecord(Asked("I just finished ordering the wax. What next?"))
    record = record.version("Thanks. Next: run the interviews, due 27 December.", [Finding("form", "five sentences, not three")])
    record = record.version("Your records still show the order as open.", [Finding("request", "does not say what to focus on next")])
    record = record.version("Next: run the interviews.", None)      # never checked, so it cannot win
    assert record.reply().text.startswith("Thanks.")


def test_of_two_equal_versions_the_first_stands():
    record = RequestRecord(Asked("x"))
    record = record.version("a", [])
    record = record.version("b", [])
    assert record.reply().text == "a" and RequestRecord(Asked("x")).reply() is None


def test_what_is_known_of_their_context_is_shown_also_where_the_conversation_is_on_no_subject():
    assert "It rains here." in RequestRecord(Asked("Shall I go out?", about="It rains here.")).view()
    assert "WHERE THEY ARE" not in RequestRecord(Asked("Shall I go out?")).view()
