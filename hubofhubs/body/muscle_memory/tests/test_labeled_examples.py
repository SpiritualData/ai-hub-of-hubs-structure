"""Muscle Memory: recall by nearest labeled example, through a search the consumer supplies."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.api import LabeledExamples, Practicing, examples_of  # noqa: E402

OPERATIONS = [
    {"name": "events_on_day", "when": "show the events on the calendar for a given day", "examples": ["what is on my schedule tomorrow"],
     "call": {"read": "events", "day": "{day}"}, "parameters": {"day": "a date"}, "response": "events with start time and title", "read_only": True},
    {"name": "create_task", "when": "add a new task to the to do list", "examples": ["remind me to renew the passport", "add a task to book the dentist"],
     "call": {"write": "tasks.create"}, "parameters": {"title": "text"}, "response": "the id of the created task", "read_only": False},
]


def fixed_search(hits):
    def search(request, k):
        return hits
    return search


def test_the_arm_satisfies_the_interface():
    assert isinstance(LabeledExamples(OPERATIONS, search=fixed_search([])), Practicing)


def test_with_no_search_recall_is_empty_and_never_raises():
    assert LabeledExamples(OPERATIONS).recall("anything") == []


def test_a_search_that_raises_recalls_nothing():
    def broken(request, k):
        raise RuntimeError("store unreachable")

    assert LabeledExamples(OPERATIONS, search=broken).recall("anything") == []


def test_the_nearest_example_wins_with_its_declared_fields_and_a_why_naming_the_example():
    hits = [{"operation": "events_on_day", "example": "what's on my schedule tomorrow", "score": 0.9}]
    got = LabeledExamples(OPERATIONS, search=fixed_search(hits)).recall("what's happening tomorrow")
    assert len(got) == 1 and got[0]["name"] == "events_on_day" and got[0]["read_only"] is True
    assert got[0]["why"] == 'nearest in meaning to the labeled example "what\'s on my schedule tomorrow"'
    assert set(got[0]) == {"name", "when", "call", "parameters", "response", "read_only", "steps", "repeat", "reply", "lead", "template",
                           "examples", "title", "fields", "question", "questions", "will", "correct", "undo", "follow_up", "documentation", "variables", "score", "why"}


def test_a_hit_below_the_floor_is_dropped():
    hits = [{"operation": "events_on_day", "example": "what is on my schedule tomorrow", "score": 0.1}]
    assert LabeledExamples(OPERATIONS, search=fixed_search(hits)).recall("anything") == []
    assert len(LabeledExamples(OPERATIONS, search=fixed_search(hits), floor=0.05).recall("anything")) == 1


def test_a_hit_for_an_operation_not_in_the_declaration_is_dropped():
    hits = [{"operation": "unknown_operation", "example": "do a thing", "score": 0.95}]
    assert LabeledExamples(OPERATIONS, search=fixed_search(hits)).recall("anything") == []


def test_only_the_best_example_of_each_operation_is_kept_and_the_limit_bounds_the_list():
    hits = [{"operation": "create_task", "example": "remind me to renew the passport", "score": 0.4},
            {"operation": "create_task", "example": "add a task to book the dentist", "score": 0.85},
            {"operation": "events_on_day", "example": "what is on my schedule tomorrow", "score": 0.6}]
    got = LabeledExamples(OPERATIONS, search=fixed_search(hits)).recall("anything")
    assert [item["name"] for item in got] == ["create_task", "events_on_day"]
    assert got[0]["why"].endswith('"add a task to book the dentist"')
    assert len(LabeledExamples(OPERATIONS, search=fixed_search(hits)).recall("anything", limit=1)) == 1
    assert LabeledExamples(OPERATIONS, search=fixed_search(hits)).recall("anything", limit=0) == []


def test_the_arm_never_runs_an_operation_or_changes_the_declaration():
    calls = []
    declared = [dict(OPERATIONS[0], run=lambda: calls.append(1))]
    hits = [{"operation": "events_on_day", "example": "what is on my schedule tomorrow", "score": 0.9}]
    LabeledExamples(declared, search=fixed_search(hits)).recall("tomorrow's schedule")
    assert calls == [] and "run" in declared[0]


def test_operations_lists_the_whole_catalog():
    assert [o["name"] for o in LabeledExamples(OPERATIONS).operations()] == ["events_on_day", "create_task"]
    assert LabeledExamples().operations() == []


def test_examples_of_carries_when_and_every_example_once_per_operation():
    got = examples_of(OPERATIONS)
    assert {"operation": "events_on_day", "example": "show the events on the calendar for a given day"} in got
    assert {"operation": "events_on_day", "example": "what is on my schedule tomorrow"} in got
    assert sum(item["operation"] == "create_task" for item in got) == 3     # when + two examples
    assert examples_of([]) == []


def test_a_confirmation_keeps_the_one_candidate_the_model_names_and_fails_closed():
    from hubofhubs.body.muscle_memory.labeled_examples import LabeledExamples, confirm_by_model
    operations = [{"name": "read_day", "when": "what is planned for a day", "examples": ["what is on today"]},
                  {"name": "add_item", "when": "add an item to a day", "examples": ["add lunch at noon"]}]
    hits = [{"operation": "read_day", "example": "what is on today", "score": 0.74}, {"operation": "add_item", "example": "add lunch at noon", "score": 0.73}]
    def arm(reply):
        return LabeledExamples(operations, search=lambda request, k: hits, confirm=confirm_by_model(lambda prompt: reply))
    assert [row["name"] for row in arm('{"operation": "add_item", "confidence": 0.95}').recall("pencil in a walk", 3)] == ["add_item"]
    assert arm('{"operation": "", "confidence": 0.99}').recall("tell me a story", 3) == []
    assert arm('{"operation": "add_item", "confidence": 0.4}').recall("pencil in a walk", 3) == []          # not sure enough is none
    assert arm('{"operation": "delete_everything", "confidence": 0.99}').recall("pencil in a walk", 3) == []  # not a candidate is none
    assert arm("no json here").recall("pencil in a walk", 3) == []                                            # an unread reply confirms nothing
    def boom(prompt):
        raise RuntimeError("down")
    assert LabeledExamples(operations, search=lambda request, k: hits, confirm=confirm_by_model(boom)).recall("pencil in a walk", 3) == []


def test_recall_ranks_through_voted_examples_so_one_lucky_example_does_not_win():
    from hubofhubs.api import VotedExamples
    operations = [{"name": "steady", "when": "a steady operation", "examples": ["one", "two", "three"]},
                  {"name": "lucky", "when": "a lucky operation", "examples": ["four", "five", "six"]}]
    hits = [{"operation": "lucky", "example": "four", "score": 0.9}, {"operation": "lucky", "example": "five", "score": 0.2},
            {"operation": "lucky", "example": "six", "score": 0.2},
            {"operation": "steady", "example": "one", "score": 0.7}, {"operation": "steady", "example": "two", "score": 0.7},
            {"operation": "steady", "example": "three", "score": 0.7}]
    got = LabeledExamples(operations, search=fixed_search(hits)).recall("anything", 2)
    assert [row["name"] for row in got] == ["steady", "lucky"]          # a single best example would have ranked lucky first
    voted = VotedExamples([{"label": h["operation"], "example": h["example"]} for h in hits],
                          search=lambda request, k: [{"label": h["operation"], "example": h["example"], "score": h["score"]} for h in hits])
    assert [row["label"] for row in voted.nearest("anything", 2)] == [row["name"] for row in got]
    assert [row["score"] for row in got] == [row["score"] for row in voted.nearest("anything", 2)]


def test_the_ranking_arm_is_a_constructor_argument_and_the_default_is_the_voted_arm():
    from hubofhubs.api import NearestExample
    operations = [{"name": "steady", "when": "a steady operation", "examples": ["one", "two", "three"]},
                  {"name": "lucky", "when": "a lucky operation", "examples": ["four", "five", "six"]}]
    hits = [{"operation": "lucky", "example": "four", "score": 0.9}, {"operation": "lucky", "example": "five", "score": 0.2},
            {"operation": "lucky", "example": "six", "score": 0.2},
            {"operation": "steady", "example": "one", "score": 0.7}, {"operation": "steady", "example": "two", "score": 0.7},
            {"operation": "steady", "example": "three", "score": 0.7}]
    assert [r["name"] for r in LabeledExamples(operations, search=fixed_search(hits)).recall("anything", 2)] == ["steady", "lucky"]
    nearest = LabeledExamples(operations, search=fixed_search(hits), ranking=NearestExample).recall("anything", 2)
    assert [r["name"] for r in nearest] == ["lucky", "steady"] and nearest[0]["score"] == 0.9      # the single best example ranks the operation


def test_leave_out_keeps_a_request_from_being_answered_by_its_own_example():
    hits = [{"operation": "events_on_day", "example": "what is on my schedule tomorrow", "score": 1.0}, {"operation": "create_task", "example": "add a task", "score": 0.4}]
    arm = LabeledExamples(OPERATIONS, search=fixed_search(hits))
    assert arm.recall("What is on my schedule tomorrow", 1)[0]["name"] == "events_on_day"
    assert arm.recall("What is on my schedule tomorrow", 1, leave_out=["what is on my  schedule tomorrow"])[0]["name"] == "create_task"
