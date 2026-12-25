"""Which sections of a guide answer a message, and whether the message asks for something outside what the assistant may do here.

A word search finds a section only when the person used the guide's words: "can I share it with my wife" misses "Sharing a quest", and "What is a quest?" is all common words. So the
words only shortlist, and one cheap call chooses from the shortlist by meaning. The same call says whether the message asks for something outside the consumer's stated ``scope`` (such as
a plan that only answers questions), so the reply and any offer beside it follow one judgment. Code reads the reply; the message's own words are never matched. Standard library plus the hub's recorded prompts."""
import logging
from dataclasses import dataclass
from typing import Any, List, Optional, Sequence

from hubofhubs.intelligence.critical_thinking.goal_completion.critical_data import parsed
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

log = logging.getLogger("hubofhubs.sections_that_answer")
MESSAGE_CHARS = 1500
CONVERSATION_CHARS = 1500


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
        said = parsed(ask(brief_text("sections_choose", {"message": str(message).strip()[:MESSAGE_CHARS], "sections": listing, "scope": scope.strip(), "most": most,
                                                        "conversation": "\n" + brief_text("sections_before", {"before": before}) + "\n" if before else ""})))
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
