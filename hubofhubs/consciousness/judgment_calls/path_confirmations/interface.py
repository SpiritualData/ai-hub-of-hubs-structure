"""The interface of ConfirmationLimiting: a Protocol declared with ``@solution``, a specialization of Decide when to ask a person. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Sequence, runtime_checkable
from esoi import solution


@solution("limit-confirmations-along-a-path", kind="event", entry="choose",
          example={"pending": [{"id": "pace", "topic": "running.pace", "question": "How often?", "answer": {"value": "weekly", "sure": 0.5}, "dependents": [{"id": "book", "harm": "never"}]}]})
@runtime_checkable
class ConfirmationLimiting(typing.Protocol):
    """Decides, over all the answers an AI gave along one path of work, which ones a person confirms now, which later and which never, so a path costs a person few interruptions. No model is called.

    ``pending``: each answer: ``id``, ``topic`` (what the question is about, the same for the same question in another path), ``question``, ``answer`` and ``dependents`` (as Confirm or proceed on
    an AI answer reads them). ``history``: per topic how often this person kept the AI's answer and changed it (``{topic: {"kept": n, "changed": n}}``). ``interruptions``: how often this path has
    already stopped this person. Returns ``ask`` (one batch, the most costly first: ``{"ids", "topic", "question", "value", "why"}``; several answers to the same question are one entry),
    ``later`` (the same shape, to confirm when the path is done), ``proceed`` (ids), ``holds`` (``{answer id: [step ids that wait]}``) and ``waiting`` (answers that must be asked and did not fit this batch).
    ``learned(history, topic, kept)`` returns the history with one more answer of the person."""

    def choose(self, pending: Sequence[Mapping[str, Any]], history: Mapping[str, Mapping[str, int]] = {}, interruptions: int = 0) -> Mapping[str, Any]: ...

    def learned(self, history: Mapping[str, Mapping[str, int]], topic: str, kept: bool) -> Mapping[str, Mapping[str, int]]: ...
