"""The interface of RequestRouting: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Optional, runtime_checkable
from esoi import solution

#: The four ways a request can go: told something, something done or changed, text written and handed back in the reply, or not yet understood.
ROUTES = ("information", "act", "draft", "clarify")

#: The nine paths a request can be served by, cheapest that fully serves it: nothing to do, a reply from the conversation or general knowledge, one practiced operation,
#: a read across the person's own data, the product's documentation, a web search, an external environment, one question first, or a plain decline.
PATHS = ("no_action", "direct_reply", "quick_operation", "account_read", "quest_docs", "web_search", "external_environment", "ask_first", "decline")

#: The coarse route each path implies (a draft cannot be told from another reply by the path, so a direct reply is information here).
PATH_ROUTE = {"no_action": "information", "direct_reply": "information", "quick_operation": "act", "account_read": "information", "quest_docs": "information",
              "web_search": "information", "external_environment": "act", "ask_first": "clarify", "decline": "information"}


@solution("route-a-request", kind="event", entry="route", example={"request": "how many goals are open this week?"})
@runtime_checkable
class RequestRouting(typing.Protocol):
    """Decides, once and in one place, what a request asks of the system: a mapping with ``route`` (one of ``ROUTES``) and ``reason``.
    ``information`` asks to be told something (a question, a status, a count, a lookup), ``act`` asks for something to be done or changed,
    ``draft`` asks for text written and handed back in the reply, and ``clarify`` is a request that cannot be acted on yet. The optional
    ``context`` carries ``view``, the text the Mind can already see, and for the arms that choose the path also ``facts`` (where the message came from) and ``before`` (the message before it); those arms
    add ``path`` (one of ``PATHS``) to the answer. An arm that cannot decide raises and never guesses."""

    def route(self, request: str, context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]: ...
