"""The interface of RiskWatching: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Collection, Mapping, Optional, runtime_checkable
from esoi import solution


@solution("signal-risks-before-risky-steps", kind="event", entry="watch", example="delete the old backup folder")
@runtime_checkable
class RiskWatching(typing.Protocol):
    """Watches a run through a cheap digest and sends a risk report: the top risk signals, each a ``RiskSignal`` (risk class, severity none, low, medium or high, and the reason), most important for the person first
    (their weights order the signals, severity breaks a tie). A report says what read the step (``read_by``: ``rules`` or ``model``) and how long it took (``seconds``). A report reads as one signal: ``severity`` is the highest of any signal, ``reason`` and ``risk_class`` are those of the first (the consent gate sends one ``RiskSignal``).
    ``person`` and ``weights`` rank the classes for one person (default: the public-source prior) and ``handled`` names the classes already answered in this run, which are left out. ``evidence`` (optional) carries what
    words cannot show: ``actions`` and ``agent_budget`` (the run's tool calls so far, for ``cumulative_load``) and ``waiting`` and ``now`` (items with the ``deadline`` they carry, for ``inaction_cost``), and ``specifications`` (the specification of the solution the step applies, whose stated risk tags are reported). It does
    not route: what to do with a signal belongs to Judgment Calls (ask, proceed or decline for a person) and to the Planner and Delegation
    (answering now, handing work to an agent session, changing course). Never raises. The consumer's prompt is data passed to the arm, not part of
    the hub. ``watch`` reads a digest of one step; ``digest`` builds that digest from the step's fields."""

    def digest(self, **fields: Any) -> str: ...
    def watch(self, digest: str, model: str = "", person: str = "", weights: Optional[Mapping[str, Any]] = None, handled: Collection[str] = (),
              evidence: Optional[Mapping[str, Any]] = None) -> Any: ...
