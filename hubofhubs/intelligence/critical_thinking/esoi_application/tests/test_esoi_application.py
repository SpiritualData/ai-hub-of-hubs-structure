"""ESOI Application edits exactly the field named and a refused change leaves the records as they were."""
import pytest
from esoi.standards.the_standard.scaffold import init as scaffold_init
from esoi.structure.intent_registry.who_writes import AGENT_VARIABLES

from hubofhubs.intelligence.critical_thinking.esoi_application.apply import RecordFieldEdit, TableRecords
from hubofhubs.intelligence.critical_thinking.esoi_application.repo_records import RepoRecords

SOLUTION = "greet-a-person"


@pytest.fixture(autouse=True)
def nobody_but_the_test(monkeypatch):
    """Whether an AI agent started the tests changes nothing: ESOI refuses a person's words from inside an agent's session, and these tests stand for the person's own app."""
    for name in AGENT_VARIABLES:
        monkeypatch.delenv(name, raising=False)


RECORDS = {"solutions": {"s": {"purpose": "old", "description": "d"}}}


def test_an_edit_sets_the_one_field_and_reports_before_and_after():
    arm = RecordFieldEdit(RECORDS)
    out = arm.apply({"edit": {"kind": "spec_edit", "target": "s", "field": "purpose", "value": "new"}})
    assert out["applied"] and out["before"] == "old" and arm.records["solutions"]["s"] == {"purpose": "new", "description": "d"} and RECORDS["solutions"]["s"]["purpose"] == "old"


def test_a_refused_change_changes_nothing():
    arm = RecordFieldEdit(RECORDS)
    for edit in ({"kind": "spec_edit", "target": "s", "field": "nope", "value": "x"}, {"kind": "spec_edit", "target": "s", "field": "purpose", "value": "a — b"}):
        assert arm.apply({"edit": edit})["applied"] is False
    assert arm.records == RECORDS


class Holding(TableRecords):
    """A records location that holds every edit of the field 'purpose' for approval."""

    def apply(self, edit):
        if edit.get("field") == "purpose":
            return {"status": "proposed", "decision": "d1"}
        return super().apply(edit)


def test_an_addition_is_ensure_one_at_the_default_location():
    arm = RecordFieldEdit({})
    add = {"edit": {"kind": "record_add", "table": "implementations", "key": "post-a", "fields": {"name": "Post A"}}}
    assert arm.apply(add)["created"] is True
    again = arm.apply(add)
    assert again["created"] is False and again["note"] == "already there" and list(arm.records["implementations"]) == ["post-a"]


def test_a_location_of_the_consumer_is_used_and_a_held_edit_is_proposed_not_applied():
    arm = RecordFieldEdit(source=Holding(RECORDS))
    out = arm.apply({"edit": {"kind": "spec_edit", "target": "s", "field": "purpose", "value": "new"}})
    assert out["applied"] is False and out["proposed"] is True and out["decision"] == "d1" and "waiting for approval" in out["reason"]
    assert arm.read("anything")["solutions"]["s"]["purpose"] == "old"


def repo(tmp_path):
    scaffold_init(tmp_path, "demo", say=lambda *a: None)
    return RepoRecords(tmp_path)


def test_an_ai_edit_lands_with_its_author(tmp_path):
    source = repo(tmp_path)
    out = RecordFieldEdit(source=source).apply({"edit": {"kind": "spec_edit", "target": SOLUTION, "field": "purpose", "value": "Greet one person warmly."}})
    assert out["applied"] is True and out["before"] == "Greet one person by name in plain text."
    assert source.read()["solutions"][SOLUTION]["purpose"] == "Greet one person warmly."


def test_a_field_a_person_wrote_is_refused_to_an_ai_write(tmp_path):
    source = repo(tmp_path)
    arm = RecordFieldEdit(source=source)
    assert arm.apply({"edit": {"kind": "spec_edit", "target": SOLUTION, "field": "purpose", "value": "Owner's own wording.", "by": "person"}})["applied"] is True
    refused = arm.apply({"edit": {"kind": "spec_edit", "target": SOLUTION, "field": "purpose", "value": "An AI tries to change it."}})
    assert refused["applied"] is False and "person" in refused["reason"]
    assert source.read()["solutions"][SOLUTION]["purpose"] == "Owner's own wording."


def test_a_persons_replacement_lands_and_an_ai_may_replace_it_with_replace_human(tmp_path):
    source = repo(tmp_path)
    arm = RecordFieldEdit(source=source)
    arm.apply({"edit": {"kind": "spec_edit", "target": SOLUTION, "field": "purpose", "value": "Owner's first wording.", "by": "person"}})
    second = arm.apply({"edit": {"kind": "spec_edit", "target": SOLUTION, "field": "purpose", "value": "Owner's second wording.", "by": "person", "replace_human": True}})
    assert second["applied"] is True and source.read()["solutions"][SOLUTION]["purpose"] == "Owner's second wording."
    overridden = arm.apply({"edit": {"kind": "spec_edit", "target": SOLUTION, "field": "purpose", "value": "An AI replaces it anyway.", "by": "ai", "replace_human": True}})
    assert overridden["applied"] is True and source.read()["solutions"][SOLUTION]["purpose"] == "An AI replaces it anyway."


