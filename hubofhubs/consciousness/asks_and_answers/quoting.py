"""What code can tell from a person's words without a model: whether something was quoted, whether an answer is in their words, how sure a marker says they are, and whether a reply is a plain yes."""
import difflib
import re
from typing import Any, List, Sequence, Tuple

#: Words that carry no meaning of their own, so an answer may add or drop them.
EMPTY = frozenset("a an the to of at in on for and or i im ive id my me we our us you your it is be am pm will would".split())
#: Markers of how sure somebody is, the weakest first, so that a hedge wins over a promise in the same sentence.
SURE = (
    ("Guessing", ("maybe", "might", "perhaps", "could", "not sure", "possibly", "thinking about", "thinking of", "an idea", "quiza", "quizá", "quizas", "quizás", "tal vez", "no estoy seguro",
                  "no estoy segura", "peut-être", "vielleicht", "talvez")),
    ("Leaning", ("i'd love to", "we'd love to", "i would love to", "i'd like to", "we'd like to", "i would like to", "probably", "i think", "hope to", "meaning to", "me gustaría", "me gustaria")),
    ("Decided", ("settled", "decided", "i will", "we will", "i'll", "we'll", "i'm going to", "i am going to", "we're going to", "we are going to", "im gonna", "i'm gonna", "definitely", "voy a", "vamos a")),
)
CORRECTIONS = ("actually", "no wait", "wait no", "i mean", "make it", "scratch that", "rather", "mejor dicho")
#: A reply made of these alone is a yes to what was shown.
YES = frozenset("yes yeah yep yup ok okay good great fine right correct perfect sure keep agreed exactly si sí vale claro oui ja sim".split())
BESIDE_YES = frozenset("all that thats that's is it them everything looks sounds to me so very please thanks thank you todo bien".split())
#: The words that open a reason for a choice.
BECAUSE = ("because", "since", "so that", "so i", "so we", "so it", "porque", "ya que", "para que", "parce que", "weil", "car", "pois")
SENTENCE = re.compile(r"[^.!?\n;]+[.!?;]*|[.!?]+")
IN_BRACES = re.compile(r"\{(\w+)\}")


def words_of(text: Any) -> str:
    """The text as bare lower-case words."""
    return " ".join(re.findall(r"[^\W_]+", str(text or "").lower().replace("’", "'").replace("'", "")))


def quoted(quote: Any, said: Sequence[str]) -> bool:
    """Whether the quote stands in what was said, by ESOI's own rule."""
    from esoi.structure.library_adoption.take_answers import said_so
    return isinstance(quote, str) and bool(quote.strip()) and said_so(quote, said)


def in_their_words(answer: Any, words: str) -> bool:
    """Whether an answer is what they said: every number of it and four in five of its other words are theirs, a typing mistake allowed."""
    if quoted(answer, [words]):
        return True
    theirs = words_of(words).split()
    mine = [w for w in words_of(answer).split() if w not in EMPTY]
    close = [w for w in mine if w in theirs or (not w.isdigit() and difflib.get_close_matches(w, theirs, 1, 0.75))]
    return bool(mine) and len(close) >= 0.8 * len(mine) and all(w in theirs for w in mine if any(c.isdigit() for c in w))


def sentences(words: str) -> List[str]:
    """Their words cut into sentences, each as they wrote it."""
    return [s.strip() for s in SENTENCE.findall(words) if words_of(s)]


def sentence_of(quote: str, words: str) -> str:
    """The sentence of theirs a quote stands in, with a short remark that follows it (``Not sure.``); the quote itself where it spans several."""
    found = sentences(words)
    for n, sentence in enumerate(found):
        if words_of(quote) in words_of(sentence):
            after = found[n + 1] if n + 1 < len(found) else ""
            return f"{sentence} {after}" if after and len(words_of(after).split()) <= 3 and marked_sureness(after)[0] else sentence
    return quote


def marked_sureness(text: str) -> Tuple[str, str]:
    """``(level, their words that show it)`` from the markers of a text, or two empty texts."""
    for level, markers in SURE:
        for marker in markers:
            found = re.search(rf"(?<![\w']){re.escape(marker)}(?![\w'])", text.replace("’", "'"), re.I)
            if found:
                return level, text[found.start():found.end()]
    return "", ""


CLAUSE = re.compile(r",?\s+(?:and|but|y|pero)\s+|;")


