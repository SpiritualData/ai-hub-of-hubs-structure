"""How sure a person is of an answer. The scale itself (levels 0 Open, 0.25 Guessing, 0.5 Between a few, 0.75 Leaning, 1 Decided, and n/a for an AI draft the person
has not seen) is ESOI's, the named scale ``certainty`` (``esoi.named_scale("certainty")``); the hub holds none of its texts. This module only turns what a caller
or a person gives into the scale's number, and reads a level from how a person phrased their sureness (one model call, so it stays in the hub). Who gave the
answer ("person" or "ai draft") is kept apart from certainty. Imports ``esoi`` lazily."""
import json
import re
from typing import Any, Callable, Mapping, Optional

from esoi import implementation

#: The words the Application Question document uses, mapped to the scale's numbers before the scale reads them.
OLDER_WORDS = {"decided": 1.0, "between a few": 0.5, "not sure": 0.0}
NOT_APPLICABLE = "n/a"
FENCE = re.compile(r"^```(?:json)?\s*|\s*```$")


def load_scale() -> Any:
    """ESOI's named scale ``certainty`` (the one place the hub reaches it, so a test can stand in for it)."""
    import esoi
    return esoi.named_scale("certainty")


def scale_of(scale: Any = None) -> Any:
    return scale if scale is not None else load_scale()


def top_level(scale: Any = None) -> float:
    """The scale's highest level (Decided): the only one that is not open to experiment."""
    return max(float(v) for v, _ in scale_of(scale).levels)


def pass_level(scale: Any = None) -> Optional[float]:
    """The level from which an answer is safe to act on, as the scale states it (``pass_level``); None when the scale states none, so nothing is called safe."""
    for attribute in ("pass_level", "pass_value", "pass_mark"):
        found = getattr(scale_of(scale), attribute, None)
        if found is not None:
            return float(found)
    return None


def number_of(certainty: Any, scale: Any = None) -> Optional[float]:
    """The scale's number for a number, a numeric string, a level's phrase or one of the document's three older words; None for no certainty, "n/a" or an unseen
    draft. Raises ValueError (ESOI's ScaleError is one) for anything the scale does not define."""
    if certainty is None or (isinstance(certainty, str) and certainty.strip().lower() == NOT_APPLICABLE):
        return None
    if isinstance(certainty, str) and " ".join(certainty.lower().split()) in OLDER_WORDS:
        certainty = OLDER_WORDS[" ".join(certainty.lower().split())]
    given = scale_of(scale).value_of(certainty)
    if given is None or (isinstance(given, str) and given.strip().lower() == NOT_APPLICABLE):
        return None
    return float(given)


def name_of(number: Optional[float], scale: Any = None) -> Optional[str]:
    """The scale's phrase for a number (None for no certainty)."""
    return None if number is None else str(scale_of(scale).name_of(number))


def meaning_of(number: Optional[float], scale: Any = None) -> str:
    """What the level means for the person, as the scale states it ("" for no certainty)."""
    if number is None:
        return ""
    held = scale_of(scale)
    return str(held.meaning(held.level_at(number)))


def phrases(scale: Any = None) -> str:
    """The scale's levels as lines of "phrase: meaning", for a prompt."""
    held = scale_of(scale)
    return "\n".join(f"- {name_of(v, held)}: {meaning_of(v, held)}" for v, _ in held.levels)


READ_CERTAINTY = "read-how-sure-a-person-is-from-their-words"      # the prompt solution of this reading (records: solutions.csv beside this file)


def certainty_from_words(text: str, ask: Callable[[str], str], scale: Any = None) -> Optional[str]:
    """The scale phrase a person's words express about their sureness ("probably", "I think", "definitely", "no idea"), by one small model call; None when the words
    say nothing about it, the reply is not one of the scale's phrases, the scale is unavailable or ``ask`` fails. Never raises. ``number_of`` turns the phrase
    into the number. The prompt is formed from the solution's own record by the Solution Prompts path (``read-how-sure-a-person-is-from-their-words``)."""
    if not str(text or "").strip():
        return None
    try:
        from pathlib import Path
        from hubofhubs.world.model_plumbing.solution_prompts.records import own_records
        from hubofhubs.world.model_plumbing.solution_prompts.render import run_prompt
        held = scale_of(scale)
        read = run_prompt(own_records(Path(__file__).parent), READ_CERTAINTY, {"words": str(text), "levels": phrases(held)}, ask, certainty=False)      # the level is the value: a second sureness beside it is taken for it
        level = read.values.get("level")
        number = number_of(level, held) if level else None
        return name_of(number, held)
    except Exception:      # noqa: BLE001  an unreadable reply or a missing scale is no level
        return None


@implementation(READ_CERTAINTY, "formed_prompt")
class FormedPrompt:
    """Reads the level through the Solution Prompts path with this solution's own record."""
    REQUIRES = ()

    def read(self, words: str, ask: Callable[[str], str]) -> Optional[str]:
        return certainty_from_words(words, ask)
