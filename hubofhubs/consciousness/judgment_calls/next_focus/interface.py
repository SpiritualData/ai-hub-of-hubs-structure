"""The interface of FocusJudging: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Callable, Mapping, Optional, runtime_checkable

from esoi import solution


@solution("understand-next-focus", kind="event", entry="focus",
          example={"act": {"kind": "compare-options", "options": [{"id": "water", "value": "Water the bed", "kind": "line"}, {"id": "shed", "value": "Paint the shed", "kind": "line"}]}})
@runtime_checkable
class FocusJudging(typing.Protocol):
    """The judgement of choosing what to do next. ESOI gathers what is written down, keeps the options and the choice, shows them and asks; this thinks and compares.

    ``act``: ESOI's ``gather-options``, ``compare-options`` or ``choose-option`` act as ``esoi next --json`` gives it. ``ask``: a model call (a prompt to a reply), the fast tier.
    ``about``: the person, their words, what gets in the way, what they want and why they chose as they did before. An act marked ``closed`` holds every option there is: they are only compared, and nothing new is thought of.

    Returns the file for ``esoi answer INTENT --from FILE``: ``{"options": [...], "compare": [...]}`` for the first two (new ways that differ in kind, repeats out, the best few in
    order, the first with ``why`` and each other with ``first_if``); ``{"choose": id}`` for a choice that was handed to AI: the first option, only when it keeps within the limits stated, since outside them the owner is asked.
    Empty when there is nothing sound to say, so ESOI's order stands and its screen says that nothing was compared."""

    def focus(self, act: Mapping[str, Any], ask: Optional[Callable[[str], str]] = None, about: str = "") -> Mapping[str, Any]: ...
