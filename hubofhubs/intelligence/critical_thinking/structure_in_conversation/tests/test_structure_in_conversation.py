"""Structure in conversation: the arms, the reading of a metric value, the terms and the advisory parser. No model is called."""
from hubofhubs.api import MOVES, NoStructure, StructureMove, TERMS, vocabulary_note
from hubofhubs.intelligence.critical_thinking.structure_in_conversation import advisory
from hubofhubs.intelligence.critical_thinking.structure_in_conversation.moves import missing, reading_of

RECORDS = {"problems": {"p": {"name": "A problem"}}, "ideals": {"i": {"name": "An ideal"}},
           "solutions": {"s": {"name": "A solution", "problem_ids": "p", "ideal_ids": "i", "milestones": "1. First target"}},
           "implementations": {"a": {"solution_id": "s", "name": "Held option"}},
           "metrics": {"m": {"name": "A measure", "solution_ids": "s", "record": "Current value: 3 (as of 2026-01-02, from the person's report)"}}}
DRAFT = {"solution_name": "A solution", "alternatives": [{"name": "Held option"}, {"name": "New option", "description": "d"}], "metric": {"name": "Other", "record": "r"}}


def test_none_arm_is_plain():
    assert NoStructure().decide({"move": "frame", "records": RECORDS, "draft": DRAFT}) == {"move": "none", "block": None, "offer": None}


def test_a_plain_or_unknown_move_stays_plain():
    for move in ("none", "banter", ""):
        assert StructureMove().decide({"move": move, "records": RECORDS})["block"] is None


def test_frame_reuses_held_records_and_offers_only_the_missing_alternative():
    result = StructureMove().decide({"move": "frame", "records": RECORDS, "relevant_solution_ids": ["s"], "draft": DRAFT})
    assert result["block"]["metric"]["existing"] and result["block"]["metric"]["reading"]["value"] == "3"
    assert [edit["table"] for edit in result["offer"]["edits"]] == ["implementations"]
    assert result["offer"]["edits"][0]["fields"]["solution_id"] == "s"


def test_a_declined_offer_is_not_made_again():
    first = StructureMove().decide({"move": "frame", "records": RECORDS, "relevant_solution_ids": ["s"], "draft": DRAFT})
    again = StructureMove().decide({"move": "frame", "records": RECORDS, "relevant_solution_ids": ["s"], "draft": DRAFT, "declined": [first["offer"]["key"]]})
    assert again["offer"] is None and again["block"]


def test_review_shows_only_a_value_the_records_hold():
    held = {key: dict(value) for key, value in RECORDS.items()}
    held["metrics"] = {"m": {"name": "A measure", "solution_ids": "s", "record": "No value yet."}}
    block = StructureMove().decide({"move": "review", "records": held, "relevant_solution_ids": ["s"], "draft": DRAFT})["block"]
    assert block["metric"]["reading"] is None and "alternatives" not in block


def test_reading_of_needs_the_leading_line():
    assert reading_of("Current value: 4 of 5 (as of 2026-02-03, from a log)\nmore") == {"value": "4 of 5", "as_of": "2026-02-03", "source": "a log"}
    assert reading_of("It was Current value: 9") is None


def test_terms_have_one_meaning_each_and_no_em_dash():
    assert len({term for term, meaning in TERMS}) == 6 and chr(0x2014) not in vocabulary_note() and set(MOVES) >= {"none", "frame"}


def test_advisory_parse_defaults_to_false():
    assert advisory.parse("no json", ("a", "b")) == {"a": False, "b": False}
    assert advisory.parse('x {"a": true, "b": "yes"} y', ("a", "b")) == {"a": True, "b": False}


def test_the_consistency_prompt_names_a_part_said_in_other_words_as_a_failure():
    prompt = advisory.consistency_prompt("A reply.", {"move": "frame"})
    assert "what you are aiming for" in prompt and "your rate" in prompt and "strategy" in prompt and "'no_term_replaced_by_a_synonym' is false" in prompt
    assert "no_term_replaced_by_a_synonym" in advisory.CONSISTENT_QUESTIONS and chr(0x2014) not in prompt


def test_a_new_solution_is_offered_with_the_problem_and_ideal_it_is_there_for_when_none_is_held():
    draft = {"solution_name": "Build a steady practice", "problem": "Practice stops after a week.", "ideal": {"name": "Effortless practice", "principle": "A habit lasts when it is easy."},
             "alternatives": [{"name": "Morning session"}]}
    made = StructureMove().decide({"move": "frame", "records": {}, "relevant_solution_ids": [], "draft": draft})
    edits = made["offer"]["edits"]
    assert made["offer"]["pieces"] == ["problem", "ideal", "solution", "alternatives"] and [e["table"] for e in edits] == ["problems", "ideals", "solutions", "implementations"]
    assert edits[2]["fields"] == {"name": "Build a steady practice", "problem_key": "Practice stops after a week.", "ideal_key": "Effortless practice"}
    assert missing(dict(made["block"], problem=None, ideal=None, solution=None), {})[:3] == ["problem", "ideal", "solution"]


def test_a_problem_is_not_proposed_when_the_records_hold_some_or_the_solution_is_held():
    draft = {"solution_name": "Build a steady practice", "problem": "Practice stops after a week."}
    several = {"problems": {"p-1": {"name": "One"}, "p-2": {"name": "Two"}}}
    offer = StructureMove().decide({"move": "frame", "records": several, "relevant_solution_ids": [], "draft": draft})["offer"]
    assert offer["pieces"] == ["solution"] and "problem_key" not in offer["edits"][0]["fields"]
    held = {"solutions": {"s-1": {"name": "Held"}}}
    block = StructureMove().decide({"move": "frame", "records": held, "relevant_solution_ids": ["s-1"], "draft": draft})["block"]
    assert block["problem"] is None and "problem" not in missing(block, held) and "problem" not in missing(block)
