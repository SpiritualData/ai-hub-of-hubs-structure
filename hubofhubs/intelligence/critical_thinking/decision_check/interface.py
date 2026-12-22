"""The interface of DecisionChecking: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Callable, Mapping, Optional, Sequence, runtime_checkable
from esoi import solution
from hubofhubs.intelligence.critical_thinking.decision_check.words import OUTCOMES, EXAMPLE_BINDING  # noqa: F401  (the words of the interface sit beside it: this module holds only the Protocol)


@solution("check-a-decision-with-independent-views", kind="event", entry="check", example={"draft": "a", "binding": EXAMPLE_BINDING})
@runtime_checkable
class DecisionChecking(typing.Protocol):
    """Checks a draft decision by small independent checks, each shown only the slice of evidence it needs, and returns the checked decision.

    ``draft`` is a pick (an option id) or a reply (text). ``binding`` is a ``CheckBinding`` (or its mapping): the consumer's ``kind`` (``pick`` or ``reply``), its ``options``,
    its ``views`` (an instruction and an evidence slice each), any ``votes`` it already holds and the ``max_calls`` it allows. ``ask`` is the one-argument model call (Model Plumbing at the
    ``cheap`` tier when none is given). The result holds ``outcome`` (one of ``OUTCOMES``), ``pick`` (a pick) or ``text`` (a reply, changed only at the failing spans), ``calls`` used,
    ``agreement`` (the share of opinions that agree with the result), ``why`` and the per-view ``views`` and ``findings``. The checks run in parallel; a disagreement is decided by one call
    that sees only the disagreeing views and must quote evidence that code finds in them, or the result abstains."""

    def check(self, draft: Any, binding: Any, ask: Optional[Callable[[str], str]] = None) -> Mapping[str, Any]: ...


@solution("judge-a-claim-against-evidence", kind="event", entry="judge", example={"task": "Check the figures.", "claims": "1. The order ships Monday.", "evidence": "Ships Tuesday."})
@runtime_checkable
class ClaimJudging(typing.Protocol):
    """Judges, by one model call formed from its own record, whether each numbered claim fails a task on the evidence given, held to the standards of the caller's
    intent when it names any: ``{claim index: {"fails", "quote"}}`` (0-based), a claim with no readable verdict left out."""

    def judge(self, task: str, claims: Sequence[str], evidence: str, ask: Callable[[str], str], standards: Optional[Sequence[str]] = None) -> Mapping[int, Mapping[str, Any]]: ...
