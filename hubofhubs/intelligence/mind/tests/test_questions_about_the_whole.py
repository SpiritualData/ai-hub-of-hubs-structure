"""Which questions about a reply as a whole are asked: only those the request can break, and after a rewrite only what was wrong before."""
from hubofhubs.body.hands.system_operations.words import Passage, Receipt
from hubofhubs.intelligence.mind.one_worker.check import (ABOUT_THE_WHOLE, LEFT_OUT, NO_OFFER, OF_THEIR_LIFE, OVERLOOKED, WRONG_LANGUAGE, about_the_whole, doubted, nothing_of_theirs, still_open)
from hubofhubs.intelligence.mind.request_record import REQUEST, Asked, Finding, RequestRecord

GUIDE = Receipt("guide", "done", passages=(Passage("How to import (https://example.org/guide)", open_to_all=True),))
DIARY = Receipt("read_notes", "done", passages=(Passage("Rest until Friday", where="diary"),))


def record(*receipts, **asked):
    return RequestRecord(Asked("Does it import files?", **asked)).received(receipts)


def test_nothing_of_theirs_is_in_a_request_that_read_only_public_pages():
    assert nothing_of_theirs(record()) and nothing_of_theirs(record(GUIDE))
    assert not nothing_of_theirs(record(GUIDE, DIARY)) and not nothing_of_theirs(record(GUIDE), brief=True)
    assert not nothing_of_theirs(record(GUIDE, specified="They train on Mondays."))
    assert not nothing_of_theirs(record(Receipt("add_task", "done", effect="adds", said="It is on the list.")))
    assert not nothing_of_theirs(record(Receipt("read_notes", "done", said="Their diary is empty.")))


def test_what_only_their_life_can_make_wrong_is_not_asked_where_none_of_it_is_known():
    assert set(about_the_whole("Any reply")) == set(ABOUT_THE_WHOLE)
    assert set(about_the_whole("Any reply", nothing_known=True)) == set(ABOUT_THE_WHOLE) - set(OF_THEIR_LIFE)


def test_a_rewrite_is_asked_what_was_wrong_before_and_whether_something_is_left_out():
    claims, fresh = about_the_whole("Any reply"), record(GUIDE)
    assert still_open(claims, fresh) == claims
    faulted = fresh.version("Any reply", (Finding(REQUEST, NO_OFFER),))
    assert set(still_open(claims, faulted)) == {LEFT_OUT, NO_OFFER} and OVERLOOKED not in still_open(claims, faulted)


def test_the_language_is_judged_by_what_was_said_and_never_by_the_records():
    seen = {}

    class Judge:
        def judge(self, task, claims, evidence, ask):
            seen.update({claim: evidence for claim in claims})
            return {at: {"fails": False} for at in range(len(claims))}

    asked = about_the_whole("Any reply")
    assert doubted(record(DIARY), "Any reply", (), Judge(), lambda prompt: "", asked) == []
    assert "Rest until Friday" in seen[asked[LEFT_OUT]] and "Rest until Friday" not in seen[asked[WRONG_LANGUAGE]] and "Does it import files?" in seen[asked[WRONG_LANGUAGE]]
