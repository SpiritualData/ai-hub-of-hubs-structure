"""Dependent tasks: which tasks of a request may start now, which are held and which will not run (``NeedsGraph``), by rule.

A task is a mapping with an ``id``, the ids it ``needs`` and an optional ``run_when``:

  * ``prev_met`` (the default for a task with needs): only once everything it needs has succeeded;
  * ``prev_not_met``: only once everything it needs has finished and at least one did not succeed;
  * ``always``: once everything it needs has finished, however it ended.

An outcome is ``succeeded``, ``failed`` or ``waiting`` (for a person); a task with none has not finished. A need that failed or is
waiting holds what depends on it for as long as that lasts: nothing here reads a clock. A need that was skipped by its own condition
is looked through, so what follows it depends on what it depended on.

The planner's ``deep_subtasks`` with nesting are the same graph (``graph_of``):

  * an object is one task;
  * a list is a SEQUENCE: each entry needs the entry before it, and an entry that is itself a list of
    objects is a step whose tasks run together (so ``[[A, [B1, B2], C]]`` is A, then B1 and B2
    together, then C);
  * the top level runs concurrently.

A loop runs a nested plan in process by default, honouring ``run_when``. A consumer whose deep runner can realise it differently, for
example as queued tasks with a real wait between them, receives ``sequence_stages`` of EACH top-level sequence: one plan per sequence,
because independent sequences must never share a stage. This module knows nothing about any consumer.

Off unless the loop's configuration turns staged plans on: the planner schema and the normalizer then accept only the flat
list.
"""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

RUN_WHEN_VALUES = ("always", "prev_met", "prev_not_met")
ALWAYS, IF_MET, IF_NOT_MET = RUN_WHEN_VALUES
SUCCEEDED, FAILED, WAITING = "succeeded", "failed", "waiting"


def clean_task(raw: Any) -> Dict[str, Any] | None:
    if not isinstance(raw, dict) or not (raw.get("goal") or raw.get("brief")):
        return None
    run_when = raw.get("run_when")
    return {"goal": raw.get("goal") or None, "brief": raw.get("brief") or None,
            "run_when": run_when if run_when in RUN_WHEN_VALUES else IF_MET}


def clean_step(step: Any) -> Any:
    """A sequence entry: one task, or a list of tasks that run together. None when empty."""
    if isinstance(step, list):
        tasks = [t for t in (clean_task(x) for x in step) if t]
        return tasks or None
    return clean_task(step)


def first_step_always(step: Any) -> Any:
    """A task with nothing before it has nothing to be conditional on: its ``run_when`` is ``always``."""
    if isinstance(step, list):
        return [dict(t, run_when="always") for t in step]
    return dict(step, run_when="always")


def normalize_staged_subtasks(raw: Any, *, max_items: int, max_stages: int, max_tasks: int) -> List[Any]:
    """The planner's ``deep_subtasks`` with nesting allowed, cleaned and capped.

    ``max_items`` caps the top level (the same cap a flat list has always had), ``max_stages`` how
    many steps one sequence may have, ``max_tasks`` the tasks across the whole plan. A list holding a
    single task is just that task. Anything that is not a task or a list of tasks is dropped. The
    first step of a sequence and every top-level task are ``always`` (nothing comes before them).
    """
    items: List[Any] = []
    budget = max_tasks
    for entry in (raw or []):
        if budget <= 0 or len(items) >= max_items:
            break
        if isinstance(entry, list):
            steps: List[Any] = []
            for step in entry[:max_stages]:
                cleaned = clean_step(step)
                if cleaned is None:
                    continue
                size = len(cleaned) if isinstance(cleaned, list) else 1
                if size > budget:
                    if isinstance(cleaned, list):
                        cleaned = cleaned[:budget]
                        size = len(cleaned)
                    else:
                        break
                budget -= size
                steps.append(cleaned)
            if steps:
                steps[0] = first_step_always(steps[0])
            if len(steps) == 1:
                items.append(steps[0] if isinstance(steps[0], dict) else steps)
            elif steps:
                items.append(steps)
        else:
            task = clean_task(entry)
            if task:
                items.append(dict(task, run_when="always"))
                budget -= 1
    return items


def tasks_in(item: Any) -> List[Dict[str, Any]]:
    """Every task object inside one top-level entry, in order."""
    if isinstance(item, dict):
        return [item]
    found: List[Dict[str, Any]] = []
    for part in (item if isinstance(item, list) else []):
        found.extend(tasks_in(part))
    return found


def count_tasks(subtasks: List[Any]) -> int:
    return sum(len(tasks_in(item)) for item in (subtasks or []))


def is_staged(subtasks: List[Any]) -> bool:
    """Whether the plan has an ORDER in it: a sequence of two or more steps, or any non-default ``run_when``."""
    for item in (subtasks or []):
        if isinstance(item, list) and len(item) > 1:
            return True
        if any(t.get("run_when", "always") != "always" for t in tasks_in(item)):
            return True
    return False


def sequence_stages(sequence: List[Any]) -> List[List[Dict[str, Any]]]:
    """ONE sequence as ordered stages: stage k holds the tasks of its k-th step.

    Each top-level sequence is its own plan. Merging the stages of independent sequences would make
    chain A's second step wait on chain B and judge its ``run_when`` on both.
    """
    stages = [tasks_in(step) for step in (sequence or [])]
    return [stage for stage in stages if stage]


