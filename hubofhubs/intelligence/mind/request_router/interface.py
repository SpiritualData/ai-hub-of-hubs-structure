"""The interface of RequestRouting: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Optional, runtime_checkable
from esoi import solution
from hubofhubs.intelligence.mind.request_router.words import ROUTES, PATHS, PATH_ROUTE  # noqa: F401  (the words of the interface sit beside it: this module holds only the Protocol)


@solution("route-a-request", kind="event", entry="route", example={"request": "how many goals are open this week?"})
@runtime_checkable
class RequestRouting(typing.Protocol):
    """Decides, once and in one place, what a request asks of the system: a mapping with ``route`` (one of ``ROUTES``) and ``reason``.
    ``information`` asks to be told something (a question, a status, a count, a lookup), ``act`` asks for something to be done or changed,
    ``draft`` asks for text written and handed back in the reply, and ``clarify`` is a request that cannot be acted on yet. The optional
    ``context`` carries ``view``, the text the Mind can already see, and for the arms that choose the path also ``facts`` (where the message came from) and ``before`` (the message before it); those arms
    add ``path`` (one of ``PATHS``) to the answer. An arm that cannot decide raises and never guesses."""

    def route(self, request: str, context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]: ...
