"""Matched Paths: Neural Pathways with nearness measured by meaning and reads the system declares; nothing here calls a model or the network."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5]))
from hubofhubs.api import MatchedPaths, Pathing, StrengthenedPaths  # noqa: E402

READ = {"kind": "read", "name": "events", "args": {"day": "tomorrow"}}
TOOL = {"kind": "tool", "name": "create_task", "args": {"title": "prepare"}}
SCHEDULE_WORDS = ("schedule", "calendar", "agenda", "meetings", "appointments")
TASK_WORDS = ("task", "todo", "chores")


def embed(texts):
    """A small stand-in for a meaning embedder: a request is a point on three axes (calendar words, task words, other), so a different wording of the same
    thing is the same point."""
    def point(text):
        lower = text.lower()
        return [float(any(w in lower for w in SCHEDULE_WORDS)), float(any(w in lower for w in TASK_WORDS)), 0.05]
    return [point(t) for t in texts]


def past(request, steps, met=True, age_days=2, **extra):
    return {"request": request, "steps": steps, "met": met, "age_days": age_days, **extra}


DECLARED = [
    {"name": "events", "read_only": True, "steps": [{"kind": "read", "name": "events", "args": {}}], "examples": ["what is on my calendar", "which meetings do I have"]},
    {"name": "tasks", "read_only": True, "steps": [{"kind": "read", "name": "tasks", "args": {}}], "examples": ["what chores are left", "list my todo items"]},
    {"name": "create_task", "read_only": False, "steps": [{"kind": "tool", "name": "create_task", "args": {}}], "examples": ["add a task to call", "create a new task"]},
]


def test_it_satisfies_the_interface_and_without_a_search_it_is_strengthened_paths():
    history = [past("what is on my schedule tomorrow", [READ]), past("what is my schedule tomorrow", [READ], age_days=4)]
    assert isinstance(MatchedPaths(), Pathing)
    request = "what does my schedule look like tomorrow"
    assert list(MatchedPaths(history).pathway(request)) == list(StrengthenedPaths(history).pathway(request)) != []
    assert MatchedPaths(history, declared=DECLARED).pathway("sing me a song") == []


def test_earlier_requests_are_found_by_meaning_not_by_shared_words():
    history = [past("show me my agenda for the morning", [READ, TOOL]), past("which appointments are booked on friday", [READ, TOOL], age_days=5)]
    request = "any meetings coming up"
    assert StrengthenedPaths(history).pathway(request) == []
    got = MatchedPaths(history, embed=embed).pathway(request)
    assert [s["name"] for s in got] == ["events", "create_task"] and all(s["seen"] == 2 for s in got)


def test_the_strengthening_rules_still_hold_with_meaning():
    one = [past("show me my agenda for the morning", [READ])]
    assert MatchedPaths(one, embed=embed).pathway("any meetings coming up") == []                       # one request is never replayed
    failed = [past("show me my agenda", [READ], met=False), past("which appointments are booked", [READ], met=False)]
    assert MatchedPaths(failed, embed=embed).pathway("any meetings coming up") == []
    other_scope = [past("show me my agenda", [READ], scope_tags=["b"]), past("which appointments are booked", [READ], scope_tags=["b"])]
    assert MatchedPaths(other_scope, scope_tags=["a"], embed=embed).pathway("any meetings coming up") == []
    unrelated = [past("write the chores list", [READ]), past("a todo for friday", [READ])]
    assert MatchedPaths(unrelated, embed=embed).pathway("any meetings coming up") == []


def test_declared_reads_are_offered_with_an_empty_log_marked_declared_and_never_a_write():
    got = MatchedPaths([], embed=embed, declared=DECLARED).pathway("what appointments are on friday")
    assert [(s["kind"], s["name"], s["seen"]) for s in got] == [("read", "events", 0)] and "declared" in got[0]["why"]
    assert set(got[0]) == {"kind", "name", "args", "strength", "seen", "why"}
    assert MatchedPaths([], embed=embed, declared=DECLARED).pathway("add a task to the list") == []        # the nearest operation writes


def test_a_search_handed_in_is_used_for_the_declared_reads_and_a_step_the_log_offers_is_not_repeated():
    hits = [{"label": "events", "example": "x", "score": 0.9}, {"label": "tasks", "example": "y", "score": 0.85}, {"label": "create_task", "example": "z", "score": 0.3}]
    asked = []
    history = [past("show me my agenda", [{"kind": "read", "name": "events", "args": {"day": "friday"}}]),
               past("which appointments are booked", [{"kind": "read", "name": "events", "args": {"day": "friday"}}])]
    got = MatchedPaths(history, embed=embed, search=lambda r, k: asked.append(k) or hits, declared=DECLARED).pathway("any meetings coming up")
    assert [(s["name"], s["seen"]) for s in got] == [("events", 2), ("tasks", 0)] and asked


def test_it_never_raises_and_falls_back_to_wording_when_the_embedder_or_search_fails():
    def broken(*args):
        raise RuntimeError("down")
    history = [past("what is on my schedule tomorrow", [READ]), past("what is my schedule tomorrow", [READ], age_days=4)]
    arm = MatchedPaths(history, embed=broken, search=broken, declared=DECLARED)
    assert [s["name"] for s in arm.pathway("what does my schedule look like tomorrow")] == ["events"]
    assert MatchedPaths([{"request": None, "steps": None}], embed=embed, declared=[{"name": None}]).pathway("x") == []
