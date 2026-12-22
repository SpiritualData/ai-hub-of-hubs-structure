"""The interface of ApproachChoosing: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, runtime_checkable
from esoi import solution


@solution("choose-approaches-by-likelihood", kind="event", entry="choose", example={"decision": {"question": "Where should the notes live?", "candidates": []}})
@runtime_checkable
class ApproachChoosing(typing.Protocol):
    """Chooses a design before any candidate has run, by a likelihood stated for each.

    ``decision``: ``question``, ``ideals`` (what the design is for), ``settled`` (rules already decided, which a candidate may not break), ``facts`` (what is recorded
    about the system), ``candidates`` (``{name, how, disadvantage}``; more are proposed when fewer than two are given) and ``outcomes`` (``{level: [fulfilled, tried]}`` of
    earlier choices forecast at that level). The answer: ``chosen`` (a name, or None when nothing could be rated), ``settled_by`` (``forecast``; ``head to head`` when
    others reached the same level and one brought about more of the ideals; ``tied`` when nothing separates them but trying), ``compared_on`` (the parts every candidate could be rated on), ``ranked`` (each candidate with its part ratings, reasons, forecast and disputes, best first), ``out`` (the
    candidates that break a settled rule, with the words that break it and why; when every candidate is out, ``chosen`` is None and
    the rules to look at again are here), ``unrated`` and ``calls``."""

    def choose(self, decision: Mapping[str, Any]) -> Mapping[str, Any]: ...
