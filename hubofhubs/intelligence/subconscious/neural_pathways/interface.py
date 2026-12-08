"""The interface of Pathing: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Sequence, runtime_checkable
from esoi import solution


@solution("neural-pathways", kind="event", entry="pathway", example={"request": "what is on my schedule tomorrow?"})
@runtime_checkable
class Pathing(typing.Protocol):
    """The steps usually taken for a request, learned from what similar earlier requests did. ``pathway`` offers, best first, the steps (context reads and tool
    calls) that earlier similar requests took and that served an answer that met its goal, each as ``kind`` (``read`` or ``tool``), ``name``, ``args`` (exactly as
    recorded), ``strength`` (grown by repeated success, faded by disuse), ``seen`` (how many similar requests that met their goal took it) and ``why``. A consumer
    may run the ``read`` steps before the Mind plans, and shows the ``tool`` steps as a hint; this part runs nothing."""

    def pathway(self, request: str, limit: int = 4) -> Sequence[Mapping[str, Any]]: ...
