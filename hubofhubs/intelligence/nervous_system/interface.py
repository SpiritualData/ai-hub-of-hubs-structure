"""The interface of RiskWatching: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Collection, Mapping, Optional, runtime_checkable
from esoi import solution


@solution("nervous-system", kind="event", entry="watch", example="delete the old backup folder")
@runtime_checkable
class RiskWatching(typing.Protocol):
    """Watches a run through a cheap digest and sends a risk report: the top risk signals, most important first, each a ``RiskSignal`` (risk class, severity none, low, medium or high, and the reason), the highest severity on top
    (a report reads as its first signal: ``severity``, ``reason``; the consent gate sends one ``RiskSignal``). ``person`` and ``weights`` rank the classes for one person (default: the public-source prior)
    and ``handled`` names the classes already dealt with in this run, which are left out. ``evidence`` (optional) carries what words cannot show: ``actions`` and ``agent_budget``
    (the run's tool calls so far, for ``cumulative_load``) and ``waiting`` and ``now`` (items with the ``deadline`` they carry, for ``inaction_cost``). It does
    not route: what to do with a signal belongs to Judgment Calls (ask, proceed or decline for a person) and to the Planner and Delegation
    (answering now, handing work to an agent session, changing course). Never raises. The consumer's prompt is data passed to the arm, not part of
    the hub. ``watch`` reads a digest of one step; ``digest`` builds that digest from the step's fields."""

    def digest(self, **fields: Any) -> str: ...
    def watch(self, digest: str, model: str = "", person: str = "", weights: Optional[Mapping[str, Any]] = None, handled: Collection[str] = (),
              evidence: Optional[Mapping[str, Any]] = None) -> Any: ...
