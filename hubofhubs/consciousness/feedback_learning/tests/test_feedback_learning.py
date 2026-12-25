"""Feedback Learning proposes one scoped edit for feedback that names its target, and ESOI Application applies it through the Consciousness flow."""
import json

from hubofhubs.consciousness.feedback_learning.propose import KeptNote, ScopedRecordEdit
from hubofhubs.consciousness.feedback_learning.recognised_correction import RecognisedCorrection
from hubofhubs.consciousness.flow import ConsciousnessComposition
from hubofhubs.consciousness.judgment_calls.judgment import SeverityPolicy
from hubofhubs.intelligence.critical_thinking.esoi_application.apply import RecordFieldEdit

SPECS = [{"id": "sol-a", "kind": "solution", "name": "Solution A", "text": "Answers plainly."}]


def canned(responses):
    """A scripted ``ask``: the first call sees ``Person's message`` in its prompt and gets ``responses[0]``; any later call gets ``responses[1]``."""
    def ask(prompt):
        return json.dumps(responses[0] if "Person's message" in prompt else responses[1])
    return ask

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


POLICY = {"text": "do not ask me about mail to my own team", "about": "policy-p1", "field": "proceed_up_to:sending", "to": "high", "concerns": "ask_policy"}


def test_wording_about_how_much_a_risk_matters_is_a_risk_weight_and_wording_about_when_to_be_asked_is_an_ask_policy_threshold():
    weight = ScopedRecordEdit().learn("p1", dict(WEIGHT, text="deleting is worse than paying for me", field="deletion", to=0.95))["edit"]
    assert (weight["kind"], weight["field"], weight["value"]) == ("risk_weights_edit", "deletion", 0.95)
    threshold = ScopedRecordEdit().learn("p1", POLICY)["edit"]
    assert (threshold["kind"], threshold["target"], threshold["field"], threshold["value"], threshold["scope"]) == ("ask_policy_edit", "policy-p1", "proceed_up_to:sending", "high", "p1")
    assert set(threshold) == set(weight)       # the same shape: one scoped edit to one field
    assert ScopedRecordEdit().learn("p1", dict(POLICY, field="proceed_up_to", to="medium"))["edit"]["field"] == "proceed_up_to"       # "ask me before anything over medium"


def test_a_threshold_that_is_not_a_severity_or_a_field_the_policy_lacks_is_not_guessed_at():
    arm = ScopedRecordEdit()
    assert arm.learn("p1", dict(POLICY, field="proceed_up_to", to="500"))["edit"] is None       # an amount is not a severity: the policy has no amount threshold
    assert arm.learn("p1", dict(POLICY, field="mood"))["edit"] is None
    assert arm.learn("p1", dict(POLICY, field="ask_to:sending", to="zee"))["edit"] is None
    assert arm.learn("p1", dict(POLICY, field="ask_to", to="zee"))["edit"]["value"] == "zee"


def test_a_correction_that_names_both_yields_both_proposals_and_one_part_unresolved_does_not_hide_the_other():
    both = ScopedRecordEdit().learn("p1", {"text": "deleting is worse than paying, and do not ask me about team mail", "corrections": [dict(WEIGHT, field="deletion", to=0.95), POLICY]})
    assert [e["kind"] for e in both["edits"]] == ["risk_weights_edit", "ask_policy_edit"] and both["edit"] == both["edits"][0]
    assert both["edits"][1]["reason"] == "do not ask me about mail to my own team"       # a part keeps its own wording
    half = ScopedRecordEdit().learn("p1", {"text": "x", "corrections": [dict(WEIGHT, to="a lot"), POLICY]})
    assert [e["kind"] for e in half["edits"]] == ["ask_policy_edit"] and "risk weight" in half["unresolved"]
    assert ScopedRecordEdit().learn("p1", {"text": "x", "corrections": [dict(WEIGHT, to="a lot")]})["edit"] is None