def split_plan(subtasks: List[Any]) -> Tuple[List[Dict[str, Any]], List[List[List[Dict[str, Any]]]]]:
    """``(flat_tasks, plans)``: the top-level tasks that stand alone, and one stage list per sequence."""
    flat: List[Dict[str, Any]] = []
    plans: List[List[List[Dict[str, Any]]]] = []
    for item in (subtasks or []):
        if isinstance(item, dict):
            flat.append(item)
        elif isinstance(item, list):
            stages = sequence_stages(item)
            if stages:
                plans.append(stages)
    return flat, plans


def tasks_flat(subtasks: List[Any]) -> List[Dict[str, Any]]:
    """Every task object of a plan in order, whatever the nesting (for goals and cancel paths)."""
    found: List[Dict[str, Any]] = []
    for item in (subtasks or []):
        found.extend(tasks_in(item))
    return found


def step_allows(run_when: Optional[str], previous_results: Optional[List[Any]]) -> bool:
    """Whether a task whose condition is ``run_when`` runs, given the results of the step before it.

    ``previous_results`` is None for the first step (nothing before it: ``always`` only matters).
    A step is met when every result in it is met.
    """
    if previous_results is None or run_when == ALWAYS:
        return True
    met = bool(previous_results) and all(getattr(r, "met", False) for r in previous_results)
    return not met if run_when == IF_NOT_MET else met


def graph_of(subtasks: Sequence[Any]) -> List[Dict[str, Any]]:
    """A nested plan as tasks with ``id`` and ``needs``. A task that names its own ``needs`` or ``id`` keeps them."""
    found: List[Dict[str, Any]] = []

    def add(task: Mapping[str, Any], before: Sequence[str]) -> str:
        row = dict(task)
        row["id"] = str(row.get("id") or len(found) + 1)
        row["needs"] = [str(n) for n in (row["needs"] if row.get("needs") is not None else before)]
        found.append(row)
        return row["id"]

    for item in (subtasks or []):
        before: List[str] = []
        for step in (item if isinstance(item, list) else [item]):
            before = [add(task, before) for task in tasks_in(step)] or before
    return found


def depths_of(tasks: Sequence[Mapping[str, Any]]) -> Dict[str, int]:
    """For each task id, the length of the longest chain of needs before it. Raises ValueError for a repeated id or needs that go round."""
    needs = {str(t["id"]): [str(n) for n in t.get("needs") or ()] for t in tasks}
    if len(needs) != len(tasks):
        raise ValueError("two tasks have the same id")
    depths: Dict[str, int] = {}

    def depth(task_id: str, path: Tuple[str, ...]) -> int:
        if task_id in path:
            raise ValueError(f"tasks need each other: {', '.join(path[path.index(task_id):])}")
        if task_id not in depths:
            depths[task_id] = max((depth(n, (*path, task_id)) + 1 for n in needs[task_id] if n in needs), default=0)
        return depths[task_id]

    for task_id in needs:
        depth(task_id, ())
    return depths


@implementation("carry-out-dependent-tasks-in-order", "needs_graph")
class NeedsGraph:
    """Each task names the tasks it needs; readiness is computed from their outcomes by rule. No model is called and no clock is read."""
    REQUIRES = ()     # rules only

    def release(self, tasks: Sequence[Any], outcomes: Optional[Mapping[str, str]] = None) -> Mapping[str, Any]:
        """``ready``: ids that may start now. ``held``: id to the ids it waits for. ``skipped``: id to why it will not run.
        ``after``: id to the tasks whose results it receives. A task with an outcome is in none of the first three.
        ``tasks`` are mappings with ``id`` and ``needs``, or a nested plan (``graph_of``). A need that names no task of the list counts only by its
        outcome: with none given it has not finished, so what depends on it is held."""
        rows = list(tasks or ())
        if any(isinstance(r, list) or "needs" not in r for r in rows):
            rows = graph_of(rows)
        depths = depths_of(rows)
        outcomes = {str(k): v for k, v in (outcomes or {}).items()}
        ready: List[str] = []
        held: Dict[str, Tuple[str, ...]] = {}
        skipped: Dict[str, str] = {}
        after: Dict[str, Tuple[str, ...]] = {}
        for task in sorted(rows, key=lambda t: depths[str(t["id"])]):
            task_id = str(task["id"])
            needs: List[str] = []
            for need in (str(n) for n in task.get("needs") or ()):
                needs.extend(after[need] if need in skipped else (need,))
            after[task_id] = tuple(dict.fromkeys(needs))
            if task_id in outcomes:
                continue
            run_when = task.get("run_when") or IF_MET
            results = [outcomes.get(n) for n in after[task_id]]
            unfinished = tuple(n for n, r in zip(after[task_id], results) if r not in (SUCCEEDED, FAILED))
            not_succeeded = tuple(n for n, r in zip(after[task_id], results) if r != SUCCEEDED)
            if run_when == IF_MET and not_succeeded:
                held[task_id] = not_succeeded
            elif run_when != IF_MET and unfinished:
                held[task_id] = unfinished
            elif run_when == IF_NOT_MET and results and not not_succeeded:
                skipped[task_id] = "it runs only if something it needs did not succeed, and all of it did"
            else:
                ready.append(task_id)
        return {"ready": ready, "held": held, "skipped": skipped, "after": after}
