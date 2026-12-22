"""The interface of FocusJudging: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Callable, Mapping, Optional, runtime_checkable
from esoi import solution


@solution("understand-next-focus", kind="event", entry="focus",
          example={"situation": {"now": "2026-01-05", "intents": [{"intent_id": "garden", "solutions": [{"solution_id": "water", "inputs": [{"name": "when", "leads": True}]}]}]}})
@runtime_checkable
class FocusJudging(typing.Protocol):
    """What this person should turn to next. What could come next and its order are ESOI's own (``esoi.next_focus``) and are never decided here.

    ``situation``: what is held for the person's intents, as ESOI's ``Situation`` or the same as plain data. ``history`` and ``now`` are those of Ask the question that matters most, by candidate id
    and kind. ``invited``: the person asked, so neither the price of interrupting nor what may ask unasked applies. ``ask``: a model call (a prompt to a reply), used only when ESOI's rules put several
    candidates first together; without it the first of them stands.

    Returns ``found`` (ESOI's ``NextFocus`` with its candidates in the order to show), ``candidate`` (the one worth asking about now, or None), ``why`` (reason words), ``quiet`` (why nothing asks) and
    ``next_at``. ``learned`` returns the history with one more outcome."""

    def focus(self, situation: Any, history: Mapping[str, Any] = {}, now: str = "", invited: bool = False, ask: Optional[Callable[[str], str]] = None) -> Mapping[str, Any]: ...

    def learned(self, history: Mapping[str, Any], candidate_id: str, kind: str, outcome: str, now: str) -> Mapping[str, Any]: ...
