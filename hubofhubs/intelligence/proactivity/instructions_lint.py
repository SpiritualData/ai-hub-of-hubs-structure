"""The measurable part of the standing instructions metric: what a script can count without a reader.

Standing instructions are the text a recurring run reads as its prompt. Size against a budget, the lines that look like state
or a log (a dated line, a deploy or uncommitted-change note), the web addresses written into the text and any em dash are
counted here. Whether a rule names the problem it prevents, whether a detail changes without the purpose changing, whether a fact
is copied from another file and whether the purpose comes first need a reader, and are scored by one (see the metric's record).
Standard library only; no model call is made here."""
import re

FULL_SCORE_AT = 4000   # characters at or under which size scores 1
ZERO_SCORE_AT = 8000   # characters at or over which size scores 0 (the common cap of the field that holds the text)

_DATED = re.compile(r"^\s*(?:[-*]\s*)?(?:\[?\d{4}-\d{2}-\d{2}\]?|\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\b)")
_STATE_NOTE = re.compile(r"\b(?:uncommitted|deployed? from|menu item|footer link|nav(?:igation)? (?:item|link)|revert (?:them|it))\b", re.I)
_URL = re.compile(r"https?://\S+")
_QUOTED = re.compile(r"\"([^\"\n]+)\"|\u201c([^\u201d\n]+)\u201d")


def size_score(text: str, full: int = FULL_SCORE_AT, zero: int = ZERO_SCORE_AT) -> float:
    """1 at or under ``full`` characters, 0 at or over ``zero``, linear between."""
    n = len(text)
    if n <= full:
        return 1.0
    if n >= zero:
        return 0.0
    return round(1 - (n - full) / (zero - full), 4)


CLAUSE_END = re.compile(r"[.;:!?]")
FORBIDS = re.compile(r"\b(?:no|never|not)\b", re.I)


def state_note(line: str) -> bool:
    """A deploy, uncommitted-change or menu note, unless its clause only forbids such notes ("no menu items, deploy notes")."""
    return any(not FORBIDS.search(CLAUSE_END.split(line[:m.start()])[-1]) for m in _STATE_NOTE.finditer(line))


def log_like_lines(text: str) -> list[str]:
    """Lines that read as a log or a state note, not an instruction: a dated line or a deploy or uncommitted-change note."""
    return [ln.strip() for ln in text.splitlines() if _DATED.match(ln) or state_note(ln)]


def addresses(text: str) -> list[str]:
    """Web addresses written into the text; a link a run needs belongs in a file it reads, with a pointer here."""
    return _URL.findall(text)


def quoted_characters(text: str) -> int:
    """Characters inside quotation marks: the words marked as a person's own (typos corrected). Read beside the size score, because a
    text mostly made of the person's quoted words cannot be shortened by trimming AI-written text; the next step then is to move the
    words a run needs only sometimes into the specification or index, quoted, not to cut them."""
    return sum(len(a or b) for a, b in _QUOTED.findall(text))


def lint(text: str) -> dict:
    """The counted facts about one instruction text."""
    return {
        "characters": len(text),
        "size_score": size_score(text),
        "log_like_lines": len(log_like_lines(text)),
        "addresses": len(addresses(text)),
        "quoted_characters": quoted_characters(text),
        "em_dash": "\u2014" in text,
    }
