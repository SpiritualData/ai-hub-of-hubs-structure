"""Tests of the AI Session Experience composition: one session gives the structure, the frontend data and the terminal lines."""
import io

from hubofhubs.consciousness.ai_session_experience.flow import AiSessionExperienceComposition
from hubofhubs.consciousness.ai_session_experience.frontend_interface.wire import JsonWire
from hubofhubs.consciousness.ai_session_experience.interface import SessionExperiencing
from hubofhubs.consciousness.ai_session_experience.structure_in_view.tree import EventTree
from hubofhubs.consciousness.ai_session_experience.terminal_experience.repl import LineRepl


EVENTS = [{"type": "run-started", "goal": "g", "solution": "plan-and-respond-to-a-request"},
          {"type": "agent-started", "agent_id": "the-mind-planner", "parent_id": "main", "task": "Planner", "solution": "plan-a-request-into-pieces"}]


def test_one_session_gives_three_views():
    arm = AiSessionExperienceComposition(LineRepl(), JsonWire(), EventTree())
    assert isinstance(arm, SessionExperiencing)
    out = arm.present(EVENTS)
    assert [n["solution"] for n in out["structure"]["tree"]] == ["plan-and-respond-to-a-request"] and out["frontend"]["helpers"][0]["solution"] == "plan-a-request-into-pieces"
    assert out["terminal"][0].startswith("  plan-and-respond-to-a-request") or "plan-and-respond-to-a-request" in out["terminal"][0]
    assert [s["status"] for s in out["steps"]] == ["done", "done", "done"]


def test_converse_goes_to_the_terminal():
    out = io.StringIO()
    code = AiSessionExperienceComposition(LineRepl(), JsonWire(), EventTree()).converse(lambda text: "heard", ["/quit\n"], out)
    assert code == 0


def test_remembered_keeps_a_failed_request_for_the_next_message():
    from hubofhubs.api import Finished, Remembered, RunStarted

    class Fake:
        name, capabilities = "fake", None
        def __init__(self):
            self.goals, self.outcomes = [], ["failed", "met", "met"]
        def start(self, goal, sink, resume_session_id=""):
            self.goals.append(goal)
            sink(RunStarted(goal=goal))
            return Finished(outcome=self.outcomes.pop(0))
        def control(self, control):
            return False

    fake, seen = Fake(), []
    harness = Remembered(fake)
    harness.start("add a page to the site", seen.append)
    harness.start("try again, I just signed in", seen.append)
    harness.start("thanks", seen.append)
    assert fake.goals[0] == "add a page to the site"
    assert "add a page to the site" in fake.goals[1] and fake.goals[1].startswith("try again, I just signed in")
    assert fake.goals[2] == "thanks"
    assert [e.goal for e in seen if isinstance(e, RunStarted)][1] == "try again, I just signed in"
