"""Which sections of a guide answer a message, and whether the message asks for something outside what the assistant may do here.

A word search finds a section only when the person used the guide's words: "can I share it with my wife" misses "Sharing a quest", and "What is a quest?" is all common words. So the
words only shortlist, and one cheap call chooses from the shortlist by meaning. The same call says whether the message asks for something outside the consumer's stated ``scope`` (such as
a plan that only answers questions), so the reply and any offer beside it follow one judgment. Code reads the reply; the message's own words are never matched. Standard library only."""
import logging
from dataclasses import dataclass
from typing import Any, List, Optional, Sequence

from hubofhubs.intelligence.critical_thinking.goal_completion.critical_data import parsed

log = logging.getLogger("hubofhubs.sections_that_answer")
MESSAGE_CHARS = 1500
CONVERSATION_CHARS = 1500
SECTIONS_PROMPT = """A person wrote to an assistant:

{message}
{conversation}
What the assistant can do here:
{scope}

These sections of its guide are available, by number:

{sections}

1. Which sections would a careful guide open to answer the message? Judge by meaning: the person may use other words than the guide. Take every section that could hold the answer or a part of it, the likeliest first, at most {most}. When it asks the assistant to do something in the product, take the sections that tell the person how to do it themselves. When the message is not something a guide answers, choose none.
2. Does the message ask for something OUTSIDE what the assistant can do here? A question about the product itself (what it is, whether it has a feature, how to do something in it, what it costs) is inside. Asking the assistant to do the thing, or asking about the person's own records, is outside when the description above leaves it out.

Reply with JSON only: {{"sections": [<numbers, possibly none>], "outside": true or false}}"""


@dataclass
class SectionsChosen:
    """``sections``: positions in the offered list, likeliest first. ``outside``: the message asks for something the scope leaves out."""
    sections: List[int]
    outside: bool


def sections_that_answer(message: str, sections: Sequence[str], ask: Any, *, scope: str, conversation: str = "", most: int = 5) -> Optional[SectionsChosen]:
    """The choice from ``sections`` (one line each), or None when there is no message, no ``ask`` (a prompt to text), or no usable reply: the caller then keeps its own order."""
    if ask is None or not str(message or "").strip():
        return None
    listing = "\n".join(f"{n}. {' '.join(str(line or '').split())}" for n, line in enumerate(sections, 1))
    before = str(conversation or "").strip()[-CONVERSATION_CHARS:]
    try:
        said = parsed(ask(SECTIONS_PROMPT.format(message=str(message).strip()[:MESSAGE_CHARS], sections=listing, scope=scope.strip(), most=most,
                                                 conversation=f"\nThe conversation before it, only to understand it:\n{before}\n" if before else "")))
    except Exception as error:      # noqa: BLE001  the caller's own order stands
        log.info("sections not chosen: %s: %s", type(error).__name__, error)
        return None
    numbers, outside = said.get("sections"), said.get("outside")
    if not isinstance(numbers, list) or not isinstance(outside, bool):
        return None
    chosen: List[int] = []
    for number in numbers:
        if str(number).strip().isdigit() and 1 <= int(number) <= len(sections) and int(number) - 1 not in chosen:
            chosen.append(int(number) - 1)
    return SectionsChosen(chosen[:most], outside)
