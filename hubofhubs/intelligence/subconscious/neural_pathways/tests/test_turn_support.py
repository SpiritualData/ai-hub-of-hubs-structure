"""Neural Pathways at the turn: splitting learned steps into read-ahead and hint, running read-ahead within a budget, and building and recording the
entry of a finished turn."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5]))
from hubofhubs.api import entry_for, read_ahead, record_later, run_ahead  # noqa: E402

READ = {"kind": "read", "name": "events", "args": {"day": "tomorrow"}}
TOOL = {"kind": "tool", "name": "create_task", "args": {"title": "prepare"}}


def is_read(step):
    return step["kind"] == "read"


def test_read_only_steps_may_run_ahead_and_mutating_ones_are_only_listed():
    ahead, listed = read_ahead([READ, TOOL], 4, is_read)
    assert ahead == [READ] and listed == [TOOL]


def test_the_limit_bounds_how_many_run_ahead_the_rest_are_only_listed():
    steps = [dict(READ, name=f"read_{n}") for n in range(3)]
    ahead, listed = read_ahead(steps, 2, is_read)
    assert ahead == steps[:2] and listed == steps[2:]


def test_a_limit_of_zero_runs_nothing_ahead():
    ahead, listed = read_ahead([READ], 0, is_read)
    assert ahead == [] and listed == [READ]


def test_run_ahead_returns_outcomes_for_every_step_that_finishes_in_order():
    outcomes = run_ahead([READ, TOOL], lambda step: step["name"], budget_seconds=1.0, max_workers=2)
    assert outcomes == [(READ, "events"), (TOOL, "create_task")]


def test_run_ahead_skips_a_step_that_raises():
    def run_step(step):
        if step is TOOL:
            raise RuntimeError("tool unreachable")
        return "ok"

    outcomes = run_ahead([READ, TOOL], run_step, budget_seconds=1.0, max_workers=2)
    assert outcomes == [(READ, "ok")]


def test_run_ahead_skips_a_step_that_outlasts_the_budget():
    def run_step(step):
        if step is TOOL:
            time.sleep(0.5)
        return "ok"

    outcomes = run_ahead([READ, TOOL], run_step, budget_seconds=0.05, max_workers=2)
    assert outcomes == [(READ, "ok")]


def test_run_ahead_of_no_steps_runs_nothing():
    assert run_ahead([], lambda step: step, budget_seconds=1.0, max_workers=2) == []


def test_entry_for_clips_the_request_and_keeps_only_the_declared_step_fields():
    entry = entry_for("x" * 10, [{"kind": "read", "name": "events", "args": {"day": "tomorrow"}, "extra": "dropped"}], True, ["project-a"],
                       request_chars=4)
    assert entry == {"request": "xxxx", "steps": [{"kind": "read", "name": "events", "args": {"day": "tomorrow"}}], "met": True,
                      "scope_tags": ["project-a"]}


def test_entry_for_a_turn_that_did_not_meet_its_goal():
    entry = entry_for("request", [], False, [])
    assert entry["met"] is False and entry["steps"] == [] and entry["scope_tags"] == []


class ScriptedLog:
    def __init__(self):
        self.recorded = []

    def record(self, scope, entry):
        self.recorded.append((scope, entry))


def test_record_later_writes_off_the_reply_path():
    log = ScriptedLog()
    entry = entry_for("request", [READ], True, [])
    thread = record_later(log, "alice", entry)
    assert thread is not None
    thread.join(timeout=2)
    assert log.recorded == [("alice", entry)]


def test_record_later_skips_an_entry_with_no_steps():
    log = ScriptedLog()
    assert record_later(log, "alice", entry_for("request", [], True, [])) is None
    assert log.recorded == []


def test_record_later_is_single_flight_while_a_previous_recording_runs():
    log = ScriptedLog()
    entry = entry_for("request", [READ], True, [])

    class Running:
        def is_alive(self):
            return True

    assert record_later(log, "alice", entry, previous=Running()) is None
    assert log.recorded == []


def test_record_later_never_raises_and_reports_through_on_error():
    class Broken:
        def record(self, scope, entry):
            raise RuntimeError("log unreachable")

    errors = []
    thread = record_later(Broken(), "alice", entry_for("request", [READ], True, []), on_error=errors.append)
    thread.join(timeout=2)
    assert len(errors) == 1 and isinstance(errors[0], RuntimeError)
