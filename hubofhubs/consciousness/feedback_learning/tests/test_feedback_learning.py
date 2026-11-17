"""Feedback Learning proposes one scoped edit for feedback that names its target, and ESOI Application applies it through the Consciousness flow."""
from hubofhubs.consciousness.feedback_learning.propose import KeptNote, ScopedRecordEdit
from hubofhubs.consciousness.flow import ConsciousnessComposition
from hubofhubs.consciousness.judgment_calls.judgment import SeverityPolicy
from hubofhubs.intelligence.critical_thinking.esoi_application.apply import RecordFieldEdit

FEEDBACK = {"text": "too long", "about": "profile-p1", "field": "concision", "to": "short", "concerns": "quality_profile"}


def test_feedback_that_names_its_target_becomes_an_edit_scoped_to_the_person_and_vague_feedback_is_not_guessed_at():
    edit = ScopedRecordEdit().learn("p1", FEEDBACK)["edit"]
    assert edit["scope"] == "p1" and edit["target"] == "profile-p1" and edit["kind"] == "quality_profile_edit"
    assert ScopedRecordEdit().learn("p1", {"text": "I did not like it"})["edit"] is None
    assert KeptNote().learn("p1", FEEDBACK)["edit"] is None


def test_a_correction_given_once_edits_the_profile_through_the_flow():
    esoi = RecordFieldEdit({"profiles": {"profile-p1": {"concision": "long"}}})
    out = ConsciousnessComposition(None, None, SeverityPolicy(), ScopedRecordEdit(), esoi, None).learn("p1", FEEDBACK)
    assert esoi.records["profiles"]["profile-p1"]["concision"] == "short" and out["steps"][-1]["status"] == "done"


WEIGHT = {"text": "payments matter most to me", "about": "risk-weights-p1", "field": "payment", "to": 0.9, "concerns": "risk_weights"}


def test_feedback_about_a_risk_weight_becomes_one_scoped_edit_and_a_bad_weight_is_not_guessed_at():
    edit = ScopedRecordEdit().learn("p1", WEIGHT)["edit"]
    assert edit == {"kind": "risk_weights_edit", "target": "risk-weights-p1", "field": "payment", "value": 0.9, "scope": "p1", "reason": "payments matter most to me"}
    assert set(edit) == set(ScopedRecordEdit().learn("p1", FEEDBACK)["edit"])      # the same shape as a quality profile edit
    assert ScopedRecordEdit().learn("p1", dict(WEIGHT, to="a lot"))["edit"] is None
    assert ScopedRecordEdit().learn("p1", dict(WEIGHT, to=-1))["edit"] is None


def test_a_risk_weight_proposal_is_applied_by_esoi_application_to_the_persons_weights():
    esoi = RecordFieldEdit({"risk_weights": {"risk-weights-p1": {"payment": 1.0}}})
    out = ConsciousnessComposition(None, None, SeverityPolicy(), ScopedRecordEdit(), esoi, None).learn("p1", WEIGHT)
    assert esoi.records["risk_weights"]["risk-weights-p1"]["payment"] == 0.9 and out["steps"][-1]["status"] == "done"
