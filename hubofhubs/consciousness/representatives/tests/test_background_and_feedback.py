"""Representatives (hubofhubs/consciousness/representatives/representatives.py): background and feedback, read from the declaration and
from the records source, scoped to the one representative asked for."""
from hubofhubs.consciousness.representatives.representatives import DeclaredAuthority
from hubofhubs.intelligence.critical_thinking.esoi_application.apply import TableRecords


def test_defaults_are_empty_string_and_empty_list():
    out = DeclaredAuthority({"ana": {"person": "ana"}}).represent("ana")
    assert out["background"] == "" and out["feedback"] == []


def test_declared_background_and_feedback_are_returned():
    arm = DeclaredAuthority({"ana": {"person": "ana", "background": "a careful mentor", "feedback": ["too formal", "wants more detail"]}})
    out = arm.represent("ana")
    assert out["background"] == "a careful mentor"
    assert out["feedback"] == ["too formal", "wants more detail"]


def test_records_feedback_is_added_to_the_declared_list_without_duplicates():
    records = TableRecords({"feedback": {"feedback-ana": {"items": ["too formal", "keep it short"]}}})
    arm = DeclaredAuthority({"ana": {"person": "ana", "feedback": ["too formal"]}}, records=records)
    out = arm.represent("ana")
    assert out["feedback"] == ["too formal", "keep it short"]


def test_records_background_wins_over_the_declaration():
    records = TableRecords({"background": {"background-ana": {"text": "updated: now data-focused"}}})
    arm = DeclaredAuthority({"ana": {"person": "ana", "background": "old description"}}, records=records)
    assert arm.represent("ana")["background"] == "updated: now data-focused"


def test_one_representative_never_receives_another_representatives_feedback_or_background():
    records = TableRecords({
        "feedback": {"feedback-ana": {"items": ["ana's own note"]}, "feedback-bo": {"items": ["bo's own note"]}},
        "background": {"background-ana": {"text": "ana's background"}, "background-bo": {"text": "bo's background"}},
    })
    arm = DeclaredAuthority({"ana": {"person": "ana"}, "bo": {"person": "bo"}}, records=records)
    ana = arm.represent("ana")
    bo = arm.represent("bo")
    assert ana["feedback"] == ["ana's own note"] and ana["background"] == "ana's background"
    assert bo["feedback"] == ["bo's own note"] and bo["background"] == "bo's background"
    assert "bo's own note" not in ana["feedback"] and "ana's own note" not in bo["feedback"]
    assert "bo's background" != ana["background"] and "ana's background" != bo["background"]


def test_a_representative_with_no_records_row_stays_at_the_declared_or_default_value():
    records = TableRecords({"feedback": {"feedback-ana": {"items": ["ana's note"]}}})
    arm = DeclaredAuthority({"ana": {"person": "ana"}, "bo": {"person": "bo"}}, records=records)
    assert arm.represent("bo")["feedback"] == [] and arm.represent("bo")["background"] == ""


def test_with_no_records_source_only_the_declaration_speaks():
    arm = DeclaredAuthority({"ana": {"person": "ana", "feedback": ["a declared note"]}})
    assert arm.represent("ana")["feedback"] == ["a declared note"]


def test_default_representative_gets_its_own_background_and_feedback_not_another_characters():
    records = TableRecords({"feedback": {"feedback-general-assistant": {"items": ["be concise"]}}})
    arm = DeclaredAuthority({}, records=records)
    out = arm.represent("")
    assert out["feedback"] == ["be concise"]
