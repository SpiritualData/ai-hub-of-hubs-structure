"""The interface of InformationProcessing: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Callable, Mapping, Optional, Sequence, runtime_checkable
from esoi import solution


@solution("turn-a-request-into-a-response", kind="event", entry="process", example={"request": "what is the latest Rust version?", "person": ""})
@runtime_checkable
class InformationProcessing(typing.Protocol):
    """Processes one request: the long view is read, the request becomes a target with a budget, the Mind plans, delegates and writes, and the
    goal and the response quality are checked. When the goal is unmet the flow returns to the Planner within the budget; when the budget or the
    authority runs out it goes to Judgment Calls. Returns a mapping with ``answer``, ``attempts``, ``escalation`` (Judgment Calls' decision, when
    the flow stopped unmet) and ``steps``. ``proactive`` returns the triggers Proactivity says are due together with the
    other waiting work, most important first as Prioritization orders it for the person (each with its ``rank``, ``priority_reason`` and ``metric``). Given the person's recorded ``objectives`` (solution milestones) to
    ``process``, the one the person cares about most, as Prioritization orders them, is the parent the request is translated under. Given the consumer's ESOI
    ``records``, each solution the request concerns gets its own consideration (``own_passes`` replaces the model pass for a solution, ``knowledge`` says how
    knowledge reaches each prompt, ``ask`` replaces the model call of the passes), each plan piece is held to its own solution's target, and the result
    also holds ``considered``. ``handled`` (the risk classes the person already answered in this run) and ``evidence`` (tool calls so far, waiting work) go to the Mind, whose Nervous System step ranks risks with the weights
    the Representative holds."""

    def process(self, request: str, person: str = "", representative: Optional[Mapping[str, Any]] = None,
                priorities: Optional[Mapping[str, Any]] = None, cancelled: Optional[Callable[[], bool]] = None,
                objectives: Sequence[Mapping[str, Any]] = (), stated: Optional[Mapping[str, Any]] = None, now: str = "",
                records: Any = None, own_passes: Optional[Mapping[str, Callable[..., Mapping[str, Any]]]] = None, knowledge: str = "retrieved",
                ask: Optional[Callable[[str], str]] = None, handled: Sequence[str] = (), evidence: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]: ...
    def proactive(self, schedules: Sequence[Mapping[str, Any]], now: str = "", person: str = "", candidates: Sequence[Mapping[str, Any]] = (),
                  stated: Optional[Mapping[str, Any]] = None, events: Sequence[Mapping[str, Any]] = ()) -> Sequence[Mapping[str, Any]]: ...
