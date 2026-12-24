"""The interface of GuideSearching: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Callable, Mapping, Optional, runtime_checkable
from esoi import solution


@solution("find-the-guide-sections-that-answer-a-question", kind="event", entry="find",
          example={"question": "How do I share a list?", "pages": {"guide/lists.md": "# Lists\n\n## Sharing a list\nOpen the list and choose Share.\n"}})
@runtime_checkable
class GuideSearching(typing.Protocol):
    """Finds the sections of a product's published guide that answer a person's question. No page is asked of the model: code reads the guide before the answer is written.

    ``pages``: each page's markdown by its path in the guide ("guide/lists.md"). ``address``: the public address of a page from that path; ``address("index.md")`` is the guide's
    root (without it an address is the path itself). ``settings`` (``GuideSettings``): the product's own words, the pages about its design and the screen the person is on.
    ``ask`` (a prompt to text), ``scope`` (what the assistant may do here) and ``conversation`` let an arm choose by meaning. Returns ``GuideFound``: ``reads``
    (``[{"locator", "text"}]``, each section led by its public link, the best one LAST so a trim from the oldest end keeps it; empty when nothing fits), ``screen``
    (``{"route", "label"}`` of the best section, or None) and ``outside`` (the message asks for something the scope leaves out; None when that was not judged)."""

    def find(self, question: str, pages: Mapping[str, str], address: Optional[Callable[[str], str]] = None, settings: Any = None, ask: Any = None,
             scope: str = "", conversation: str = "") -> Any: ...
