"""The interface of Example Matching: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Sequence, runtime_checkable
from esoi import solution


@solution("match-requests-to-labeled-examples", kind="event", entry="nearest", example={"request": "what is on my schedule tomorrow?"})
@runtime_checkable
class Matching(typing.Protocol):
    """Labeled example requests and the labels nearest in meaning to a request. ``nearest`` returns, best first, ONE row per label, each as ``label``,
    ``example`` (that label's closest example) and ``score`` (cosine closeness, 0..1); an empty list means nothing is close enough or the search failed.
    ``examples`` is the whole labeled set, each as ``label`` and ``example``. ``leave_out`` (texts) leaves every example equal to one of them out of the search, so an evaluation can score a request that is also an example
    without the example answering for itself. It only proposes labels: deciding whether a request is supported at all, and
    acting on a label, belong to others."""

    def nearest(self, request: str, limit: int = 5, leave_out: Sequence[str] = ()) -> Sequence[Mapping[str, Any]]: ...
    def examples(self) -> Sequence[Mapping[str, Any]]: ...
