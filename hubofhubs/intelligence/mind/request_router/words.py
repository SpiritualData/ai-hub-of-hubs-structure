"""The words of request router's interface (its vocabularies, limits and typed ports), kept apart so interface.py holds only the Protocol."""
import typing  # noqa: F401
from typing import Any, Callable, List, Mapping, Optional, Sequence  # noqa: F401

#: The four ways a request can go: told something, something done or changed, text written and handed back in the reply, or not yet understood.
ROUTES = ("information", "act", "draft", "clarify")

#: The nine paths a request can be served by, cheapest that fully serves it: nothing to do, a reply from the conversation or general knowledge, one practiced operation,
#: a read across the person's own data, the product's documentation, a web search, an external environment, one question first, or a plain decline.
PATHS = ("no_action", "direct_reply", "quick_operation", "account_read", "product_docs", "web_search", "external_environment", "ask_first", "decline")

#: The coarse route each path implies (a draft cannot be told from another reply by the path, so a direct reply is information here).
PATH_ROUTE = {"no_action": "information", "direct_reply": "information", "quick_operation": "act", "account_read": "information", "product_docs": "information",
              "web_search": "information", "external_environment": "act", "ask_first": "clarify", "decline": "information"}
