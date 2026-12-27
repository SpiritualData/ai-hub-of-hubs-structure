"""A run whose goal is not met keeps going until the goal is met, the budget is reached, or a justified blocker stops it. A fake runner, no model."""
from hubofhubs.consciousness.ai_session_experience.session_harnesses import StreamHarness
from hubofhubs.consciousness.ai_session_experience.terminal_experience import hub_lines
from hubofhubs.intelligence.critical_thinking.goal_completion import stop_rule
from hubofhubs.world.tools.deep import DeepResult


class FakeRunner:
    def __init__(self, script, ceiling_usd=20.0, verdicts=()):
        self.verdicts = list(verdicts)
        self.script, self.calls, self.ceiling_usd, self.ceiling_seconds = list(script), [], ceiling_usd, 4 * 3600.0

    def run_goal(self, goal, brief="", emit=None, run_id="", resume_session_id=None, cancel_check=None, **extra):
        self.calls.append((goal, resume_session_id))
        if goal.startswith("Before this is reported"):
            return DeepResult(met=True, output=self.verdicts.pop(0) if self.verdicts else "GOAL: MET", session_id="s1", cost_usd=0.0, tokens=1)
        met, cost, changed = self.script.pop(0) if self.script else (False, 0.1, ["a.txt"])
        return DeepResult(met=met, output="out", error=None if met else "not done yet", session_id="s1", cost_usd=cost, tokens=10,
                          observations=[f"changed {n}" for n in changed])


def run(script, **kwargs):
    runner = FakeRunner(script, **kwargs)
    events = []
    done = StreamHarness(runner).start("do the thing", events.append)
    return runner, done, events


def test_an_unmet_run_is_resumed_until_it_is_met():
    runner, done, _ = run([(False, 0.1, ["a"]), (False, 0.2, ["b"]), (True, 0.3, ["c"])])
    assert done.outcome == "met" and len(runner.calls) == 4 and runner.calls[1][1] == "s1"


def test_the_budget_ends_an_unmet_run_and_the_closing_line_says_so():
    runner, done, _ = run([(False, 19.0, ["a"])])
    assert done.outcome == "unmet" and done.end_reason == "unmet_stopped:ceiling_spend" and len(runner.calls) == 1
    assert "the budget ran out" in hub_lines.left_line(done.outcome, done.error, done.end_reason, 0)


def test_rounds_that_change_nothing_are_a_named_blocker_not_a_silent_stop():
    runner, done, _ = run([(False, 0.1, [])] * 3)
    assert done.outcome == "unmet" and done.end_reason == "unmet_stopped:stalled" and len(runner.calls) == 3
    assert "blocked: three rounds in a row changed nothing" in hub_lines.left_line(done.outcome, done.error, done.end_reason, 0)


def test_a_worker_that_needs_a_person_is_not_resumed():
    class Asks(FakeRunner):
        def run_goal(self, *a, **k):
            result = super().run_goal(*a, **k)
            result.decision_id = "d1"
            return result
    runner = Asks([(False, 0.1, ["a"])])
    StreamHarness(runner).start("x", lambda e: None)
    assert len(runner.calls) == 1


def test_persist_rule_continues_on_a_plateau_that_decide_would_stop_on():
    history = {"iterations": [{"verdict": False, "changed": 1, "metric": 5.0, "spend_usd": 0.1}, {"verdict": False, "changed": 1, "metric": 5.0, "spend_usd": 0.1}],
               "metric": {"better": "lower", "target": 0.0}, "ceiling": {"spend_usd": 20.0}}
    assert stop_rule.decide(history)["code"] == "plateau"
    assert stop_rule.persist(history)["continue"] is True


def test_a_run_that_ends_cleanly_but_says_not_met_is_resumed_and_a_blocker_is_named():
    runner = FakeRunner([(True, 0.1, ["a"]), (True, 0.1, ["b"])], verdicts=["GOAL: NOT MET - b.txt missing", "GOAL: BLOCKED - an approval only you can give"])
    done = StreamHarness(runner).start("do the thing", [].append)
    assert done.outcome == "unmet" and done.end_reason == "unmet_stopped:needs_human"
    assert any("b.txt missing" in call[0] for call in runner.calls)
    assert "blocked: what is missing only you can supply" in hub_lines.left_line(done.outcome, done.error, done.end_reason, 0)


# --- the live failure of 2026-11-19: the verdict question set off the answer check's rounds, and a check that gave up closed as "Goal met" ---------------------------------

class CheckingRunner(FakeRunner):
    """A runner whose own answer check (``answer_check.run_round``) runs after every turn it is not told is plain, as the native runner's does."""

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        import threading
        self.local, self.checked = threading.local(), []

    def run_goal(self, goal, brief="", emit=None, run_id="", resume_session_id=None, cancel_check=None, **extra):
        from hubofhubs.world.tools.delegated_agent_sessions import answer_check
        from hubofhubs.world.tools.delegated_agent_sessions.run_ceilings import plain
        result = super().run_goal(goal, brief, emit, run_id, resume_session_id, cancel_check, **extra)
        if plain(self) or not result.met:
            return result
        self.checked.append(goal)
        record = answer_check.run_round("install the app", result.output, lambda s, p: "", lambda m: "still not installed", allowed=lambda: "",
                                        emit=lambda phase, text, data: emit and emit(type("E", (), {"type": "status", "text": text, "data": dict(data, phase=phase)})()))
        return answer_check.settle(result, record)


def test_the_verdict_question_is_a_plain_turn(monkeypatch):
    """The work passes its answer check; the closing verdict question is asked after it and must not be judged against the request as if it were the work."""
    from hubofhubs.world.tools.delegated_agent_sessions import answer_check
    monkeypatch.setattr(answer_check, "judge", lambda original, answer, ask, apart="", holds="": {"passed": answer == "out", "parts": [{"part": "install the app", "met": answer == "out", "reason": "r"}]})
    runner = CheckingRunner([(True, 0.1, ["a"])], verdicts=["GOAL: MET"])
    done = StreamHarness(runner).start("install the app", [].append)
    assert [goal.startswith("Before this is reported") for goal, _ in runner.calls] == [False, True]
    assert runner.checked == ["install the app"] and done.outcome == "met"


def test_a_check_that_gave_up_is_not_met_and_its_stop_is_said_once(monkeypatch):
    from hubofhubs.world.tools.delegated_agent_sessions import answer_check
    monkeypatch.setattr(answer_check, "judge", lambda original, answer, ask, apart="", holds="": {"passed": False, "parts": [{"part": "install the app on the phone", "met": False, "reason": "no"}]})
    runner = CheckingRunner([(True, 0.1, ["a"])], verdicts=["GOAL: MET"])
    events = []
    done = StreamHarness(runner).start("install the app", events.append)
    assert done.outcome == "unmet" and done.end_reason == "unmet_stopped:answer_stalled" and "install the app on the phone" in done.error
    assert not any(goal.startswith("Before this is reported") for goal, _ in runner.calls)      # a run that is not met is not asked whether it is
    stops = [e for e in events if getattr(e, "kind", "") == "decision" and getattr(e, "decision", "") == "stop"]
    assert len(stops) == 1 and stops[0].reason == "answer_stalled"                                  # said once, not again by the closing
    assert "blocked: three rounds in a row got no closer" in hub_lines.left_line(done.outcome, done.error, done.end_reason, 0)
