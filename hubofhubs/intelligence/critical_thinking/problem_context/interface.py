"""The interface of ProblemContextGathering: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, runtime_checkable
from esoi import solution


@solution("gather-context-for-problems", kind="event", entry="gather",
          example={"request": {"intent": {"name": "Sleep well"}, "for_person": "p1", "problems": [], "items": []}})
@runtime_checkable
class ProblemContextGathering(typing.Protocol):
    """Finds, in what a person's sources already hold, the real signals that suggest the problems of an intent, and the problems those signals suggest that nobody has named.

    ``request``: ``intent`` (``name``, ``vision``, ``background``), ``for_person`` (whose gathering this is), ``problems`` (``{id, description, context}``), ``items`` (what the sources
    hold: ``{id, source, when, text, owner, shared}``), ``decided`` (ids of items this person already kept or removed) and ``limit`` (how many items may be read). The answer:
    ``context`` (signals for a problem held: ``{problem_id, item_id, when, source, quote, owner, private}``), ``missing`` (problems no one has named: ``{description, who_has_it,
    signals}``, the most separate occasions first), ``read``, ``available``, ``withheld`` (another person's private items, never shown to a model) and ``unread`` (true when the reply
    could not be read). Everything returned is a proposal: nothing is written, and a ``private`` signal is for its owner alone until they choose to share it."""

    def gather(self, request: Mapping[str, Any]) -> Mapping[str, Any]: ...
