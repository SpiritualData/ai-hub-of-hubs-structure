"""The interface of AnswerConfirming: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Sequence, runtime_checkable
from esoi import solution

#: The three decisions. ``before``: at least one step waits for the person. ``after``: everything goes on and the answer is listed for the person to confirm later. ``proceed``: it is used.
BEFORE, AFTER, PROCEED = "before", "after", "proceed"


@solution("confirm-or-proceed-on-an-ai-answer", kind="event", entry="judge",
          example={"answer": {"value": "weekly", "sure": 0.75, "source": "inferred"}, "dependents": [{"id": "send", "harm": "lasting"}]})
@runtime_checkable
class AnswerConfirming(typing.Protocol):
    """Decides, for one answer an AI gave to an application question, whether a person confirms it before what depends on it runs, confirms it afterwards, or is not asked. No model is called.

    ``answer``: ``value``, ``sure`` (the AI's own certainty, 0 to 1, that the person would keep the answer; None when it gave none) and ``source`` (``stated``: the person said it).
    ``dependents``: each step that uses the answer, directly or through other steps: ``id`` and ``harm``, what a wrong answer does through it (``none``, ``redo``: it is run again and nobody saw
    it; ``noticed``: the person meets it and puts it right; ``lasting``: it can be put right with real work, or others are affected; ``never``: it cannot be undone).
    A question the AI raised itself also carries ``stakes`` (what settling it would do) and ``told`` (what the person said about such questions), both from ``stakes.read_stakes``. Then what costs
    money, goes outside, gives access, concerns somebody else or can't plainly be undone waits however sure the AI is, unless the person's own words say it need not.
    Returns ``decision`` (``before``, ``after`` or ``proceed``), ``holds`` (the ids of the steps that wait for the person), ``chance_wrong`` (after the measured correction), ``loss`` (what being
    wrong is expected to cost, in interruptions) and ``reason``; for a question also ``waits_because`` and ``settles_after_days`` (how long an ``after`` is shown before its answer stands)."""

    def judge(self, answer: Mapping[str, Any], dependents: Sequence[Mapping[str, Any]] = ()) -> Mapping[str, Any]: ...
