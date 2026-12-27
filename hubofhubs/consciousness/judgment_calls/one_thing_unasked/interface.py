"""The interface of OfferingUnasked: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Callable, Mapping, Optional, Sequence, runtime_checkable

from esoi import solution


@solution("offer-one-thing-unasked", kind="event", entry="offer",
          example={"around": "Day by day:\n- Mon 2026-01-05 (today): 15:00-16:00 Meet the landlord [Open the shop]", "now": "Monday 2026-01-05, 08:10"})
@runtime_checkable
class OfferingUnasked(typing.Protocol):
    """Chooses the one thing worth saying to a person who has just come and said nothing, or says that nothing is.

    ``around``: what stands around their days, as text. ``now``: the day and hour where they are. ``ask``: a model call (a prompt to a reply). ``earlier``: what was offered before, oldest first,
    each with ``at``, ``say`` and ``outcome`` (``took``, ``passed`` or ``shown``). ``language``: the language to write in, else that of the records.

    Returns ``say`` (what to do and when), ``why`` (why this and why now), ``offer`` (the words of a button: the part the AI does), ``ask`` (the same as they would say it to the AI) ``quiet``,
    which is empty when something is offered and says why when nothing is, and ``noticed``: what they have likely not seen in all of it, the weightiest first, for any talk that
    follows, with ``look_up``: up to two questions about the world, with nothing of theirs in them, whose published answer those thoughts rest on. Without a model call it is quiet and noticed nothing."""

    def offer(self, around: str, now: str, ask: Optional[Callable[[str], str]] = None, earlier: Sequence[Mapping[str, Any]] = (), language: str = "") -> Mapping[str, Any]: ...
