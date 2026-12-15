"""Masking for Example Matching: ``masked(text, known_terms)`` replaces the CONTENT of a request (a person's name, a title, quoted text, a link, a date or
time, an amount) with a neutral placeholder, so that what is left is mostly its FORM, the verbs and the kinds of things asked about. A request and an example
are masked the same way before they are embedded, so "email Priya that the spec is locked" is read as "email <name> that the spec is locked" and lands near
other emails, not near other specs. No model call, no network, standard library only."""
import re
from typing import Dict, Iterable, List, Sequence

TEXT, NAME, LINK, WHEN, AMOUNT = "<text>", "<name>", "<link>", "<when>", "<amount>"
PLACEHOLDERS = (TEXT, NAME, LINK, WHEN, AMOUNT)

#: Fewer words than this after masking and the original is returned: a request that is all content has no form left to match on.
MINIMUM_WORDS = 3

#: A capitalised word that is not a name: pronouns and openers, and the names of tools that say WHICH kind of thing is asked about (so they are kept).
STOPLIST = frozenset("""i i'm i'll i've i'd quest quests ai ok okay please hey hi hello thanks thank yes no and or but if so then also now just
google gmail calendar drive docs sheets slides slack notion zoom github youtube linkedin whatsapp discord stripe""".split())

#: Private-use characters stand in for the placeholders while the steps run, so no later step reads inside one (this is what makes masking idempotent).
SENTINELS = {placeholder: chr(0xE000 + index) for index, placeholder in enumerate(PLACEHOLDERS)}
BY_SENTINEL = {sentinel: placeholder for placeholder, sentinel in SENTINELS.items()}

MONTHS = r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
LONG_MONTHS = r"(?:January|February|April|June|July|August|September|October|November|December)"
DAYS = r"(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)"
NUMBER_WORDS = r"(?:a|an|one|two|three|four|five|six|seven|eight|nine|ten|few|couple of)"
UNITS_OF_TIME = r"(?:minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?)"

#: One piece of a date or time; ``WHEN`` joins neighbouring pieces ("tomorrow at 3pm", "Friday morning") into one placeholder.
DATE_ATOM = "|".join([
    r"\d{4}-\d{2}-\d{2}",
    r"\d{1,2}/\d{1,2}(?:/\d{2,4})?",
    r"\d{1,2}:\d{2}\s?(?:[ap]\.?m\.?)?",
    r"\d{1,2}\s?[ap]\.?m\b\.?",
    r"noon|midnight",
    r"(?-i:" + MONTHS + r")\.?\s+\d{1,2}(?:st|nd|rd|th)?(?:,?\s+\d{4})?",
    r"\d{1,2}(?:st|nd|rd|th)?\s+(?:of\s+)?(?-i:" + MONTHS + r")\b(?:,?\s+\d{4})?",
    r"(?-i:" + LONG_MONTHS + r")(?:,?\s+\d{4})?",
    r"(?:the\s+)?\d{1,2}(?:st|nd|rd|th)\b",
    r"today|tonight|tomorrow|yesterday",
    r"(?:this|next|last|every)\s+(?:morning|afternoon|evening|night|week|weekend|month|year|quarter|" + DAYS + r")",
    r"in\s+(?:\d+|" + NUMBER_WORDS + r")\s+" + UNITS_OF_TIME,
    r"(?:\d+|" + NUMBER_WORDS + r")\s+" + UNITS_OF_TIME + r"\s+(?:ago|from now)",
    r"end of (?:the\s+)?(?:day|week|month|quarter|year)",
    DAYS + r"s?",
    r"(?:morning|afternoon|evening)",
])
WHEN_PATTERN = re.compile(r"(?:\b(?:on|at)\s+)?\b(?:" + DATE_ATOM + r")(?:(?:,?\s+(?:at|@)\s+|,?\s+|\s*[-–]\s*)(?:" + DATE_ATOM + r"))*\b\.?", re.IGNORECASE)

