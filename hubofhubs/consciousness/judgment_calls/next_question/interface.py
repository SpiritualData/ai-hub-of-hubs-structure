"""The interface of QuestionChoosing: a Protocol declared with ``@solution``, a specialization of Decide when to ask a person. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Sequence, runtime_checkable
from esoi import solution


@solution("ask-the-question-that-matters-most", kind="event", entry="choose",
          example={"questions": [{"id": "garden/when", "kind": "answer", "certainty": None, "unblocks": ["plan"], "rank": 0}], "now": "2026-01-05T09:00:00+00:00"})
@runtime_checkable
class QuestionChoosing(typing.Protocol):
    """Chooses the one question worth a person's attention now, or none. No model is called.

    ``questions``: every question that is open, each with ``id``, ``kind`` (what sort of question it is: the person's answers teach the choice per kind) and the fields the caller's data carries:
    ``certainty`` (0 to 1, how settled the value held now is; absent or None when nothing is held), ``age_days`` (since that value was given), ``changed_since`` (what it was based on has changed since),
    ``unblocks`` (what waits on the answer), ``rank`` (the person's own rank of what it is about, 0 first), ``moves_milestone`` (the answer moves a milestone) and ``effort`` (minutes to answer).
    ``history``: ``{"questions": {id: {"shown", "skipped", "answered", "at", "outcome"}}, "kinds": {kind: {"answered", "skipped"}}, "last_answer": ISO time, "skips": [ISO times of the last ones]}``.
    ``invited``: the person asked for a question, so neither the rest after an answer nor the price of interrupting applies. Returns ``question`` (its id, or empty), ``why`` (reason words:
    ``unanswered``, ``unsure``, ``changed``, ``old``, ``unblocks``, ``milestone``), ``worth``, ``others`` (the ids after it, best first), ``quiet`` (why nothing is asked: ``nothing_open``,
    ``not_worth_it``, ``answered_today``, ``resting``) and ``next_at``. ``learned(history, id, kind, outcome, now)`` returns the history with one more outcome: shown, answered or skipped."""

    def choose(self, questions: Sequence[Mapping[str, Any]], history: Mapping[str, Any] = {}, now: str = "", invited: bool = False) -> Mapping[str, Any]: ...

    def learned(self, history: Mapping[str, Any], id: str, kind: str, outcome: str, now: str) -> Mapping[str, Any]: ...
