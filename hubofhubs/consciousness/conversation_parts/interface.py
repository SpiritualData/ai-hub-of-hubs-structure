"""The interface of ConversationParting: a Protocol declared with ``@solution``. Importing this module runs nothing."""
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
    ``message``: a ``ConversationMessage`` or a mapping of its fields: ``sender``, ``text``, ``from_ai``, ``mentions``, ``replied_to``, ``replied_to_name``, ``replied_to_ai``, ``answered_last``.
    ``judge``: given a ``JudgementNeeded`` (``which-are-relevant``, ``which-one-fits`` or ``is-it-a-request``), returns the judgement; without one the rule stays quiet rather than guess.

    Returns ``parts`` (one for each AI that answers: ``id``, ``because``, ``asker``, ``intent_owner``, ``acts_for``, ``delegate``, ``readers``, ``open_to_others``, ``shared``, ``records_of``,
    ``conversation_only``), ``people`` (the ids of the people it names), ``unasked`` (the ids of the AIs that speak unasked) and ``names`` (what everyone is called, by id)."""

    def give(self, conversation: Any, message: Any, judge: Optional[Callable[[Any], Any]] = None) -> Mapping[str, Any]: ...
