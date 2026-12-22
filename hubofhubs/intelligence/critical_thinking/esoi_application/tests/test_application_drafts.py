"""The rules every consumer drafts an application's inputs by (``application_drafts``)."""
import json

import pytest

from hubofhubs.api import Candidate, input_facts, join_values, known_values


def test_the_persons_own_value_wins_and_the_rest_become_options():
    got = join_values({"suggestion": Candidate("4", "ai"), "person": Candidate("2", "person", stated=True), "default": Candidate("2 ", "default")}, {}, {})
    assert got["value"] == "2" and [o["value"] for o in got["options"]] == ["4"]


def test_an_amount_nobody_stated_is_not_filled_and_gets_no_options():
    got = join_values({"suggestion": Candidate("40", "ai"), "known": Candidate("30", "known")}, {"kind": "money", "options": [{"id": "a", "label": "Ten"}, {"id": "b", "label": "Five"}]}, {})
    assert got["value"] == "" and got["options"] == []


def test_a_listed_choice_keeps_only_what_is_on_the_list():
    lists = {"problems": [{"id": "p1", "label": "Late nights"}]}
    got = join_values({}, {"list": "problems", "options": [{"id": "p9"}, {"id": "p1"}]}, lists)
    assert [o["label"] for o in got["options"]] == ["Late nights"] and got["pick"] == "one"


def test_known_values_name_a_block_that_was_given():
    reply = json.dumps({"values": [{"name": "period", "value": "a week", "block": "b1", "stated": True}, {"name": "period", "value": "x", "block": "nope"}, {"name": "other", "value": "y", "block": "b1"}]})
    assert known_values([{"name": "period"}], [{"id": "b1", "label": "Notes", "text": "weekly"}], lambda prompt: reply) == {"period": {"value": "a week", "block": "b1", "stated": True}}


def test_a_partial_reply_is_asked_once_more_and_then_raises_with_what_came():
    calls, into = [], {}

    def ask(prompt):
        calls.append(prompt)
        return json.dumps({"inputs": [{"name": "a", "kind": "fact"}]})
    with pytest.raises(ValueError):
        input_facts({}, "", "", [{"name": "a"}, {"name": "b"}], {}, ask, into)
    assert len(calls) == 2 and "- a:" not in calls[1] and list(into) == ["a"]
