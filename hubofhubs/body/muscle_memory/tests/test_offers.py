"""Muscle Memory helpers: narrowing a declared catalog to what the turn's registry can call, and the planner-facing offer note."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.api import DeclaredOperations, available_operations, offer_note  # noqa: E402

OPERATIONS = [
    {"name": "events_on_day", "tools": ["get_events"], "when": "show the events on the calendar for a given day",
     "examples": ["what is on my schedule tomorrow"], "call": "read events", "parameters": {"day": "a date"}, "response": "events of that day",
     "read_only": True},
    {"name": "create_task", "tools": ["create_task", "get_events"], "when": "add a new task to the to do list",
     "examples": ["remind me to renew the passport"], "call": "create task", "parameters": {"title": "text"}, "response": "the id of the task",
     "read_only": False},
    {"name": "search_notes", "when": "find notes mentioning a word", "examples": ["which notes talk about the garden"], "call": "search notes",
     "parameters": {}, "response": "matching notes", "read_only": True},
]


def test_no_registry_keeps_everything():
    assert [o["name"] for o in available_operations(OPERATIONS, None)] == ["events_on_day", "create_task", "search_notes"]


def test_an_operation_is_kept_only_when_every_tool_it_names_is_available():
    got = available_operations(OPERATIONS, ["get_events"])
    assert [o["name"] for o in got] == ["events_on_day", "search_notes"]      # create_task needs create_task too


def test_an_operation_naming_no_tools_is_always_kept():
    assert [o["name"] for o in available_operations(OPERATIONS, [])] == ["search_notes"]


def test_available_operations_copies_rather_than_mutates():
    got = available_operations(OPERATIONS, None)
    got[0]["name"] = "changed"
    assert OPERATIONS[0]["name"] == "events_on_day"


def test_offer_note_is_empty_for_no_fits():
    assert offer_note([]) == ""


def test_offer_note_renders_one_line_per_fit_with_the_call_label():
    fits = DeclaredOperations(OPERATIONS).recall("what is on my schedule tomorrow")
    note = offer_note(fits)
    assert note.startswith("Practiced operations that fit this request")
    assert "- events_on_day: for show the events on the calendar for a given day. Call: read events. The reply contains: events of that day." in note


def test_offer_note_takes_a_different_call_label():
    fits = DeclaredOperations(OPERATIONS).recall("what is on my schedule tomorrow")
    assert "Run: read events." in offer_note(fits, call_label="Run")
