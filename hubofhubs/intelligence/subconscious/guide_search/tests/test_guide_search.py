"""A guide is read by its headings, ranked by the question's words, chosen from by a model, and written back with public addresses."""
import pytest

from hubofhubs.api import (
    GuideByModelChoice, GuideByWords, GuideSection, GuideSettings, PublishedPages, absolute_guide_links, best_guide_sections, guide_pages,
    guide_sections, heading_anchor, relevant_excerpt, split_guide_page,
)

ORIGIN = "https://guide.example.com"


def address(rel_path):
    path = rel_path[:-3] if rel_path.endswith(".md") else rel_path
    return ORIGIN if path == "index" else f"{ORIGIN}/{path}"


@pytest.fixture
def published():
    pages = PublishedPages()
    pages.closed = lambda addresses: frozenset()
    pages.start = lambda addresses: []
    return pages


def section(route, heading="X"):
    return GuideSection("guide/x.md", "X", heading, "body", {"route": route, "label": "X"} if route else None)


def test_a_page_is_cut_at_its_headings_and_each_section_carries_its_screen():
    page = ("---\nappScreen:\n  route: /lists\n  label: Lists\n---\n# Lists\n\nAbout lists.\n\n```\n# not a heading\n```\n\n"
            "## Archive\n<!-- appScreen: /archive | Archive -->\nOld lists.\n")
    found = {s.heading: s for s in split_guide_page("guide/lists.md", page)}
    assert set(found) == {"Lists", "Archive"} and found["Lists"].page_title == "Lists"
    assert found["Lists"].app_screen == {"route": "/lists", "label": "Lists"} and found["Archive"].app_screen["route"] == "/archive"
    for broken in ("appScreen: [oops", "appScreen:\n  route: nope\n  label: X"):
        assert split_guide_page("a.md", f"---\n{broken}\n---\n# A\n\n## B\ntext\n")[0].app_screen is None


def test_heading_anchors_match_the_docs_site_ids():
    assert heading_anchor("4. Report by doing your review") == "_4-report-by-doing-your-review"
    assert heading_anchor("Today's Actions") == "today-s-actions"
    assert heading_anchor("See [Teams](/guide/teams) here") == "see-teams-here"


def test_guide_links_are_made_absolute_so_a_link_check_can_verify_them():
    out = absolute_guide_links("[Teams](/guide/teams) and [below](#roles)", "guide/lists.md", address)
    assert out == f"[Teams]({ORIGIN}/guide/teams) and [below]({ORIGIN}/guide/lists#roles)"


def test_a_long_section_keeps_the_paragraph_that_answers_and_a_typo_finds_the_word():
    body = "Opening line.\n\n" + "\n\n".join(f"Filler paragraph {n} about colours." for n in range(30)) + "\n\nA reminder is set from the bell."
    assert "from the bell" in relevant_excerpt(body, "how do i set a remindr", cap=400)
    assert relevant_excerpt("short body", "anything") == "short body"


def test_the_products_synonyms_and_stopwords_shape_the_ranking():
    sections = guide_sections({"a.md": "# Acme\n\n## Delegating\nDelegate a task to a member.\n\n## Colours\nAcme colours.\n"})
    settings = GuideSettings(stopwords=frozenset(("acme",)), synonyms={"assign": ("delegate",)})
    assert best_guide_sections("how do I assign in acme", sections, settings)[0][1].heading == "Delegating"
    assert [s.heading for _n, s in best_guide_sections("acme", sections, settings)] == []


def test_a_screen_is_offered_only_when_it_is_clear_and_elsewhere(published):
    pages = {"g.md": "---\nappScreen: {route: /chat, label: Chat}\n---\n# Chat\n\n## Asking\nAsk the assistant anything.\n"}
    arm = GuideByWords(published)
    assert arm.find("asking the assistant", pages, address).screen == {"route": "/chat", "label": "Chat"}
    assert arm.find("asking the assistant", pages, address, GuideSettings(here="/chat")).screen is None
    nothing = arm.find("zzzz qqqq", pages, address)
    assert nothing.reads == [] and nothing.screen is None and nothing.outside is None


def test_reads_are_led_by_the_public_link_and_the_best_is_last(published):
    pages = {"guide/lists.md": "# Lists\n\n## Sharing a list\nShare the list with a [team](/guide/teams).\n\n## Deleting\nDelete a list.\n"}
    reads = GuideByWords(published).find("sharing the list with a team, not deleting", pages, address).reads
    assert reads[-1]["locator"] == "guide/lists.md#sharing-a-list"
    assert reads[-1]["text"].startswith(f"Guide page: {ORIGIN}/guide/lists#sharing-a-list\n## Sharing a list (page: Lists)")
    assert f"[team]({ORIGIN}/guide/teams)" in reads[-1]["text"]


def test_the_model_chooses_by_meaning_and_says_what_is_outside(published):
    pages = {"guide/lists.md": "# Lists\n\nWhat a list is.\n\n## 1. Share\nSend it to people.\n\n## 2. Remove\n" + "b" * 6000}
    prompts = []
    found = GuideByModelChoice(published).find("can my wife see it?", pages, address,
                                               ask=lambda p: prompts.append(p) or '{"sections": [1], "outside": false}', scope="answers questions")
    assert found.outside is False and "answers questions" in prompts[0]
    assert "Send it to people." in found.reads[0]["text"] and found.reads[0]["text"].endswith("The page goes on with: 2. Remove.")


def test_with_no_usable_choice_the_words_alone_choose(published):
    pages = {"guide/lists.md": "# Lists\n\n## Sharing a list\nShare it.\n"}
    found = GuideByModelChoice(published).find("sharing a list", pages, address, ask=lambda p: "no idea", scope="x")
    assert found.reads and found.outside is None


def test_a_folder_of_markdown_is_the_guide(tmp_path):
    (tmp_path / "guide").mkdir()
    (tmp_path / "guide" / "b.md").write_text("# B\n\ntext\n")
    (tmp_path / "guide" / "a.md").write_text("# A\n\ntext\n")
    (tmp_path / "notes.txt").write_text("no")
    assert list(guide_pages(str(tmp_path))) == ["guide/a.md", "guide/b.md"]
    assert guide_pages(str(tmp_path / "absent")) == {} and guide_pages("") == {}


def test_the_steps_of_the_page_most_of_the_choice_came_from_are_read_too():
    from hubofhubs.intelligence.subconscious.guide_search.pages import GuideSection
    from hubofhubs.intelligence.subconscious.guide_search.searching import with_the_steps
    page = [GuideSection("trials.md", "Trials", name, "About it.") for name in ("What", "Why", "Questions")]
    steps, other = GuideSection("trials.md", "Trials", "How to", "1. Start.\n2. Read."), GuideSection("goals.md", "Goals", "Goals", "1. Add.\n2. Do.")
    everything = [*page, steps, other]
    assert with_the_steps(page, everything) == [steps, *page]
    assert with_the_steps([*page, steps], everything) == [*page, steps]
    assert with_the_steps([page[0], other], everything) == [page[0], other]


def test_a_long_section_keeps_its_numbered_steps():
    from hubofhubs.intelligence.subconscious.guide_search.ranking import relevant_excerpt
    steps = "1. Tap **Add**.\n2. Tap **Choose data**."
    body = "\n\n".join(["Opening."] + [f"The trial works like this in part {n}, and the trial works well." for n in range(20)] + [steps])
    text = relevant_excerpt(body, "how does the trial work?", cap=300)
    assert steps in text and len(text) <= 310
