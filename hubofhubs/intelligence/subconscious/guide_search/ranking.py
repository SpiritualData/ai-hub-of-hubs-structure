"""The words of a question against the sections of a guide: ranking, the part of a long section to read, the screen to offer and what a model chooses from.

BM25 over heading (weighted) plus body, stopwords removed, a section that covers more of the question's words first. Standard library only. The product's own
words (what its people call things, the pages about its design) come in ``GuideSettings``."""
import difflib
import math
import re
from dataclasses import dataclass, field, replace
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from hubofhubs.intelligence.subconscious.guide_search.pages import GuideSection

DEFAULT_TOP_SECTIONS = 4
SHORTLIST = 40          # sections the words find that the model chooses from, beside the opening of every page
LINE_CHARS = 160
SECTION_CHAR_CAP = 5000      # a section nearly whole: a word-matched cut dropped the step that said where to start
HEADING_WEIGHT = 3
STOPWORDS = frozenset((
    "a an and are as at be but by can could do does did for from get give has have how i if in is it "
    "its me my of on or our so that the their them then there these this to up us was we what when "
    "where which who why will with would your you should want need like make way please app page screen "
    "know don doesn didn isn something anything someone tell new thing things"
).split())
# A "where is it / how do I find it" question is answered by a guide's navigation sections.
LOCATION_WORDS = frozenset(("where", "find", "locate", "navigate", "located"))
LOCATION_HEADING_WORDS = ("find", "where to", "where is", "open the")
CUE_BOOST = 1.6
# A "should I use A or B" question is answered by a "which ... for what" or "difference" section.
CHOICE_WORDS = frozenset(("should", "difference", "between", "versus", "vs"))
CHOICE_HEADING_WORDS = ("which", "difference", " vs ", " or ")
SYNONYM_WEIGHT = 0.5
# A misspelled word the guide never uses ("remindr") searches the guide's closest word instead.
TYPO_MIN_LENGTH = 5
TYPO_CUTOFF = 0.8
BACKGROUND_FACTOR = 0.4
# A rival screen this close behind the best match means the question could be about either: offer none.
RIVAL_SCREEN_RATIO = 1.2


@dataclass(frozen=True)
class GuideSettings:
    """What a product says about its own guide. ``stopwords``: words that say nothing here (the product's name), added to the general ones.
    ``synonyms``: what its people say (a stem) to what its guide says. ``background``: path prefixes of pages about how the product is designed rather
    than used: they match many words and crowd out the how-to sections, so they only win when nothing else does. ``here``: the screen the person is
    already on, never offered."""
    stopwords: frozenset = frozenset()
    synonyms: Mapping[str, Tuple[str, ...]] = field(default_factory=dict)
    background: Tuple[str, ...] = ()
    here: str = ""


