"""The interface of ContextSufficiency: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, runtime_checkable
from esoi import solution


@solution("judge-whether-context-is-sufficient", kind="event", entry="judge", example={"item": {"name": "vision"}, "value": "run a marathon"})
@runtime_checkable
class ContextSufficiency(typing.Protocol):
    """Says whether what a person gave (or the system holds) for one item of an interface is enough to act on: the consumer's scorer for that item gives a score from 0 to 100, and the
    value is sufficient at or above the line, a number fixed from labelled cases (``line_from_cases``) and never set by hand. ``item`` is the interface item (its ``name``, ``what`` and
    ``prompt``), ``value`` the text. The result is ``{"sufficient": bool, "score": 0 to 1}``, the shape ESOI Application's ``elicit`` and ``elicit_together`` take as their ``sufficient``
    check; an item no scorer is given for is sufficient (no opinion), and a scorer that fails raises, so the caller reports it and keeps the value."""

    def judge(self, item: Mapping[str, Any], value: str) -> Mapping[str, Any]: ...
