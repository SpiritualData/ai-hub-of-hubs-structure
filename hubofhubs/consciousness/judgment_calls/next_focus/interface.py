"""The interface of FocusJudging: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Callable, Mapping, Optional, Sequence, runtime_checkable
from esoi import solution

from hubofhubs.consciousness.judgment_calls.next_focus.types import Done, Focus


@solution("understand-next-focus", kind="event", entry="focus",
          example={"situation": {"now": "2026-01-05", "intents": [{"intent_id": "garden", "solutions": [{"solution_id": "water", "inputs": [{"name": "when", "leads": True}]}]}]}})
@runtime_checkable
class FocusJudging(typing.Protocol):
    """What this person should turn to next, chosen first and applied second.

    ``focus`` gathers options (ESOI's open steps of ``situation``, ``options`` the caller holds such as drafted lines and planned work, solutions of ``library``, other ways and new
    ideas), removes repeats, compares them and recommends one. ``about``: the person and their situation, in words. ``ask``: a model call (a prompt to a reply), the fast tier;
    without it ESOI's order stands and the result says it was not compared. ``record``: what an earlier call returned, so that asked again it says why and reopens nothing for a new
    option alone. ``said_words`` or ``will``: what the person has said they will do goes straight to applying. ``reasons``: why the same person chose as they did on other intents. ``handed``: ``{"words", "limits", "max_minutes"}`` when the owner
    handed over the choice; otherwise nobody chooses for them.

    Returns a ``Focus`` (``types.py``): ``recommendation`` (``option``, ``reason``, ``runner_up``, ``runner_up_reason``, ``compared``, ``best``, ``more``, at most one ``question``, ``compared_by``),
    ``standing`` (the choice that holds, ``why``, ``would_beat``), ``apply`` (the chosen option alone and its draft), ``again``, ``known`` (what is held when there is no option),
    ``record`` to keep, and of ESOI's steps ``found``, ``candidate`` (the one worth asking about now), ``why``, ``quiet`` and ``next_at``.

    ``choose`` records the owner's choice with their words and reason (their own ``reason``, else the one the comparing drafted) and hands it to be applied; ``look_back`` asks whether it worked and was right; ``drop_way`` refuses without what was
    tried, over which range and what would bring it back; ``show`` lays a result out; ``learned`` returns the history with one more outcome."""

    def focus(self, situation: Any, history: Mapping[str, Any] = {}, now: str = "", invited: bool = False, ask: Optional[Callable[[str], str]] = None, about: str = "",
              options: Sequence[Any] = (), library: Sequence[Mapping[str, Any]] = (), record: Any = None, said_words: str = "", will: str = "",
              handed: Optional[Mapping[str, Any]] = None, ideas: bool = True, reasons: Sequence[str] = ()) -> Focus: ...

    def choose(self, record: Any, option_id: str, words: str, now: str = "", ask: Optional[Callable[[str], str]] = None, about: str = "", reason: str = "") -> Done: ...

    def look_back(self, record: Any, worked: Optional[bool] = None, right: Optional[bool] = None, words: str = "", now: str = "") -> Done: ...

    def drop_way(self, record: Any, option_id: str, tried: str, over: str, brings_back: str, now: str = "") -> Done: ...

    def show(self, result: Focus) -> str: ...

    def learned(self, history: Mapping[str, Any], candidate_id: str, kind: str, outcome: str, now: str) -> Mapping[str, Any]: ...
