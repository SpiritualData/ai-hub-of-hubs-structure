"""The answer check goes round again while the answer still fails, until it passes or the limits say no, and says why it stopped."""
from hubofhubs.the_world.tools.delegated_agent_sessions import answer_check


def verdict(passed):
    return {"passed": passed, "parts": [] if passed else [{"part": "the account setup", "met": False, "why": "not said"}]}


def run(passes, allow_rounds):
    judged, resumed, told = list(passes), [], []

    def judge(original, answer, ask):
        return verdict(judged.pop(0))

    answer_check.judge = judge
    rounds = {"n": 0}

    def allowed():
        return "" if rounds["n"] < allow_rounds else "resume_cap"

    def resume(message):
        rounds["n"] += 1
        resumed.append(message)
        return f"answer {rounds['n']}"

    record = answer_check.run_round("do it", "answer 0", lambda *a: "", resume, allowed=allowed, emit=lambda phase, text, data: told.append((phase, text)))
    return record, resumed, told


def test_it_goes_round_until_the_answer_passes():
    record, resumed, told = run([False, False, True], allow_rounds=5)
    assert len(resumed) == 2 and record["after"]["passed"] and record["answer"] == "answer 2"


def test_it_stops_when_the_limits_say_no_and_says_so():
    record, resumed, told = run([False, False, False], allow_rounds=2)
    assert len(resumed) == 2 and record["skipped"] == "resume_cap" and told[-1][0] == "hub_stop" and "no further round" in told[-1][1]
