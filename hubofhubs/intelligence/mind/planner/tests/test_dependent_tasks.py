"""Carry out dependent tasks in order: chains, branches, joins, failures, waits and nested plans, by rule."""
import pytest

import hubofhubs
from hubofhubs.api import DependentTasks, NeedsGraph, graph_of, normalize_staged_subtasks

CHAIN = [{"id": "a", "needs": []}, {"id": "b", "needs": ["a"]}, {"id": "c", "needs": ["b"]}]
JOIN = [{"id": "a", "needs": []}, {"id": "b", "needs": []}, {"id": "c", "needs": ["a", "b"]}]


def release(tasks, **outcomes):
    return NeedsGraph().release(tasks, outcomes)


def test_a_chain_starts_one_at_a_time():
    assert release(CHAIN)["ready"] == ["a"]
    assert release(CHAIN, a="succeeded")["ready"] == ["b"]


@pytest.mark.parametrize("outcome", ["failed", "waiting"])
def test_a_failed_or_waiting_need_holds_every_dependent(outcome):
    found = release(CHAIN, a=outcome)
    assert found["ready"] == [] and found["held"] == {"b": ("a",), "c": ("b",)} and not found["skipped"]


def test_branches_run_side_by_side_and_a_join_waits_for_all():
    assert release(JOIN)["ready"] == ["a", "b"]
    assert release(JOIN, a="succeeded")["held"] == {"c": ("b",)}
    found = release(JOIN, a="succeeded", b="succeeded")
    assert found["ready"] == ["c"] and found["after"]["c"] == ("a", "b")


def test_a_task_meant_for_after_a_failure_says_so():
    tasks = [{"id": "a", "needs": []}, {"id": "b", "needs": ["a"], "run_when": "prev_not_met"}, {"id": "c", "needs": ["a"], "run_when": "always"}]
    assert release(tasks, a="failed")["ready"] == ["b", "c"]
    assert release(tasks, a="waiting")["ready"] == []
    found = release(tasks, a="succeeded")
    assert found["ready"] == ["c"] and list(found["skipped"]) == ["b"]


def test_a_skipped_task_is_looked_through():
    tasks = [{"id": "a", "needs": []}, {"id": "b", "needs": ["a"], "run_when": "prev_not_met"}, {"id": "c", "needs": ["b"]}]
    found = release(tasks, a="succeeded")
    assert found["ready"] == ["c"] and found["after"]["c"] == ("a",)


def test_nested_lists_are_the_same_graph():
    plan = normalize_staged_subtasks([[{"goal": "a"}, [{"goal": "b"}, {"goal": "c"}], {"goal": "d"}], {"goal": "e"}], max_items=4, max_stages=4, max_tasks=8)
    assert [t["needs"] for t in graph_of(plan)] == [[], ["1"], ["1"], ["2", "3"], []]
    assert release(plan)["ready"] == ["1", "5"]
    assert release(plan, **{"1": "failed"})["held"] == {"2": ("1",), "3": ("1",), "4": ("2", "3")}


def test_a_need_that_names_no_task_holds_its_dependent():
    tasks = [{"id": "a", "needs": []}, {"id": "b", "needs": ["a", "gone"]}]
    assert release(tasks, a="succeeded")["held"] == {"b": ("gone",)}
    assert release(tasks, a="succeeded", gone="succeeded")["ready"] == ["b"]


def test_needs_that_go_round_are_refused():
    with pytest.raises(ValueError):
        release([{"id": "a", "needs": ["b"]}, {"id": "b", "needs": ["a"]}])


def test_it_runs_through_the_front_door():
    args = {"tasks": CHAIN, "outcomes": {"a": "succeeded"}}
    assert hubofhubs.run("carry-out-dependent-tasks-in-order", args)["ready"] == ["b"]
    assert hubofhubs.run(DependentTasks).release(CHAIN)["ready"] == ["a"]
