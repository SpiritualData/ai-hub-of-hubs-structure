"""The interface of AnswererChoosing: a Protocol declared with ``@solution``, a specialization of Decide when to ask a person. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Optional, runtime_checkable
from esoi import solution
from hubofhubs.consciousness.judgment_calls.interface import JudgmentCalling

HUMAN, REPRESENTATIVE = "human", "ai-representative"      # who answers
ONLY_A_PERSON, CONFIRM_DEFAULT, NEVER_ASK, OFFER_BUTTONS = "only-a-person", "confirm-default", "never-ask", "offer-buttons"      # the four ways a pending input is settled


@solution("choose-who-answers-a-pending-input", kind="event", entry="choose",
          example={"pending": {"name": "dollar cap per call", "kind": "money"}})
@runtime_checkable
class AnswererChoosing(JudgmentCalling, typing.Protocol):
    """Decides, for one pending input of a solution (a parameter or an input nobody has given yet), whether a person or an AI representative answers it and in what form.
    The ``pending`` mapping states what the caller knows of the input: ``name``; ``kind`` (``money``, ``credential``, ``verdict``, ``reflection`` and ``policy`` are what only
    a person holds; ``choice``, ``approval``, ``fact`` and ``setting`` are not); ``default`` (the AI can state a default), ``declared_default`` (the solution declares one),
    ``on_record`` (the answer is already in the record or the conversation), ``derivable`` (the AI can read it from what it holds or it is the AI's own task),
    ``standing`` (a standing answer of the person covers it), ``person_supplied`` (false for a setting nobody asks an end user), ``can_answer`` (false when no person
    can answer), ``candidates`` (how many alternatives the solution names), ``reversible``, ``free`` and ``internal`` (it touches nothing the person owns or sees).
    ``context`` may carry ``standing`` (the input names the person's Representative holds standing answers for; Consciousness reads them from its preferences). Returns ``answerer`` (``human`` or ``ai-representative``), ``way`` (``only-a-person``,
    ``confirm-default``, ``never-ask`` or ``offer-buttons``), ``ask`` (whether anyone is put a question), ``mode`` (how it is shown), ``buttons`` (how many choices, with a
    pass that lets the AI default stand where there is a default) and ``reason``. ``decide`` is the same decision in the shape of Decide when to ask a person. Never raises."""

    def choose(self, pending: Mapping[str, Any], person: str = "", context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]: ...