def test_a_milestones_latest_work_is_rewritten_whole(tmp_path):
    source = repo(tmp_path)
    arm = RecordFieldEdit(source=source)
    mid = SOLUTION + "#structured-test"
    first = arm.apply({"edit": {"kind": "milestone_work", "target": mid, "work": "Wrote the first draft.", "artifacts": "demo/greet.py", "by": "ai"}})
    assert first["applied"] is True
    from esoi.structure.intent_registry import milestone_work, rowedit
    found = rowedit.locate(source.config(), SOLUTION)
    assert milestone_work.of(found.folder, mid).latest_work == "Wrote the first draft."
    second = arm.apply({"edit": {"kind": "milestone_work", "target": mid, "work": "Finished the review.", "by": "person"}})
    assert second["applied"] is True
    after = milestone_work.of(found.folder, mid)
    assert after.latest_work == "Finished the review." and after.latest_artifacts == "demo/greet.py" and after.by == "person"   # rewritten whole; an untouched field keeps what was there


def test_a_milestone_work_edit_with_no_hash_is_refused(tmp_path):
    arm = RecordFieldEdit(source=repo(tmp_path))
    out = arm.apply({"edit": {"kind": "milestone_work", "target": SOLUTION, "work": "x"}})
    assert out["applied"] is False and "solution id" in out["reason"]


def test_a_knowledge_item_still_lands(tmp_path):
    source = repo(tmp_path)
    arm = RecordFieldEdit(source=source)
    add = {"kind": "record_add", "table": "knowledge", "key": "k1",
           "fields": {"claim": "Names render best without a title.", "kind": "lesson", "source": "person:p1, 2026-01-01: \"drop the title\"", "solution_ids": SOLUTION}}
    out = arm.apply({"edit": add})
    assert out["applied"] is True and out["created"] is True
    assert list(source.read()["knowledge"]) and source.read()["knowledge"][next(iter(source.read()["knowledge"]))]["claim"] == "Names render best without a title."


def test_a_record_is_retired_with_its_reason_and_a_change_is_taken_back():
    arm = RecordFieldEdit(RECORDS)
    assert "why" in arm.apply({"edit": {"kind": "record_retire", "target": "s"}})["reason"]
    assert "no record" in arm.apply({"edit": {"kind": "record_retire", "target": "nope", "why": "x"}})["reason"]
    arm.apply({"edit": {"kind": "spec_edit", "target": "s", "field": "purpose", "value": "new"}})
    back = arm.apply({"edit": {"kind": "record_undo", "target": "s"}})
    assert back["applied"] and back["field"] == "purpose" and (back["before"], back["after"]) == ("new", "old") and arm.records["solutions"]["s"]["purpose"] == "old"
    assert arm.apply({"edit": {"kind": "record_undo", "target": "s"}})["applied"] is False
    gone = arm.apply({"edit": {"kind": "record_retire", "target": "s", "why": "Merged into another."}})
    assert gone["applied"] and gone["retired"] and arm.records["solutions"]["s"]["archived"] == "Merged into another."


def test_the_persons_words_reach_the_location_only_when_given():
    seen = []

    class Watching(TableRecords):
        def apply(self, edit):
            seen.append(edit)
            return super().apply(edit)
    arm = RecordFieldEdit(source=Watching(RECORDS))
    arm.apply({"edit": {"kind": "spec_edit", "target": "s", "field": "purpose", "value": "calm", "words": "I meant calm"}})
    arm.apply({"edit": {"kind": "spec_edit", "target": "s", "field": "purpose", "value": "calmer"}})
    assert seen[0]["words"] == "I meant calm" and "words" not in seen[1]


def test_a_repository_retires_and_rolls_back_through_esois_own_solutions(tmp_path):
    source = repo(tmp_path)
    arm = RecordFieldEdit(source=source)
    assert "nothing to put back" in arm.apply({"edit": {"kind": "record_undo", "target": SOLUTION, "by": "person"}})["reason"]
    arm.apply({"edit": {"kind": "spec_edit", "target": SOLUTION, "field": "purpose", "value": "Owner's own wording.", "by": "person"}})
    back = arm.apply({"edit": {"kind": "record_undo", "target": SOLUTION, "by": "person"}})
    assert back["applied"] and source.read()["solutions"][SOLUTION]["purpose"] == "Greet one person by name in plain text."
    gone = {"edit": {"kind": "record_retire", "target": SOLUTION, "why": "No longer needed."}}
    assert arm.apply(gone)["applied"] is True and arm.apply(gone).get("note") == "already there"
