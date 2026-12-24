"""The arms of Find the guide sections that answer a question: the words alone, or a shortlist by the words from which a model chooses by meaning.

A word search finds a section only when the person used the guide's words ("can I share it with my wife" misses "Sharing a list"), and the model
planning a reply can decide a question needs no reading at all, so the reading is done in code, before the reply is planned."""
import logging
from typing import Any, Callable, Dict, List, Mapping, NamedTuple, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.critical_thinking.goal_completion.sections_that_answer import sections_that_answer
from hubofhubs.intelligence.subconscious.guide_search.pages import (
    ROOT_PAGE, GuideSection, absolute_guide_links, guide_sections, heading_anchor, page_path,
)
from hubofhubs.intelligence.subconscious.guide_search.published import PUBLISHED_PAGES, PublishedPages
from hubofhubs.intelligence.subconscious.guide_search.ranking import (
    STEP_LINE,
    GuideSettings, best_guide_sections, read_from_opening, relevant_excerpt, screen_elsewhere, screen_to_offer, section_line, shortlist,
)
from hubofhubs.self.assembler.arm_needs import HTTPX, YAML

SOLUTION = "find-the-guide-sections-that-answer-a-question"
TOTAL_CHAR_CAP = 16000      # about 4,000 tokens for the turn
PART_BREAK = "\n\x1e\n"     # one liveness check for all of a turn's sections


class GuideFound(NamedTuple):
    """``reads``, ``screen`` and ``outside`` as ``GuideSearching`` says."""
    reads: List[dict]
    screen: Optional[Dict[str, str]]
    outside: Optional[bool]


class GuideReading:
    """Every arm writes the sections it chose the same way. ``published`` keeps which pages of the guide open."""

    def __init__(self, published: Optional[PublishedPages] = None) -> None:
        self.published = published or PUBLISHED_PAGES

    def reads_of(self, sections: Sequence[GuideSection], question: str, address: Callable[[str], str], settings: GuideSettings) -> List[dict]:
        """The sections (best first) as reads, best LAST: a reader that trims what it gathered from the oldest end keeps the best match."""
        reads: List[dict] = []
        used = 0
        for section in sections:
            text = relevant_excerpt(section.body, question, settings)
            text = absolute_guide_links(text, section.rel_path, address)
            if section.goes_on:
                text += "\n\nThe page goes on with: " + "; ".join(section.goes_on) + "."
            entry = f"Guide page: {section.url(address)}\n## {section.heading} (page: {section.page_title})\n{text}"
            if used + len(entry) > TOTAL_CHAR_CAP and reads:
                break
            reads.append({"locator": f"{section.rel_path}#{heading_anchor(section.heading)}", "text": entry})
            used += len(entry)
        joined = self.published.live_links_only(PART_BREAK.join(read["text"] for read in reads), address(ROOT_PAGE)).split(PART_BREAK)
        return [dict(read, text=text) for read, text in reversed(list(zip(reads, joined)))]

    def by_words(self, question: str, sections: Sequence[GuideSection], address: Callable[[str], str], settings: GuideSettings) -> GuideFound:
        scored = best_guide_sections(question, sections, settings)
        reads = self.reads_of([section for _score, section in scored], question, address, settings) if scored else []
        return GuideFound(reads, screen_to_offer(scored, settings.here), None)


@implementation(SOLUTION, "words_alone")
class GuideByWords(GuideReading):
    """The best sections by the question's words and the product's synonyms. No model call."""
    REQUIRES = (HTTPX, YAML)

    def find(self, question: str, pages: Mapping[str, str], address: Optional[Callable[[str], str]] = None, settings: Optional[GuideSettings] = None,
             ask: Any = None, scope: str = "", conversation: str = "") -> GuideFound:
        return self.by_words(question, guide_sections(pages), address or page_path, settings or GuideSettings())


log = logging.getLogger("hubofhubs.guide_search")
SAME_PAGE = 3      # this many chosen sections of one page say the message is about what that page is about


def with_the_steps(chosen: List[GuideSection], sections: List[GuideSection]) -> List[GuideSection]:
    """``chosen``, and the first section with numbered steps of the page most of them come from when none of them has steps: a choice made by headings can take everything a page says about
    a thing and miss how it is done."""
    pages = [section.rel_path for section in chosen]
    page = max(pages, key=pages.count, default="")
    if pages.count(page) < SAME_PAGE or any(len(STEP_LINE.findall(section.body)) >= 2 for section in chosen if section.rel_path == page):
        return chosen
    steps = next((section for section in sections if section.rel_path == page and len(STEP_LINE.findall(section.body)) >= 2), None)
    return [steps, *chosen] if steps is not None else chosen


@implementation(SOLUTION, "shortlist_model_choice")
class GuideByModelChoice(GuideReading):
    """The words shortlist (with the opening of every how-to page) and one model call chooses by meaning, also saying whether the message asks for
    something outside ``scope``. Never raises on the model: with no usable choice the words alone choose and ``outside`` is None."""
    REQUIRES = (HTTPX, YAML)

    def find(self, question: str, pages: Mapping[str, str], address: Optional[Callable[[str], str]] = None, settings: Optional[GuideSettings] = None,
             ask: Any = None, scope: str = "", conversation: str = "") -> GuideFound:
        address, settings = address or page_path, settings or GuideSettings()
        sections = guide_sections(pages)
        offered = shortlist(question, sections, settings)
        if address(ROOT_PAGE).startswith(("http://", "https://")):
            self.published.start(section.url(address) for section in offered)     # answered while the model chooses, so the reply does not wait for them
        chosen = sections_that_answer(question, [section_line(section) for section in offered], ask, scope=scope, conversation=conversation)
        if chosen is None:
            return self.by_words(question, sections, address, settings)
        picked = [read_from_opening(section, sections) for section in with_the_steps([offered[position] for position in chosen.sections], sections)]
        log.info("guide sections: %s", [f"{section.rel_path}#{heading_anchor(section.heading)}" for section in picked])
        return GuideFound(self.reads_of(picked, question, address, settings), screen_elsewhere(picked[0] if picked else None, settings.here), chosen.outside)
