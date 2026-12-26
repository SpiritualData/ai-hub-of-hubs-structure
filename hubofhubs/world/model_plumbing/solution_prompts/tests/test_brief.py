"""Brief a worker session: every brief is formed from recorded lines, and equals, character for character, the hand-written text it replaced (the cases are stored in the
migration's accounting, with the old function outputs of the callers)."""
import json

import pytest

from hubofhubs.world.model_plumbing.solution_prompts import brief as briefing, migrate
from hubofhubs.world.model_plumbing.solution_prompts.records import CORE_FOLDER, csv_records

STORED = json.loads((migrate.FOLDER / "brief-a-worker-session.json").read_text(encoding="utf-8"))


def records():
    return csv_records(CORE_FOLDER)


def test_every_brief_equals_the_text_it_replaced():
    found = migrate.compare_rendered(STORED["equality"], lambda c: briefing.brief_text(c["part"], c["values"], c["options"]))
    assert found["ok"], found["differing"]
    assert found["cases"] >= 29 and found["ratio"] == 1.0


def test_the_accounting_gives_every_old_unit_one_recorded_line_and_the_guard_holds():
    assert migrate.migration_check(records(), briefing.BRIEF_SOLUTION)["ok"]
    assert briefing.check_records() == []


def test_the_callers_produce_the_old_outputs():
    from hubofhubs.world.tools.delegated_agent_sessions import general_helper, solution_agents as agents, solution_loop
    from hubofhubs.world.tools.delegated_agent_sessions.tests.test_solution_agents_runner import NET, SPECS, tier_model
    old = STORED["function_equality"]
    made = agents.agent_definitions(SPECS, NET, tier_model, goal="Which port was busiest in March?")
    assert {k: v["prompt"] for k, v in made.items()} == old["agent_definitions"]
    assert [agents.agents_note(4), agents.agents_note(2, "review-things"), agents.review_only_note("review-things")] == old["agents_note"]
    assert [general_helper.helper_prompt(), general_helper.helper_prompt("find lisbon", ""), general_helper.helper_prompt("", "[1] x"),
            general_helper.helper_prompt("find lisbon", "[1] x\n[2] y")] == old["helper_prompt"]
    for case in old["build_prompt"]:
        assert solution_loop.build_prompt(**case["args"]) == case["text"]


def test_a_value_an_option_or_a_part_that_is_not_recorded_fails_loudly():
    with pytest.raises(briefing.BriefError):
        briefing.brief_text("no_such_part")
    with pytest.raises(briefing.BriefError):
        briefing.brief_text("wrap_up_message", {"calls": 1})          # undeclared place: a value this part has no place for
    with pytest.raises(briefing.BriefError):
        briefing.brief_text("helper_sub_agents_note", {"name": "helper"})   # a missing value
    with pytest.raises(briefing.BriefError):
        briefing.brief_text("frame_rules", options=("hub", "typo"))
    with pytest.raises(briefing.BriefError):
        briefing.brief_text("wrap_up_message", {"nonsense": 1})


def test_a_consumer_adds_lines_beside_the_hubs(tmp_path):
    folder = tmp_path
    (folder / "knowledge.csv").write_text("knowledge_id,claim,kind,source,perspective,context,solution_ids,status\n"
                                          "k-x-1,Own line one.,override,test,,part:own,brief-a-worker-session,active\n"
                                          "k-x-2,Own line two.,override,test,,part:own;gap,brief-a-worker-session,active\n", encoding="utf-8")
    assert briefing.brief_text("own", records=folder) == "Own line one.\n\nOwn line two."


def test_no_row_of_the_briefs_has_more_cells_than_the_header():
    """A comma outside quotes ends a sentence of a brief there, and the rest of it is lost without a word."""
    import csv
    from hubofhubs.world.model_plumbing.solution_prompts.records import CORE_FOLDER
    with open(CORE_FOLDER / "knowledge.csv", newline="", encoding="utf-8") as rows:
        header, *others = csv.reader(rows)
    assert [row[0] for row in others if len(row) != len(header)] == []
