"""The arm of Give each participant a part in a conversation: one rule, with what differs between chats as parameters. Standard library and ``esoi`` only."""
from typing import Any, Callable, Mapping, Optional

from esoi import implementation

from hubofhubs.consciousness.conversation_parts.addressing import whom_it_is_for
from hubofhubs.consciousness.conversation_parts.naming import speaker_names
from hubofhubs.consciousness.conversation_parts.participants import conversation_of, message_of


@implementation("give-each-participant-a-part-in-a-conversation", "one_rule_for_every_chat")
class OneRuleForEveryChat:
    """The rule of ``addressing`` and the names of ``naming`` over the same facts, as plain data."""
    REQUIRES = ()     # rules only; judgements come from the caller

    def give(self, conversation: Any, message: Any, judge: Optional[Callable[[Any], Any]] = None) -> Mapping[str, Any]:
        here = conversation_of(conversation)
        return {**whom_it_is_for(here, message_of(message), judge).as_data(), "names": speaker_names(here)}