def test_an_ask_policy_proposal_is_applied_to_the_persons_policy_and_judgment_calls_reads_it():
    esoi = RecordFieldEdit({"policies": {"policy-p1": {"proceed_up_to": "low", "decline_from": "", "ask_to": "human"}}})
    out = ConsciousnessComposition(None, None, SeverityPolicy(), ScopedRecordEdit(), esoi, None).learn("p1", POLICY)
    row = esoi.records["policies"]["policy-p1"]
    assert row["proceed_up_to:sending"] == "high" and out["steps"][-1]["status"] == "done"       # a class threshold is new on the row, so it is added
    mail = {"severity": "high", "reason": "sends", "risk_class": "sending"}
    assert SeverityPolicy({"p1": row}).decide(mail, "p1")["decision"] == "proceed"          # mail to the team is no longer asked about
    assert SeverityPolicy({"p1": row}).decide(dict(mail, risk_class="payment"), "p1")["decision"] == "ask"       # another class still is


def test_an_unreadable_reply_or_a_low_confidence_reply_proposes_nothing():
    arm = RecognisedCorrection(None)
    assert arm.recognise("x", "y", ask=lambda p: "not json")["is_correction"] is False
    low = canned([{"is_correction": True, "correction": "say less", "confidence": 0.4}, {}])
    out = arm.recognise("too long", "a long answer", ask=low)
    assert out["is_correction"] is False and out["edit"] is None


def test_a_message_the_model_says_corrects_nothing_proposes_nothing():
    arm = RecognisedCorrection(None)
    reply = canned([{"is_correction": False, "correction": "", "confidence": 0.9}, {}])
    out = arm.recognise("thanks", "an answer", ask=reply)
    assert out == {"is_correction": False, "correction": "", "edit": None, "knowledge": None, "ratings": [], "person": ""}


def test_a_correction_with_no_specifications_is_recognised_but_proposes_no_edit():
    arm = RecognisedCorrection(None)
    reply = canned([{"is_correction": True, "correction": "say less", "confidence": 0.9}, {}])
    out = arm.recognise("too long", "a long answer", person="p1", ask=reply)
    assert out["is_correction"] is True and out["correction"] == "say less" and out["edit"] is None and out["knowledge"] is None


def test_a_correction_with_specifications_names_the_one_that_allowed_the_mistake_and_a_knowledge_item():
    arm = RecognisedCorrection(None)
    reply = canned([{"is_correction": True, "correction": "say less", "confidence": 0.9},
                    {"specification_id": "sol-a", "field": "approach", "value": "Be concise.", "knowledge": "Readers want brevity."}])
    out = arm.recognise("too long", "a long answer", person="p1", specifications=SPECS, ask=reply)
    assert out["edit"] == {"kind": "spec_edit", "target": "sol-a", "field": "approach", "value": "Be concise.", "scope": "p1", "reason": "say less"}
    held = out["knowledge"]
    assert {k: held[k] for k in ("claim", "kind", "perspective", "context", "solution_ids", "status")} == {
        "claim": "Readers want brevity.", "kind": "lesson", "perspective": "p1", "context": out["correction"], "solution_ids": ["sol-a"], "status": "active"}
    assert held["source"].startswith("mistake: ")
    assert out["ratings"] == []


def test_a_specification_id_outside_the_list_given_proposes_no_edit():
    arm = RecognisedCorrection(None)
    reply = canned([{"is_correction": True, "correction": "say less", "confidence": 0.9},
                    {"specification_id": "sol-nope", "field": "approach", "value": "Be concise."}])
    out = arm.recognise("too long", "a long answer", specifications=SPECS, ask=reply)
    assert out["edit"] is None


def test_a_scale_given_by_the_caller_produces_ratings_and_none_given_produces_none():
    arm = RecognisedCorrection(None)
    reply = canned([{"is_correction": True, "correction": "say less", "confidence": 0.9},
                    {"specification_id": "sol-a", "field": "approach", "value": "Be concise.", "knowledge": "k",
                     "ratings": [{"specification_id": "sol-a", "rating": "trial"}]}])
    out = arm.recognise("too long", "a long answer", specifications=SPECS, scale=["trial", "tier-2"], ask=reply)
    assert out["ratings"] == [{"specification_id": "sol-a", "rating": "trial"}]
    no_scale = arm.recognise("too long", "a long answer", specifications=SPECS, ask=reply)
    assert no_scale["ratings"] == []


def test_a_blank_message_is_not_a_correction_and_makes_no_call():
    arm = RecognisedCorrection(None)
    calls = []
    out = arm.recognise("  ", "an answer", ask=lambda p: calls.append(p) or "{}")
    assert out["is_correction"] is False and calls == []