QUOTED = [re.compile(pattern) for pattern in (
    r"“[^”]*”", r"\"[^\"]*\"",
    r"(?<![\w])‘[^’]*’(?![\w])", r"(?<![\w])'[^']*'(?![\w])",
)]
#: ``to: ...``, ``titled: ...``: after a colon that follows one of these words the rest of the request is a payload.
PAYLOAD = re.compile(r"\b(?:to|titled|title|called|named|saying|says|message|note|subject|body|text|reply|description|caption)\s*:\s*\S.*$", re.IGNORECASE | re.DOTALL)
LINKS = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+|(?:https?://|www\.)\S+|\b[\w-]+(?:\.[\w-]+)*\.(?:com|org|net|io|co|edu|gov|app|dev)\b(?:/\S*)?", re.IGNORECASE)
AMOUNT_PATTERN = re.compile(
    r"[$€£]\s?\d[\d,]*(?:\.\d+)?(?:\s?[kKmM]\b)?|\b\d[\d,]*(?:\.\d+)?\s?(?:%|percent\b|dollars?\b|usd\b|eur\b|euros?\b|k\b|points?\b|wp\b|mb\b|gb\b|kb\b|"
    + UNITS_OF_TIME + r"\b)", re.IGNORECASE)
WORD = re.compile(r"[A-Za-z][A-Za-z'’-]*")


def protect(text: str) -> str:
    """Swaps placeholders already in ``text`` for their sentinels, so a second masking leaves them as they are."""
    for placeholder, sentinel in SENTINELS.items():
        text = text.replace(placeholder, sentinel)
    return text


def restore(text: str) -> str:
    return "".join(BY_SENTINEL.get(char, char) for char in text)


def mask_quoted(text: str) -> str:
    for pattern in QUOTED:
        text = pattern.sub(SENTINELS[TEXT], text)
    return PAYLOAD.sub(lambda m: m.group(0).split(":", 1)[0] + ": " + SENTINELS[TEXT], text)


def mask_known(text: str, known_terms: Iterable[str]) -> str:
    """Each known term, longest first, whole words, case-insensitive."""
    for term in sorted({" ".join(str(t).split()) for t in known_terms if str(t).strip()}, key=lambda t: (-len(t), t.lower())):
        text = re.sub(r"(?<!\w)" + r"\s+".join(re.escape(part) for part in term.split()) + r"(?!\w)", SENTINELS[NAME], text, flags=re.IGNORECASE)
    return text


def mask_capitalised(text: str) -> str:
    """Runs of capitalised words that do not start a sentence become one name. A word starts a sentence when it is first, or follows ``. ! ? :`` or a line break."""
    out: List[str] = []
    position = 0
    start_of_sentence = True
    run_start = None
    pieces = list(re.finditer(r"\S+", text))
    for index, piece in enumerate(pieces):
        token = piece.group(0)
        core = token.strip("\"'()[]{},;.!?:’“”")
        capital = bool(core) and core[0].isupper() and any(c.islower() for c in core[1:]) and core.lower() not in STOPLIST and not any(c in SENTINELS.values() for c in core)
        if capital and not start_of_sentence:
            if run_start is None:
                run_start = piece.start()
            run_end = piece.end() - (len(token) - len(token.rstrip(",;.!?:)\"'’”")))
        else:
            if run_start is not None:
                out.append(text[position:run_start] + SENTINELS[NAME])
                position, run_start = run_end, None
        start_of_sentence = token.rstrip("\"')]").endswith((".", "!", "?", ":")) or "\n" in text[piece.end():piece.end() + 1]
        if run_start is not None and token.rstrip("\"')]").endswith((",", ";", ".", "!", "?", ":")):
            out.append(text[position:run_start] + SENTINELS[NAME])
            position, run_start = run_end, None
    if run_start is not None:
        out.append(text[position:run_start] + SENTINELS[NAME])
        position = run_end
    return "".join(out) + text[position:]


def tidy(text: str) -> str:
    """One space between words, and a placeholder repeated next to itself said once."""
    text = " ".join(text.split())
    return re.sub(r"(" + "|".join(SENTINELS.values()) + r")(?:[\s,]*\1)+", r"\1", text)


def masked(text: str, known_terms: Sequence[str] = ()) -> str:
    """``text`` with its content replaced by placeholders, in this order: quoted spans and a payload after ``to:`` or ``titled:`` (``<text>``); each of
    ``known_terms`` (``<name>``: titles and people's names the product already knows, longest first, whole words, any case); emails and links (``<link>``);
    dates and times (``<when>``); numbers with units or currency (``<amount>``); capitalised words in mid-sentence that are not in the small stoplist
    (``<name>``). Verbs and the nouns that name kinds of things are kept. Masking twice gives what masking once gives. When fewer than ``MINIMUM_WORDS``
    words remain, ``text`` itself is returned, so the result is never empty."""
    original = str(text or "")
    work = protect(original)
    work = mask_quoted(work)
    work = mask_known(work, known_terms)
    work = LINKS.sub(SENTINELS[LINK], work)
    work = WHEN_PATTERN.sub(lambda m: SENTINELS[WHEN] + (" " if m.group(0).endswith(" ") else ""), work)
    work = AMOUNT_PATTERN.sub(SENTINELS[AMOUNT], work)
    work = mask_capitalised(work)
    result = restore(tidy(work))
    return result if len(result.split()) >= MINIMUM_WORDS else original
