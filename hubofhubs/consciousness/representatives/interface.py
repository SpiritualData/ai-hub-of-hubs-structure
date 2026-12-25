"""The interface of Representing: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, runtime_checkable
from esoi import solution


@solution("act-as-a-representative", kind="event", entry="represent", example="")
@runtime_checkable
class Representing(typing.Protocol):
    """One AI representative, whether it stands for a person or is a character with no person behind it: returns its identity, authority (worker categories, data scope never wider than what the asker may open, asking policy), preferences, quality profile, background (one description, a string) and feedback (a list of strings, the person's earlier feedback on that representative). Background and feedback are scoped to the one representative asked for; one representative never carries another's. One that asks to be judged by a stated philosophy also carries its interpretive ``framework``."""

    def represent(self, representative: str = "", person: str = "") -> Mapping[str, Any]: ...
