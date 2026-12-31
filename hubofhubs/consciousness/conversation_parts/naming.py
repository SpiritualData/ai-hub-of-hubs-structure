"""What everyone in a conversation is called, so that a person and the AI that bears their name are never taken for each other. Standard library only."""
import re
from collections import Counter
from typing import Dict, Tuple

from hubofhubs.consciousness.conversation_parts.participants import Conversation, Participant

MARK = "(AI)"
UNNAMED = {True: "AI", False: "Member"}


def plain(name: str) -> str:
    """The name without the mark of an AI."""
    return re.sub(r"\s*\(AI\)\s*$", "", (name or "").strip(), flags=re.IGNORECASE)


def names_of(one: Participant) -> Tuple[str, ...]:
    """Every plain name the participant goes by, its own first."""
    return tuple(dict.fromkeys(n for n in (plain(raw) for raw in (one.name, *one.also_names)) if n))


def speaker_label(name: str, is_ai: bool = False) -> str:
    """How a speaker is shown when only a name is known, such as one who has left."""
    bare = plain(name)
    return bare or UNNAMED[False] if not is_ai else f"{bare} {MARK}" if bare else UNNAMED[True]


def speaker_names(conversation: Conversation, reader: str = "") -> Dict[str, str]:
    """``{id: name}`` for everyone here, no two alike: an AI bears the mark, two AIs of one name are told apart by the person each acts for, and what is still alike is numbered.
    For ``reader`` its own lines are marked as its own, so an AI does not take another's words for its own."""
    here = conversation.participants + ((conversation.stand_in,) if conversation.stand_in and not conversation.ais else ())
    shown = [speaker_label(one.name, one.is_ai) for one in here]
    alike = Counter(name.lower() for name in shown)
    for at, one in enumerate(here):
        person = conversation.human(one.acts_for) if one.is_ai else None
        if alike[shown[at].lower()] > 1 and person and person.name:
            shown[at] = f"{plain(one.name) or UNNAMED[True]} (AI, acts for {person.name})"
    met: Counter = Counter()
    for at, name in enumerate(shown):
        met[name.lower()] += 1
        if met[name.lower()] > 1:
            shown[at] = f"{name} {met[name.lower()]}"
    return {ident: name + (" (you)" if reader and reader in (one.id, *one.also_ids) else "") for one, name in zip(here, shown) for ident in (one.id, *one.also_ids)}
