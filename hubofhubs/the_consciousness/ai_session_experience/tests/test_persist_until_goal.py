"""A run whose goal is not met keeps going until the goal is met, the budget is reached, or a justified blocker stops it. A fake runner, no model."""
from hubofhubs.the_consciousness.ai_session_experience.session_harnesses import StreamHarness
from hubofhubs.the_consciousness.ai_session_experience.terminal_experience import hub_lines
from hubofhubs.the_intelligence.critical_thinking.goal_completion import stop_rule
from hubofhubs.the_world.tools.deep import DeepResult


class FakeRunner:
    def __init__(self, script, ceiling_usd=20.0):
        self.script, self.calls, self.ceiling_usd, self.ceiling_seconds = list(script), [], ceiling_usd, 4 * 3600.0

    def run_goal(self, goal, brief="", emit=None, run_id="", resume_session_id=None, cancel_check=None, **extra):
        self.calls.append((goal, resume_session_id))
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
    assert done.outcome == "met" and len(runner.calls) == 3 and runner.calls[1][1] == "s1"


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
