"""Levelled Rating (hubofhubs/intelligence/critical_thinking/response_quality/levelled_rating.py): the model call stays scripted, never
real, so every test here is offline."""
import json

from hubofhubs.intelligence.critical_thinking.response_quality.date_arithmetic import DateArithmetic
from hubofhubs.intelligence.critical_thinking.response_quality.em_dash_free import EmDashFree
from hubofhubs.intelligence.critical_thinking.response_quality.evidence_check import EvidenceCheck
from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import GroundedFigures
from hubofhubs.intelligence.critical_thinking.response_quality.levelled_rating import LevelledRating

SCALE = {"levels": [
    {"value": 1.0, "name": "Excellent", "meaning": "No gap at all."},
    {"value": 0.75, "name": "Sound", "meaning": "Minor gaps only."},
    {"value": 0.5, "name": "Partial", "meaning": "A real gap remains."},
    {"value": 0.0, "name": "Unsound", "meaning": "Fails the question."},
], "pass": 0.75}
QUESTIONS = [
    {"area": "clarity", "question": "Is the writing clear?", "weight": 1.0},
    {"area": "evidence", "question": "Is every claim supported?", "weight": 2.0},
]
WORK = "The garden has twelve beds and four are planted this spring."


def reply(*rows):
    return json.dumps({"ratings": list(rows)})


def arm(_unused=None):
    return LevelledRating(None)  # plumbing is never read: every test passes its own ``ask`` to ``rate``


def rate(ask, **kw):
    return arm().rate(WORK, QUESTIONS, SCALE, ask=ask, **kw)


def test_both_areas_sound_gives_a_weighted_score_and_passes():
    out = rate(lambda p: reply({"area": "clarity", "level": 1.0, "reason": "clear throughout"},
                                {"area": "evidence", "level": 0.75, "reason": "mostly, quoting \"twelve beds\" as the one soft spot"}))
    assert out["ratings"][0] == {"area": "clarity", "level": 1.0, "name": "Excellent", "reason": "clear throughout"}
    assert round(out["score"], 4) == round((1.0 * 1.0 + 0.75 * 2.0) / 3.0, 4)
    assert out["passes"] is True
    assert out["judge"] == "ai" and out["blind"] is True and out["perspective"] == ""


def test_weight_shifts_the_score_toward_the_heavier_area():
    out = rate(lambda p: reply({"area": "clarity", "level": 0.0, "reason": "unclear, see \"twelve beds\""},
                                {"area": "evidence", "level": 1.0, "reason": "fully supported"}))
    assert round(out["score"], 4) == round((0.0 * 1.0 + 1.0 * 2.0) / 3.0, 4)


def test_level_below_top_needs_a_quote_from_the_work_or_fails_closed():
    out = rate(lambda p: reply({"area": "clarity", "level": 0.5, "reason": "a gap remains, no quote here"},
                                {"area": "evidence", "level": 1.0, "reason": "fully supported"}))
    assert out["ratings"] == [] and out["passes"] is False and "unreadable" in out


def test_level_below_top_with_a_quote_from_the_work_is_accepted():
    out = rate(lambda p: reply({"area": "clarity", "level": 0.5, "reason": "a gap: \"twelve beds\" is stated with no context"},
                                {"area": "evidence", "level": 1.0, "reason": "fully supported"}))
    assert out["ratings"][0]["level"] == 0.5 and "unreadable" not in out


def test_na_level_needs_no_quote_but_blanks_the_score_and_fails_the_pass():
    out = rate(lambda p: reply({"area": "clarity", "level": "n/a", "reason": "not applicable to this work"},
                                {"area": "evidence", "level": 1.0, "reason": "fully supported"}))
    assert out["ratings"][0] == {"area": "clarity", "level": "n/a", "name": "n/a", "reason": "not applicable to this work"}
    assert out["score"] is None and out["passes"] is False


def test_a_level_the_scale_does_not_define_fails_closed():
    out = rate(lambda p: reply({"area": "clarity", "level": 0.9, "reason": "almost there"},
                                {"area": "evidence", "level": 1.0, "reason": "fully supported"}))
    assert out == {"ratings": [], "passes": False, "unreadable": out["unreadable"], "raw": out["raw"]}   # the reply is kept for a person to read
    assert "0.9" in out["unreadable"]


