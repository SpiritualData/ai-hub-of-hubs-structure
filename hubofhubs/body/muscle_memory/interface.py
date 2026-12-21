"""The interface of Practicing: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Sequence, runtime_checkable
from esoi import solution


@solution("answer-requests-with-practiced-operations", kind="event", entry="recall", example={"request": "what is on my schedule tomorrow?"})
@runtime_checkable
class Practicing(typing.Protocol):
    """The common operations a system supports and the response each one supports. ``recall`` offers, for a request, the declared operations closest to
    it, best first, each as ``name``, ``when`` (the requests it serves), ``call`` (the consumer's exact invocation template, such as a read spec),
    ``parameters``, ``response`` (what the supported reply contains), ``read_only``, ``score`` and ``why``; an empty list means no declared operation is close
    enough. ``operations`` is the whole declared catalog. It only offers candidates: running an operation and deciding to use it belong to others.

    A declaration may also carry ``tools`` (the names it needs in order to be callable): ``hubofhubs.api.available_operations`` keeps only the operations
    whose ``tools`` are all in what a turn's registry offers, so an operation whose integration is not wired is never recalled."""

    def recall(self, request: str, limit: int = 3) -> Sequence[Mapping[str, Any]]: ...
    def operations(self) -> Sequence[Mapping[str, Any]]: ...
