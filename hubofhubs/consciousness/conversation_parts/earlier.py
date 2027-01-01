"""How much of a conversation's earlier messages an AI reads, the same for one person with an AI and for many of both.

The newest messages are read whole. Older ones are still read, since what somebody said twenty messages ago ("I'll bring the blanket") is what people ask
about later, but shortened: an AI's older reply to its beginning, a person's message only when it is very long.
"""
from typing import Any, Iterable, List, Tuple

#: How many earlier messages an AI reads, and how many of them, the newest, whole.
EARLIER_MESSAGES_READ, READ_WHOLE = 40, 12
OLDER_AI_CHARS, OLDER_PERSON_CHARS = 300, 1500
CUT = " [...]"


def earlier_as_read(messages: Iterable[Tuple[str, bool]]) -> List[Tuple[str, bool]]:
    """For ``messages`` (each its text and whether an AI wrote it, oldest first), the ones an AI reads: each its text as read and whether it is among the
    newest, which are read whole. The list holds the last ``EARLIER_MESSAGES_READ``, so its entries stand for the last ones given."""
    given = list(messages)[-EARLIER_MESSAGES_READ:]
    return [as_read(text, from_ai, newer) for newer, (text, from_ai) in zip(reversed(range(len(given))), given)]


def as_read(text: Any, from_ai: bool, newer: int) -> Tuple[str, bool]:
    text, whole = str(text or ""), newer < READ_WHOLE
    most = OLDER_AI_CHARS if from_ai else OLDER_PERSON_CHARS
    return (text if whole or len(text) <= most else text[:most].rsplit(" ", 1)[0] + CUT), whole
