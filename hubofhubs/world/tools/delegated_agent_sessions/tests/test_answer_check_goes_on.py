"""The answer check goes round again while the answer still fails and gets closer, until it passes, the limits say no or the rounds stall, says why it stopped, and an answer
that still fails when it stops is not a met goal."""
from types import SimpleNamespace

from hubofhubs.world.tools.delegated_agent_sessions import answer_check


def verdict(outcome):
    """``True`` passes; a number is that many unmet parts."""
    if outcome is True:
        return {"passed": True, "parts": [{"part": "the account setup", "met": True}]}
    return {"passed": False, "parts": [{"part": f"part {i}", "met": False, "reason": "not done"} for i in range(outcome)]}


def run(outcomes, allow_rounds, monkeypatch):
    judged, resumed, told = list(outcomes), [], []
    monkeypatch.setattr(answer_check, "judge", lambda original, answer, ask, *apart: verdict(judged.pop(0)))
    rounds = {"n": 0}

    def allowed():
        return "" if rounds["n"] < allow_rounds else "resume_cap"

    def resume(message):
        rounds["n"] += 1
        resumed.append(message)
        return f"answer {rounds['n']}"

    record = answer_check.run_round("do it", "answer 0", lambda *a: "", resume, allowed=allowed, emit=lambda phase, text, data: told.append((phase, text, data)))
    return record, resumed, told


def test_it_goes_round_until_the_answer_passes(monkeypatch):
    record, resumed, told = run([3, 2, True], allow_rounds=5, monkeypatch=monkeypatch)
    assert len(resumed) == 2 and record["after"]["passed"] and record["answer"] == "answer 2" and not record["stopped"]


def test_it_stops_when_the_limits_say_no_and_says_so(monkeypatch):
    record, resumed, told = run([4, 3, 2], allow_rounds=2, monkeypatch=monkeypatch)
    assert len(resumed) == 2 and record["stopped"] == "resume_cap" and told[-1][0] == "hub_stop" and "no further round" in told[-1][1]


def test_rounds_that_get_no_closer_stop_before_the_cap(monkeypatch):
    """The live failure: five rounds with the same steer and the same verdict, then the cap. The stop rule's stall (rounds in a row with no gain) ends it first."""
    record, resumed, told = run([2] * (answer_check.STALL_ROUNDS + 1), allow_rounds=5, monkeypatch=monkeypatch)
    assert len(resumed) == answer_check.STALL_ROUNDS and record["stopped"] == "answer_stalled"
    assert told[-1][0] == "hub_stop" and told[-1][2]["reason"] == "answer_stalled"


def test_a_round_that_gets_closer_resets_the_stall(monkeypatch):
    stall = answer_check.STALL_ROUNDS
    record, resumed, _told = run([3, 3, 2] + [2] * stall, allow_rounds=10, monkeypatch=monkeypatch)
    assert len(resumed) == 2 + stall and record["stopped"] == "answer_stalled"


def test_the_steer_asks_for_the_work_not_a_restated_answer():
    steer = answer_check.steer_message("Build the app and install it on the plugged-in phone", verdict(1))
    assert "carry out the work itself" in steer and "never only a description" in steer and "name exactly what it is" in steer
    assert "Answer it directly" not in steer and "—" not in steer


def test_giving_up_is_not_a_met_goal(monkeypatch):
    for outcomes, rounds, code in (([2] * (answer_check.STALL_ROUNDS + 1), 5, "answer_stalled"), ([4, 3, 2], 2, "resume_cap")):
        record, _resumed, _told = run(outcomes, rounds, monkeypatch)
        result = answer_check.settle(SimpleNamespace(met=True, error="", end_reason="", cancelled=False), record)
        assert result.met is False and result.end_reason == f"unmet_stopped:{code}" and result.error.startswith("still missing: part")


def test_what_only_the_person_can_give_is_tried_once_more_and_not_again(monkeypatch):
    waits = {"passed": False, "about_subject": True, "invents_task": False, "parts": [{"part": "set up the reminder", "met": False, "reason": "commands are refused", "only_they_can": True}]}
    monkeypatch.setattr(answer_check, "judge", lambda original, answer, ask, apart="", holds="": waits)
    resumed = []
    record = answer_check.run_round("Set up the reminder", "I could not.", lambda s, p: "", lambda steer: resumed.append(steer) or "I still could not.")
    assert len(resumed) == 1 and record["stopped"] == "needs_human"
    result = answer_check.settle(SimpleNamespace(met=True, error="", end_reason="", cancelled=False), record)
    assert result.met is False and result.end_reason == "unmet_stopped:needs_human"


def test_a_pass_leaves_the_run_as_it_was(monkeypatch):
    record, _r, _t = run([2, True], 5, monkeypatch)
    assert answer_check.settle(SimpleNamespace(met=True, end_reason=""), record).met is True


def test_no_opinion_leaves_the_run_as_it_was():
    none = answer_check.run_round("do it", "answer", lambda s, p: "garbage", lambda m: "x")
    assert answer_check.settle(SimpleNamespace(met=True, end_reason=""), none).met is True


def test_a_cancel_is_a_stop_not_a_met_goal(monkeypatch):
    monkeypatch.setattr(answer_check, "judge", lambda original, answer, ask, *apart: verdict(1))
    record = answer_check.run_round("do it", "answer", lambda *a: "", lambda m: "x", allowed=lambda: "cancelled")
    result = answer_check.settle(SimpleNamespace(met=True, end_reason="", cancelled=False), record)
    assert result.met is False and result.cancelled is True
