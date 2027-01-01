"""The interfaces of ConversationParting and RequestCoordinating: each a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Callable, Mapping, Optional, runtime_checkable

from esoi import solution


@solution("give-each-participant-a-part-in-a-conversation", kind="event", entry="give",
          example={"conversation": {"participants": [{"id": "ann", "name": "Ann"}, {"id": "nova", "name": "Nova", "kind": "AI", "acts_for": "ann"}]},
                   "message": {"sender": "ann", "text": "What is next?"}})
@runtime_checkable
class ConversationParting(typing.Protocol):
    """Says whom one message of a conversation is for and what part each AI that answers has in it.

    ``conversation``: a ``Conversation`` or a mapping of its fields: ``participants`` (each with ``id``, ``name``, ``kind`` (``human`` or ``AI``), ``acts_for``, ``area``, ``description``,
    ``also_ids``, ``also_names``), ``answers`` (``when-addressed``, ``when-relevant`` or ``always``), ``open_to_others``, ``takes_up_requests``, ``intent_owner``, ``called`` and ``stand_in``.
    ``message``: a ``ConversationMessage`` or a mapping of its fields: ``sender``, ``text``, ``from_ai``, ``mentions``, ``replied_to``, ``replied_to_name``, ``replied_to_ai``, ``answered_last``, ``answering``.
    ``judge``: given a ``JudgementNeeded`` (``which-are-relevant``, ``which-one-fits``, ``is-it-a-request`` or ``does-it-follow-up``), returns the judgement; without one the rule stays quiet rather than guess.

    Returns ``parts`` (one for each AI that answers: ``id``, ``because``, ``asker``, ``intent_owner``, ``acts_for``, ``delegate``, ``readers``, ``open_to_others``, ``shared``, ``records_of``,
    ``conversation_only``), ``people`` (the ids of the people it names), ``unasked`` (the ids of the AIs that speak unasked) and ``names`` (what everyone is called, by id)."""

    def give(self, conversation: Any, message: Any, judge: Optional[Callable[[Any], Any]] = None) -> Mapping[str, Any]: ...


@solution("coordinate-requests-that-run-at-the-same-time", kind="event", entry="coordinate",
          example={"running": [{"id": "r1", "asker": "ann", "ai": "nova", "text": "Draft the plan", "changing": ["plan"]}],
                   "request": {"asker": "ann", "ai": "nova", "text": "Keep it to one page"}})
@runtime_checkable
class RequestCoordinating(typing.Protocol):
    """Says how one new request relates to the requests still running.

    ``running``: ``RunningRequest`` values or mappings of their fields: ``id``, ``asker``, ``ai``, ``text``, ``changing`` (what it is changing), ``message_ids`` (the messages of the
    request and its run), ``asker_name``, ``ai_name``; oldest first.
    ``request``: a ``NewRequest`` or a mapping of its fields: ``asker``, ``text``, ``ai``, ``id``, ``replied_to`` (who wrote the message it answers), ``replied_to_message`` (that
    message's id), ``changing``, ``asker_name``, ``ai_name``.
    ``intent_owner``: who has the intent the conversation serves. ``may_change_running``: who besides the asker may join or replace a running request (``intent-owner`` or ``nobody``).
    ``judge``: given a ``RelationNeeded``, returns ``{running id: relation}`` (or ``{running id: {"relation", "why"}}``); without one, what facts do not settle runs apart.

    Returns ``relation`` (``apart``, ``joins``, ``replaces``, ``waits`` or ``same``), ``with_request`` (the running id, empty when apart), ``with_requests`` (all of them, several
    only for replaces and waits), ``after`` (the running ids to finish before this one changes anything) and ``reason``."""

    def coordinate(self, running: Any, request: Any, intent_owner: str = "", may_change_running: str = "intent-owner",
                   judge: Optional[Callable[[Any], Any]] = None) -> Mapping[str, Any]: ...