def test_a_missing_area_fails_closed():
    out = rate(lambda p: reply({"area": "clarity", "level": 1.0, "reason": "clear"}))
    assert out["ratings"] == [] and "evidence" in out["unreadable"]


def test_a_level_with_no_reason_fails_closed():
    out = rate(lambda p: reply({"area": "clarity", "level": 1.0, "reason": ""},
                                {"area": "evidence", "level": 1.0, "reason": "fully supported"}))
    assert out["ratings"] == [] and "no reason" in out["unreadable"]


def test_unparsable_reply_fails_closed():
    assert rate(lambda p: "not json at all")["unreadable"]
    assert rate(lambda p: "")["unreadable"]


def test_a_failed_call_fails_closed_and_never_raises():
    def boom(prompt):
        raise RuntimeError("down")
    out = rate(boom)
    assert out == {"ratings": [], "passes": False, "unreadable": out["unreadable"]}
    assert "RuntimeError" in out["unreadable"]


def test_no_questions_fails_closed():
    assert arm(None).rate(WORK, [], SCALE)["unreadable"]


def test_the_perspective_name_background_and_feedback_reach_the_prompt():
    seen = {}

    def capture(prompt):
        seen["prompt"] = prompt
        return reply({"area": "clarity", "level": 1.0, "reason": "clear"}, {"area": "evidence", "level": 1.0, "reason": "supported"})
    perspective = {"name": "Ada", "background": "a careful editor", "feedback": ["wants shorter sentences", "dislikes vague claims"]}
    out = arm(None).rate(WORK, QUESTIONS, SCALE, perspective=perspective, ask=capture)
    assert "Ada" in seen["prompt"] and "a careful editor" in seen["prompt"]
    assert "wants shorter sentences" in seen["prompt"] and "dislikes vague claims" in seen["prompt"]
    assert out["perspective"] == "Ada"


def test_blind_flag_changes_the_prompt_and_is_echoed_in_the_result():
    seen = {}

    def capture(prompt):
        seen["prompt"] = prompt
        return reply({"area": "clarity", "level": 1.0, "reason": "clear"}, {"area": "evidence", "level": 1.0, "reason": "supported"})
    out = arm(None).rate(WORK, QUESTIONS, SCALE, blind=False, ask=capture)
    assert "not blind" in seen["prompt"] and out["blind"] is False
    seen.clear()
    arm(None).rate(WORK, QUESTIONS, SCALE, blind=True, ask=capture)
    assert "blind rating" in seen["prompt"]


def test_context_reaches_the_prompt():
    seen = {}

    def capture(prompt):
        seen["prompt"] = prompt
        return reply({"area": "clarity", "level": 1.0, "reason": "clear"}, {"area": "evidence", "level": 1.0, "reason": "supported"})
    arm(None).rate(WORK, QUESTIONS, SCALE, context="Garden notes: twelve beds, four planted.", ask=capture)
    assert "Garden notes: twelve beds, four planted." in seen["prompt"]


def test_ask_override_is_used_over_plumbing():
    calls = []
    out = LevelledRating(None).rate(WORK, QUESTIONS, SCALE, ask=lambda p: (calls.append(p) or
                                     reply({"area": "clarity", "level": 1.0, "reason": "clear"}, {"area": "evidence", "level": 1.0, "reason": "ok"})))
    assert len(calls) == 1 and out["passes"] is True


def test_judge_critique_repair_are_no_ops_for_this_arm():
    rater = LevelledRating(None)
    assert rater.judge("a response") == [] and rater.critique("a response") == []
    assert rater.repair("a response") == "a response"


def test_the_deterministic_arms_fail_closed_for_rate():
    expected = {"ratings": [], "passes": False, "unreadable": "no rater in this arm"}
    for cls in (EvidenceCheck, DateArithmetic, EmDashFree, GroundedFigures):
        assert cls().rate(WORK, QUESTIONS, SCALE) == expected
