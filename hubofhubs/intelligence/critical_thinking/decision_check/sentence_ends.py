"""Where a sentence ends: the one pattern every check that cuts a reply into sentences starts from.

A title or a short form ends in a period and is no sentence end: cut after "Dr.", a check judged and rewrote half a sentence, and "The only note from Dr. Okafor is dated ..."
became "Okafor is dated ...". ``AFTER_END`` is a zero-width match right after an end mark; a caller adds the whitespace and what may follow. Standard library only."""
import re
from typing import List

# Short forms a capital or a figure often follows, so the usual test (end mark, space, capital) reads them as an end. "etc.", "a.m." and "No." are left out: they do end sentences.
SHORT_FORMS = ("Dr", "Mr", "Mrs", "Ms", "Mx", "Prof", "Rev", "Fr", "Sr", "Jr", "St", "Gen", "Sen", "Rep", "Capt", "Lt", "Sgt", "vs", "Fig", "Eq", "approx", "e.g", "i.e", "cf")
AFTER_END = "".join(rf"(?<!\b{re.escape(form)}\.)" for form in SHORT_FORMS) + r"(?<=[.!?])"
SENTENCE_BREAK = re.compile(AFTER_END + r"\s+|\n+")


def sentences(text: str) -> List[str]:
    """The non-empty sentences and lines of ``text``, in order."""
    return [part.strip() for part in SENTENCE_BREAK.split(str(text or "")) if part and part.strip()]
