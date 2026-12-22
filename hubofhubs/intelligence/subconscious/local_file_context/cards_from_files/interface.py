"""The interface of CardsFromFiles: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, List, Mapping, Sequence, runtime_checkable
from esoi import solution


@solution("propose-cards-from-files", kind="event", entry="build", example={"root": ".", "files": [], "existing": {}})
@runtime_checkable
class CardsFromFiles(typing.Protocol):
    """Proposes cards for the files of a folder, in the store-and-find-cards record shape; writes nothing."""

    def build(self, root: str, files: Sequence[str], existing: Mapping[str, Mapping[str, Any]]) -> List[dict]: ...
    def changed(self, root: str, cards: Mapping[str, Mapping[str, Any]]) -> List[str]: ...


@solution("group-overlapping-topic-cards", kind="event", entry="group", example={"cards": "Card 1: a"})
@runtime_checkable
class CardGrouping(typing.Protocol):
    """Decides, by one model call formed from its own record, which numbered cards of a candidate cluster describe one concept; returns the groups of 1-based card numbers,
    or None when the reply is unreadable or does not cover every card exactly once."""

    def group(self, cards: str, ask: Any = None) -> Any: ...
