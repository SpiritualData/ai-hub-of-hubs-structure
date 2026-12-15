"""Muscle Memory: the declared operations a request recalls, and nothing for a request no operation serves."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.api import DeclaredOperations, Practicing  # noqa: E402

OPERATIONS = [
    {"name": "events_on_day", "when": "show the events on the calendar for a given day", "examples": ["what is on my schedule tomorrow"],
     "call": {"read": "events", "day": "{day}"}, "parameters": {"day": "a date"}, "response": "events with start time and title", "read_only": True},
    {"name": "create_task", "when": "add a new task to the to do list", "examples": ["remind me to renew the passport"],
     "call": {"write": "tasks.create"}, "parameters": {"title": "text"}, "response": "the id of the created task", "read_only": False},
]


def test_the_arm_satisfies_the_interface():
    assert isinstance(DeclaredOperations(OPERATIONS), Practicing)


def test_the_closest_operation_comes_first_with_its_declared_fields_and_a_why():
    got = DeclaredOperations(OPERATIONS).recall("what is on the calendar tomorrow")
    assert got[0]["name"] == "events_on_day" and got[0]["read_only"] is True and got[0]["call"] == {"read": "events", "day": "{day}"}
    assert set(got[0]) == {"name", "when", "call", "parameters", "response", "read_only", "steps", "repeat", "reply", "lead", "template",
                           "examples", "title", "fields", "question", "questions", "will", "correct", "undo", "follow_up", "score", "why"} and got[0]["score"] > 0


def test_an_unrelated_request_recalls_nothing_and_the_limit_bounds_the_list():
    arm = DeclaredOperations(OPERATIONS)
    assert arm.recall("translate this invoice into French") == []
    assert arm.recall("add a task for tomorrow", limit=0) == [] and len(arm.recall("add a new task for tomorrow calendar", limit=1)) == 1


def test_operations_lists_the_whole_catalog_and_an_empty_declaration_recalls_nothing():
    assert [o["name"] for o in DeclaredOperations(OPERATIONS).operations()] == ["events_on_day", "create_task"]
    assert DeclaredOperations().recall("anything at all") == [] and DeclaredOperations().operations() == []


def test_the_arm_never_runs_an_operation_or_changes_the_declaration():
    calls = []
    declared = [dict(OPERATIONS[0], run=lambda: calls.append(1))]
    DeclaredOperations(declared).recall("what is on the calendar tomorrow")
    assert calls == [] and "run" in declared[0]


def test_body_describe_lists_the_practiced_operations():
    from hubofhubs.api import BodyComposition

    class Quiet:
        def declared(self):
            return []

        def sources(self):
            return []

        def integrations(self, system=""):
            return []

    body = BodyComposition(Quiet(), Quiet(), Quiet(), DeclaredOperations(OPERATIONS))
    described = body.describe()
    assert [o["name"] for o in described["operations"]] == ["events_on_day", "create_task"]
    assert BodyComposition(Quiet(), Quiet(), Quiet()).describe()["operations"] == []
