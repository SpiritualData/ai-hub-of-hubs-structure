"""Words and keys that hold in any script. A rule written for Latin letters finds no word in Japanese or Russian: names there got empty keys, so two different things became one, and what
somebody said was never found again in their own words."""
from __future__ import annotations

import hashlib
import re
from typing import List

#: Scripts written without a space between words: Thai to Myanmar, Khmer, kana and Chinese characters.
UNSPACED = "\u0e00-\u0fff\u1000-\u109f\u1780-\u17ff\u3041-\u30fa\u30fc-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U0003134f"
WORD = re.compile(rf"[{UNSPACED}]|[^\W{UNSPACED}]+")
PAIR = re.compile(rf"(?=([{UNSPACED}]{{2}}))")
CHARACTERS_PER_WORD = 2      # about what a word takes in a script without spaces


def words_in(text: str) -> List[str]:
    """The words in lower case; in a script without spaces each character stands alone, since nothing marks where a word ends."""
    return WORD.findall(str(text or "").lower())


def size_of(words: List[str]) -> float:
    """How many words that is, whatever the script."""
    return sum(1 / CHARACTERS_PER_WORD if PAIR.match(word * 2) else 1 for word in words)


def stems_of(text: str) -> set:
    """What two texts have to share to be about the same: the start of each longer word and each number, and in a script without spaces each two characters that stand together."""
    lowered = str(text or "").lower()
    return {word[:4] for word in words_in(lowered) if len(word) >= 3 or word.isdigit()} | set(PAIR.findall(lowered))


def key_of_name(name: str, limit: int = 60, words: int = 0) -> str:
    """The key a name gets, the same each time: ESOI's own way for any script, and where it is too long, its start with a short hash of the whole, so that no two names become one."""
    from esoi.structure.intent_registry.tables import id_of
    key = id_of(name, words)
    if not key:
        raise ValueError(f"the name {name!r} has no letter or digit")
    return key if len(key) <= limit else f"{key[:limit - 9].strip('-')}-{hashlib.sha1(key.encode('utf-8')).hexdigest()[:8]}"