def spoken_about(quote: str, words: str, others: Sequence[str]) -> str:
    """The part of their sentence that speaks of one thing they would do: its clause, the clauses beside it that name no other thing, and what the sentence opens with before a colon."""
    sentence = sentence_of(quote, words)
    clauses = [c for c in CLAUSE.split(sentence) if words_of(c)]
    mine = next((n for n, c in enumerate(clauses) if words_of(quote) in words_of(c)), None)
    if mine is None:
        return sentence
    taken = [n for n, c in enumerate(clauses) if n != mine and any(words_of(o) and words_of(o) in words_of(c) for o in others)]
    low = max((n + 1 for n in taken if n < mine), default=0)
    high = min((n for n in taken if n > mine), default=len(clauses))
    head = sentence.partition(":")[0] if ":" in sentence else ""
    return " ... ".join(dict.fromkeys([p for p in (head,) if p and words_of(p) not in words_of(" ".join(clauses[low:high]))] + clauses[low:high]))


def reason_given(reason: str, answer: str, words: str) -> str:
    """Why they chose an answer, copied: quoted words of theirs that a word such as because opens or leads to, in the sentence of the answer. Else empty."""
    reason = str(reason or "").strip(" .,;")
    if not reason or not quoted(reason, [words]) or words_of(reason) == words_of(answer):
        return ""
    low = words.replace("’", "'").lower()
    start = low.find(reason.replace("’", "'").lower())
    if start < 0:
        return ""
    reason = words[start:start + len(reason)]
    lead = words_of(low[max(0, start - 14):start])
    opened = any(words_of(reason).startswith(f"{m} ") for m in BECAUSE) or any(f" {lead} ".endswith(f" {m} ") for m in BECAUSE)
    near = words_of(answer) in words_of(sentence_of(reason, words)) or words_of(reason) in words_of(sentence_of(answer, words))
    return reason if opened and near else ""


def without_reason(answer: str, reason: str) -> str:
    """The answer alone, where it was given together with its reason."""
    if not reason:
        return answer
    opening = "|".join(map(re.escape, BECAUSE))
    cut = re.sub(rf"[\s,;]*\b(?:(?:{opening})\s+)?{re.escape(reason)}.*$", "", answer, flags=re.I)
    cut = re.sub(rf"[\s,;]*\b(?:{opening})\s*$", "", cut, flags=re.I)
    return cut.strip(" ,;.") or answer


def corrected_between(first: str, second: str, words: str) -> bool:
    """Whether they take the first saying back before or in the second one."""
    low, one, two = words.lower().replace("’", "'"), first.lower().replace("’", "'"), second.lower().replace("’", "'")
    start, end = low.find(one), low.find(two)
    between = low[start + len(one):end + len(two)] if 0 <= start < end else ""
    return any(re.search(rf"\b{marker}\b", between) for marker in CORRECTIONS)


def only_asked(quote: str, words: str) -> bool:
    """Whether the quote stands only in sentences that ask something."""
    holding = [s for s in sentences(words) if words_of(quote) in words_of(s)]
    return bool(holding) and all(s.rstrip().endswith("?") for s in holding)


def plain_yes(words: str) -> bool:
    """Whether a reply says yes and nothing else."""
    said = words_of(words).split()
    return bool(said) and len(said) <= 6 and any(w in YES for w in said) and all(w in YES or w in BESIDE_YES for w in said)


def says_yes(quote: str) -> bool:
    """Whether a quote holds a word of yes."""
    return any(w in YES for w in words_of(quote).split())


def capital(text: str) -> str:
    """A text as a line starts: a capital first, no full stop or comma last."""
    text = " ".join(str(text or "").split()).strip(" ,;:.-*")
    return text[:1].upper() + text[1:]


def unbraced(text: str) -> str:
    """A message with each ``{name}`` said as words, so that none reaches a person raw."""
    return IN_BRACES.sub(lambda m: m.group(1).replace("_", " "), str(text or ""))


def for_a_group(words: str) -> bool:
    """Whether they speak as more than one: we and our, never I or my."""
    said = set(words_of(words).split())
    return bool(said & {"we", "our", "us", "weve", "lets"}) and not said & {"i", "my", "me", "im", "ive", "ill"}


def speaks_as_one(text: str) -> bool:
    """Whether a text speaks as a single person."""
    return bool(set(words_of(text).split()) & {"i", "my", "me", "im", "ive", "ill"})
