"""The standards slot of Judge a claim against evidence is filled from an intent's ESOI records through Select knowledge for a slot, never asked of the model."""
from pathlib import Path

from hubofhubs.intelligence.critical_thinking.esoi_application.apply import TableRecords
from hubofhubs.world.model_plumbing.solution_prompts.records import csv_records
from hubofhubs.world.model_plumbing.solution_prompts.render import render
from hubofhubs.world.model_plumbing.solution_prompts.standards import standards_of, standards_supplier

HUB = Path(__file__).resolve().parents[4]
INTENT = TableRecords({"ideals": {"i1": {"name": "Plain words", "principle": "Say it so a newcomer understands."}},
                       "knowledge": {"k1": {"claim": "People act on figures they can check.", "kind": "assumption", "status": "active"},
                                     "k2": {"claim": "An old note.", "kind": "lesson", "status": "archived"},
                                     "k3": {"claim": "A paper found X.", "kind": "evidence", "status": "active"}}})


def test_the_standards_are_the_ideals_and_the_stated_views_of_the_intent():
    assert standards_of(INTENT) == ["Ideal Plain words: Say it so a newcomer understands.", "Assumption: People act on figures they can check."]


def test_a_judge_prompt_carries_the_supplied_standards_and_never_asks_for_them():
    records = csv_records(HUB / "intelligence/critical_thinking/decision_check", HUB / "world/model_plumbing/solution_prompts", HUB / "world/model_plumbing")
    shown = render(records, "judge-a-claim-against-evidence", {"task": "Check the figures.", "claims": "1. Ships Monday.", "evidence": "Ships Tuesday."},
                   suppliers={"select-knowledge-for-a-slot": standards_supplier(standards_of(INTENT))}, request="figures")
    assert shown.slots == ("verdicts",) and "standards" in shown.given
    assert 'source="select-knowledge-for-a-slot"' in shown.text and "People act on figures they can check." in shown.text
