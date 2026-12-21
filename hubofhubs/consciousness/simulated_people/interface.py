"""The interface of Casting: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Sequence, runtime_checkable
from esoi import solution


@solution("simulate-people-for-measurement", kind="event", entry="cast", example={"role": "newcomer", "population": {
    "description": "people trying a notes app for the first time", "differences": {"device": ["phone", "laptop"], "habit": ["list maker", "free writer"]}}, "count": 2})
@runtime_checkable
class Casting(typing.Protocol):
    """Stands in for the people a measurement needs when the real ones cannot be asked: a delegate handed someone's specifications, a newcomer who
    has never seen the system, thirty owners of an intent. ``population`` is ``{"description": str, "differences": {dimension: [values...]}}``, the
    ways members of the population differ, stated by the caller; ``cast`` returns ``count`` people spread across those differences, each a
    Representative declaration marked as simulated: ``{"representative", "name", "character": True, "simulated": True, "role", "traits",
    "background", "intent", "deciding", "preferences", "feedback"}``. ``examples`` (optional) are real instances of the role the caller already
    holds; ``seed`` makes the spread repeatable. ``answer`` has a cast person do or answer one task in character and returns
    ``{"person", "simulated": True, "answer"}``; it never speaks as an assistant."""

    def cast(self, role: str, population: Mapping[str, Any], count: int = 1, examples: Sequence[Mapping[str, Any]] = (), seed: int = 0) -> Sequence[Mapping[str, Any]]: ...
    def answer(self, person: Mapping[str, Any], task: str, context: str = "") -> Mapping[str, Any]: ...
