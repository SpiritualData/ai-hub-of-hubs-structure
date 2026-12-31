"""The interfaces of Planning, Replanning and Carry out dependent tasks in order (Protocols declared with ``@solution``). Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Optional, Sequence, runtime_checkable
from esoi import solution


@solution("plan-a-request-into-pieces", kind="event", entry="plan", example={"request": "what is the latest Rust version?"})
@runtime_checkable
class Planning(typing.Protocol):
    """Breaks a request into pieces (a list of mappings with ``piece``, ``sub_goal`` and ``tool``, the worker category that fits it or empty).
    On a replan, ``unmet`` carries the failed pieces and why, and a piece that already met its sub-goal is not planned again."""

    def plan(self, request: str, context: Optional[Mapping[str, Any]] = None, target: Optional[Mapping[str, Any]] = None,
             guidance: Optional[Mapping[str, Any]] = None, unmet: Optional[Mapping[str, Any]] = None) -> Sequence[Mapping[str, Any]]: ...


@solution("replan-the-pieces-that-did-not-deliver", kind="event", entry="replan", example={"request": "what is the latest Rust version?", "results": []})
@runtime_checkable
class Replanning(typing.Protocol):
    """Plans again what the last attempt did not deliver: ``results`` (one per piece, a piece that was refused, failed or said it did not meet its sub-goal did not deliver), ``short`` (pieces
    that delivered but fell short of their own solution's target) and ``reason`` (why the goal was unmet). Returns pieces as Plan a request into pieces does, planning again only the pieces that
    did not deliver."""

    def replan(self, request: str, results: Sequence[Mapping[str, Any]] = (), short: Sequence[Mapping[str, Any]] = (), reason: str = "", context: Optional[Mapping[str, Any]] = None,
               target: Optional[Mapping[str, Any]] = None, guidance: Optional[Mapping[str, Any]] = None) -> Sequence[Mapping[str, Any]]: ...


@solution("carry-out-dependent-tasks-in-order", kind="event", entry="release", example={"tasks": [{"id": "book", "needs": []}, {"id": "invite", "needs": ["book"]}], "outcomes": {"book": "succeeded"}})
@runtime_checkable
class DependentTasks(typing.Protocol):
    """Says which tasks of a request may start: ``tasks`` each name the tasks they ``needs``, ``outcomes`` says how each finished task ended (``succeeded``, ``failed`` or ``waiting``
    for a person). Returns ``ready`` (ids that may start now), ``held`` (id to what it waits for), ``skipped`` (id to why it will not run) and ``after`` (id to the tasks whose results
    it receives). A failed or waiting need holds its dependents; time never releases them."""

    def release(self, tasks: Sequence[Any], outcomes: Optional[Mapping[str, str]] = None) -> Mapping[str, Any]: ...
