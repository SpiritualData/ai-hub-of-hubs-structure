"""Signals First keeps only what is in an item, copies time and source from it, and never reads another person's private item."""
import json

import pytest

from hubofhubs.api import SignalsFirst

ITEMS = [{"id": "a", "source": "journal", "when": "2026-03-02", "text": "Skipped again\nafter the late shift.", "owner": "me"},
         {"id": "b", "source": "journal", "when": "2026-03-03", "text": "their secret", "owner": "other"}]
REQUEST = {"intent": {"name": "Run"}, "for_person": "me", "problems": [{"id": "p", "description": "Runs are skipped."}], "items": ITEMS}


def reply(**parts):
    return lambda prompt: json.dumps(dict({"signals": [], "missing": []}, **parts))


def test_the_quote_may_cross_a_line_and_the_time_is_the_items():
    got = SignalsFirst(reply(signals=[{"item": 1, "problem": "1", "quote": "again after", "when": "1999-01-01"}])).gather(REQUEST)
    assert [(s["quote"], s["when"], s["private"]) for s in got["context"]] == [("again after", "2026-03-02", True)]


def test_another_persons_item_never_reaches_the_model():
    seen = []
    got = SignalsFirst(lambda prompt: seen.append(prompt) or "{}").gather(REQUEST)
    assert "secret" not in seen[0] and got["withheld"] == 1 and got["unread"] is True


def test_nobody_to_gather_for_reads_only_what_is_shared():
    assert SignalsFirst(reply()).gather(dict(REQUEST, for_person=""))["withheld"] == 2


def test_a_malformed_reply_is_survived():
    got = SignalsFirst(reply(signals=["x", None, {"item": True, "problem": 1, "quote": "again"}], missing={"a": 1})).gather(REQUEST)
    assert got["context"] == [] and got["missing"] == []


def test_no_model_is_an_error_and_not_an_empty_answer():
    with pytest.raises(ValueError):
        SignalsFirst().gather(REQUEST)