def stem(word: str) -> str:
    for suffix in ("ing", "ed", "es", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            return word[: -len(suffix)]
    return word


def tokens(text: str, stopwords: frozenset = frozenset()) -> List[str]:
    return [stem(w) for w in re.findall(r"[a-z0-9]+", (text or "").lower()) if w not in STOPWORDS and w not in stopwords and len(w) > 1]


def spelled(word: str, vocabulary: set, synonyms: Mapping[str, Tuple[str, ...]] = {}) -> str:
    """The guide's closest word for a word the guide never uses (a typo such as "remindr"), else the word."""
    if word in vocabulary or len(word) < TYPO_MIN_LENGTH or word in synonyms:
        return word
    close = difflib.get_close_matches(word, vocabulary, n=1, cutoff=TYPO_CUTOFF)
    return close[0] if close else word


def score_sections(question: str, sections: Sequence[GuideSection], settings: GuideSettings = GuideSettings()) -> List[Tuple[float, GuideSection]]:
    """BM25 over heading (weighted) plus body. Only sections matching at least one term score."""
    synonyms, skip = settings.synonyms, settings.stopwords
    raw = set(re.findall(r"[a-z0-9]+", (question or "").lower()))
    location = bool(raw & LOCATION_WORDS)
    choice = bool(raw & CHOICE_WORDS)
    docs = []
    for section in sections:
        counts = {}
        for word in tokens(section.heading + " " + section.page_title, skip):
            counts[word] = counts.get(word, 0) + HEADING_WEIGHT
        for word in tokens(section.body, skip):
            counts[word] = counts.get(word, 0) + 1
        docs.append((counts, sum(counts.values())))
    vocabulary = {word for counts, _length in docs for word in counts}
    # One group per word the person used (stopwords aside, plus any word with synonyms): the word and
    # the guide's own words for it. A section covers a group when it has any of them.
    words = {spelled(word, vocabulary, synonyms) for word in set(tokens(question, skip))} | {stem(w) for w in raw if w in synonyms}
    groups = {word: {word} | {stem(w) for w in synonyms.get(word, ())} for word in words}
    # The person's own words count fully; the guide's words for them count half.
    weights: Dict[str, float] = {}
    for word, group in groups.items():
        for term in group:
            weights[term] = max(weights.get(term, 0.0), 1.0 if term == word else SYNONYM_WEIGHT)
    terms = set(weights)
    if not terms or not sections:
        return []
    average = sum(length for _c, length in docs) / len(docs) or 1.0
    scored = []
    for section, (counts, length) in zip(sections, docs):
        total = 0.0
        for term in terms:
            frequency = counts.get(term, 0)
            if not frequency:
                continue
            containing = sum(1 for c, _l in docs if term in c)
            idf = math.log(1 + (len(docs) - containing + 0.5) / (containing + 0.5))
            total += weights[term] * idf * frequency * 2.2 / (frequency + 1.2 * (0.25 + 0.75 * length / average))
        if total > 0:
            # Sections that cover more of the question's words beat ones that repeat a single word.
            covered = sum(1 for group in groups.values() if any(counts.get(term) for term in group))
            score = total * (covered / len(groups)) ** 1.0
            if location and any(cue in section.heading.lower() for cue in LOCATION_HEADING_WORDS):
                score *= CUE_BOOST
            if settings.background and section.rel_path.startswith(settings.background):
                score *= BACKGROUND_FACTOR
            if choice and any(cue in section.heading.lower() for cue in CHOICE_HEADING_WORDS):
                score *= CUE_BOOST
            scored.append((score, section))
    scored.sort(key=lambda pair: -pair[0])
    return scored


def best_guide_sections(question: str, sections: Sequence[GuideSection], settings: GuideSettings = GuideSettings(),
                        limit: int = DEFAULT_TOP_SECTIONS) -> List[Tuple[float, GuideSection]]:
    """The best ``limit`` sections with their scores, one per page heading."""
    picked: List[Tuple[float, GuideSection]] = []
    for score, section in score_sections(question, sections, settings):
        if all(not (s.rel_path == section.rel_path and s.heading == section.heading) for _sc, s in picked):
            picked.append((score, section))
        if len(picked) >= limit:
            break
    return picked


#: A numbered step.
STEP_LINE = re.compile(r"^\s*\d+[.)]\s", re.MULTILINE)


def relevant_excerpt(body: str, question: str, settings: GuideSettings = GuideSettings(), cap: int = SECTION_CHAR_CAP) -> str:
    """The body when it fits; else the paragraphs that share the most words with the question (the
    first one always), kept in their original order and cut to ``cap``. A plain cut at ``cap`` dropped
    the one paragraph that answered the question whenever it sat deep in a long section. A list longer than
    ``cap`` counts as one paragraph per line, and a misspelled question word counts as the body's closest word."""
    if len(body) <= cap:
        return body
    paragraphs = []
    for paragraph in (p for p in re.split(r"\n\s*\n", body) if p.strip()):
        # A bullet list longer than the cap is weighed line by line, so its one answering bullet can be kept.
        paragraphs.extend([line for line in paragraph.split("\n") if line.strip()] if len(paragraph) > cap else [paragraph])
    skip = settings.stopwords
    vocabulary = set(tokens(body, skip))
    asked = {spelled(word, vocabulary, settings.synonyms) for word in tokens(question, skip)}
    for word in list(asked):
        asked.update(stem(w) for w in settings.synonyms.get(word, ()))
    overlap = [len(asked & set(tokens(p, skip))) for p in paragraphs]
    order = sorted(range(1, len(paragraphs)), key=lambda i: (-overlap[i], i))
    chosen, used = {0}, min(len(paragraphs[0]), cap)
    # Steps come before what shares more words with the question: "tap Choose data" shares none with "how does it work", and a reply without it leaves the step out.
    steps = [i for i in range(1, len(paragraphs)) if STEP_LINE.search(paragraphs[i])]
    for i in steps + [i for i in order if i not in steps]:
        if (overlap[i] or i in steps) and used + len(paragraphs[i]) + 2 <= cap:
            chosen.add(i)
            used += len(paragraphs[i]) + 2
    text = "\n\n".join(paragraphs[i] for i in sorted(chosen))
    return text if len(text) <= cap else text[:cap].rstrip() + " ..."


def screen_elsewhere(section: Optional[GuideSection], here: str = "") -> Optional[Dict[str, str]]:
    """The screen ``section`` describes, or None when that is the one the person is already on."""
    screen = section.app_screen if section else None
    return None if screen and screen["route"] == here else screen


def screen_to_offer(scored: List[Tuple[float, GuideSection]], here: str = "") -> Optional[Dict[str, str]]:
    """The screen of the best matching section, unless the next section on a different screen scores nearly as high
    (the match is then a guess between two screens, and a wrong button is worse than none)."""
    if not scored or not scored[0][1].app_screen:
        return None
    top_score, top = scored[0]
    for score, section in scored[1:]:
        if section.app_screen and section.app_screen["route"] != top.app_screen["route"] and score * RIVAL_SCREEN_RATIO > top_score:
            return None
    return screen_elsewhere(top, here)


def section_line(section: GuideSection) -> str:
    opening = " ".join(section.body.split())
    return f"{section.page_title} > {section.heading}: {opening}"[:LINE_CHARS]


def shortlist(question: str, sections: Sequence[GuideSection], settings: GuideSettings = GuideSettings()) -> List[GuideSection]:
    """The sections the words find, best first, then the opening section of every how-to page not among them."""
    found = [section for _score, section in score_sections(question, sections, settings)[:SHORTLIST]]
    pages = {section.rel_path for section in found if section.heading == section.page_title}
    for section in sections:
        if section.rel_path not in pages and not (settings.background and section.rel_path.startswith(settings.background)):
            pages.add(section.rel_path)
            if section not in found:
                found.append(section)
    return found


def read_from_opening(section: GuideSection, sections: Sequence[GuideSection]) -> GuideSection:
    """A page's opening, chosen for what the page is about, read on into the sections after it up to the cap: "Plans and pricing"
    alone is two sentences, and its price table is the next section. The headings past the cap are named, so the reply knows the
    steps that follow the first. Any other section is returned as it is."""
    if section.heading != section.page_title:
        return section
    body, full = section.body, False
    left_out: List[str] = []
    for after in sections[list(sections).index(section) + 1:]:
        if after.rel_path != section.rel_path:
            break
        part = f"\n\n### {after.heading}\n{after.body}"
        full = full or len(body) + len(part) > SECTION_CHAR_CAP
        if full:
            left_out.append(after.heading)
        else:
            body += part
    return replace(section, body=body, goes_on=tuple(left_out))
