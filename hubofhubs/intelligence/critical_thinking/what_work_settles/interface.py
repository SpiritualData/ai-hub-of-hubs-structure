"""The interface of WorkSpecifying: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Sequence, runtime_checkable
from esoi import solution


@solution("specify-what-work-settles", kind="event", entry="settle", example={"said": {"words": "Always write our name as one word."}})
@runtime_checkable
class WorkSpecifying(typing.Protocol):
    """Holds work to what is already specified and specifies what it settles, with nobody asking for either.

    ``source`` is a ``RecordsSource``: where the specifications of this work live (a folder, a service). ``bearing`` is what they hold that bears on a request, as text a worker reads before
    it starts, empty when they hold nothing. ``settle`` reads what was said and done (``said``: ``words``, and optionally ``person``, ``conversation``, ``report`` and ``today``) and writes what
    deserves to hold beyond this request; ``kept`` of its answer is one plain line for each thing written, ``refused`` what was not written and why."""

    def bearing(self, source: Any, request: str) -> str: ...

    def settle(self, source: Any, said: Mapping[str, Any]) -> Mapping[str, Sequence[str]]: ...
