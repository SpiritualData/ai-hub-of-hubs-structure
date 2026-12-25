"""The interface of AskCarrying: a Protocol declared with ``@solution``, and the ports of its job (answers store, runner, classifier). Importing this module runs nothing."""
import typing
from typing import Any, Callable, Mapping, Optional, Sequence, runtime_checkable
from esoi import solution
from hubofhubs.consciousness.asks_and_answers.words import Runner, Classifier  # noqa: F401  (the words of the interface sit beside it: this module holds only the Protocol)


class AnswersStore(typing.Protocol):
    """Where answered ask ids are kept so one ask is answered once: ``read`` returns ``{ask id: record}`` and ``write`` replaces it. The file arm keeps it in one JSON file; the memory arm
    in the process. Whoever owns the store serializes the read-then-write of one answer (the arm holds one lock)."""

    def read(self) -> Mapping[str, Any]: ...

    def write(self, data: Mapping[str, Any]) -> None: ...


@solution("carry-an-ask-to-a-person-and-the-answer-back", kind="event", entry="offer", example={"person": "person-1"})
@runtime_checkable
class AskCarrying(typing.Protocol):
    """Carries what a person should decide next to that person as an ask, and the person's answer back. An ask is a neutral mapping: ``id``, ``kind``, ``text``, ``buttons`` (each
    ``{"choice_id", "label"}`` and, for the one that postpones, ``"later": true``) and always one "different topic" button. ``offer(person, focus)`` returns ``{"ok", "asks": [ask], "error"}``
    for the open asks of one person and never raises; ``answer(person, ask_id, choice_id)`` applies the chosen button, once per ask, from the source's own record and never from the button
    or the request text, and returns ``{"ok", "status", "message"}``; ``route(text, ...)`` says what a reply is about: an explicit button, an explicit focus, a classification of free
    text, else one question with two buttons. An ask that ``takes`` words has no button that applies anything: ``reply_in_words(person, words, ask, intent, new, reply_to)`` reads the reply with the
    caller's model call ``ask`` and writes what it says, once, or says what stands in the way; ``reply_to`` is the id of the ask, or the ``applied_id`` of the line, the words answer. ``person`` is the authenticated person's key given by the caller, never read from request text. It orders nothing (Prioritization does that),
    decides nothing about whether to ask (Judgment Calls does that) and shows nothing (the consumer's surface does that)."""

    def offer(self, person: str, focus: str = "") -> Mapping[str, Any]: ...

    def answer(self, person: str, ask_id: str, choice_id: str) -> Mapping[str, Any]: ...

    def reply_in_words(self, person: str, words: str, ask: Callable[[str], str], intent: str = "", new: bool = False, reply_to: str = "") -> Mapping[str, Any]: ...

    def route(self, text: str = "", *, choice_id: str = "", ask_id: str = "", focus: str = "", open_asks: Sequence[Mapping[str, Any]] = (),
              focus_candidates: Sequence[Mapping[str, str]] = ()) -> Mapping[str, Any]: ...
