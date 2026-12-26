"""Term grounding: a name the request holds is placed from the glossary or from the files around the working folder, never guessed, and a name nothing
placed is reported as such so Goal Completion does not call the goal met."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.intelligence.critical_thinking.goal_completion.goal_completion import EvidenceStandard  # noqa: E402
from hubofhubs.intelligence.mind.context_intake.intake import OneView  # noqa: E402
from hubofhubs.intelligence.mind.planner.planning import CueRouter  # noqa: E402
from hubofhubs.self.role_understanding.term_grounding import expansion_before, ground_terms, initials_spell, names_in, term_lines, ungrounded  # noqa: E402


def make_tree(tmp_path: Path) -> Path:
    (tmp_path / "work" / "notes").mkdir(parents=True)
    repo = tmp_path / "tools" / "zonal-exchange"
    repo.mkdir(parents=True)
    (repo / "README.md").write_text("# Zonal Exchange\n\nZonal Queue Exchange (ZQE) is the broker that moves jobs between zones. It keeps them in order.\n", encoding="utf-8")
    (tmp_path / "work" / "CLAUDE.md").write_text("Nothing about names here.\n", encoding="utf-8")
    return tmp_path / "work" / "notes"


def test_initials_spell_the_name_and_small_words_add_no_letter():
    assert initials_spell(["AI", "Hub", "of", "Hubs", "Structure"], "AHOHS")
    assert initials_spell(["Evolvable", "Structure", "that", "Optimizes", "Intent"], "ESOI")
    assert not initials_spell(["Quick", "Access", "Recorder"], "ZQE")
    assert expansion_before("The Zonal Queue Exchange (ZQE) is a broker.", "ZQE") == "Zonal Queue Exchange"


def test_names_are_runs_of_capitals_or_glossary_words_and_well_known_ones_are_left_out():
    index = {"ahohs": {"term": "AHOHS"}, "seat": {"term": "seat"}}
    assert names_in("How does ZQE use the API and the CPU?", index) == ["ZQE"]
    assert names_in("what is ahohs, and a Seat or a seat?", index) == ["ahohs", "seat"]


def test_a_name_the_glossary_lists_is_placed_from_it_without_a_search(tmp_path):
    got = ground_terms("What is AHOHS?", str(make_tree(tmp_path)))
    assert got[0]["grounded"] and got[0]["basis"] == "glossary" and got[0]["expansion"] == "AI Hub of Hubs Structure"
    own = ground_terms("What is ZQE?", "", glossary=[{"term": "ZQE", "expansion": "Zonal Queue Exchange", "meaning": "A broker.", "source": "README.md"}])
    assert own[0]["basis"] == "glossary" and own[0]["meaning"] == "A broker."


def test_a_name_in_a_repository_beside_the_work_is_found_in_the_files_with_its_passage(tmp_path):
    got = ground_terms("In what ways is ZQE better?", str(make_tree(tmp_path)))
    assert got[0]["grounded"] and got[0]["basis"] == "files" and got[0]["expansion"] == "Zonal Queue Exchange"
    assert got[0]["source"].endswith("zonal-exchange/README.md") and "moves jobs between zones" in got[0]["passage"]


def test_a_name_nothing_defines_is_not_grounded_and_the_view_says_not_to_guess(tmp_path):
    got = ground_terms("What does WVTQ stand for?", str(make_tree(tmp_path)), levels_up=0)      # the search climbs folders above the tree: in a shared temporary folder that is never exhausted
    assert got[0]["grounded"] is False and ungrounded(got) == ["WVTQ"]
    assert "Do not guess" in term_lines(got)[0]


def test_the_view_leads_with_the_terms_and_carries_them_for_the_planner(tmp_path):
    got = ground_terms("What is ZQE?", str(make_tree(tmp_path)))
    taken = OneView().take("What is ZQE?", prepared={"terms": got})
    assert taken["view"].startswith("[terms] ZQE stands for: Zonal Queue Exchange") and taken["terms"] == got


def test_a_question_about_a_placed_name_is_answered_from_its_sources_not_searched_for_on_the_web(tmp_path):
    placed = {"terms": ground_terms("What jobs does ZQE hold?", str(make_tree(tmp_path)))}
    assert CueRouter().plan("What jobs does ZQE hold?", placed)[0]["tool"] == ""
    assert CueRouter().plan("What jobs does ZQE hold?", None)[0]["tool"] == "search-the-web"
    assert CueRouter().plan("What is the latest version of ZQE?", placed)[0]["tool"] == "search-the-web"


def test_goal_completion_is_not_met_while_a_name_is_not_placed():
    arm = EvidenceStandard()
    unplaced = {"text": "I do not know what WVTQ is.", "terms": [{"term": "WVTQ", "grounded": False}]}
    assert arm.check("what is WVTQ", "", unplaced)["met"] is False
    assert arm.check("what is ZQE", "", {"text": "A broker.", "terms": [{"term": "ZQE", "grounded": True}]})["met"] is True
    assert arm.check("compare", "", {"text": "Compared.", "unresolved": ["which version"]})["met"] is False


def test_everyday_country_and_time_zone_abbreviations_are_not_names_to_ask_about():
    assert names_in("How much does it cost in the US, and what is the time in EST or PST?", {}) == []


def test_an_ordinary_word_in_capitals_is_emphasis_and_no_name():
    assert names_in("ONE line only, and NOT a list. Do it NOW, for the KPTR.", {}) == ["KPTR"]
