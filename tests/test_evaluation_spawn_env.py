"""The evaluation callers that start ``claude`` pass a child environment without billing credentials (a fake process, no model)."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "evaluation"))

GONE = {"ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "CLAUDECODE", "ANTHROPIC_BASE_URL"}


def dirty(monkeypatch):
    for name in GONE:
        monkeypatch.setenv(name, "http://127.0.0.1:18770" if name == "ANTHROPIC_BASE_URL" else "x")


def fake_run(seen):
    def run(cmd, **kwargs):
        seen.append(kwargs.get("env"))

        class Done:
            stdout = '{"result": "{\\"items\\": []}", "total_cost_usd": 0, "modelUsage": {}, "usage": {}}'
            returncode = 0
        return Done()
    return run


def test_the_hard_session_judge_gets_a_clean_environment(monkeypatch):
    from agent_sessions_hard import score
    dirty(monkeypatch)
    seen = []
    monkeypatch.setattr(subprocess, "run", fake_run(seen))
    score.ask_judge("p")
    assert seen and not GONE & set(seen[0])


def test_the_terminal_presentation_judge_gets_a_clean_environment(monkeypatch):
    from terminal_presentation.judged import judge
    dirty(monkeypatch)
    seen = []
    monkeypatch.setattr(subprocess, "run", fake_run(seen))
    judge.default_caller()("p", "fast")
    assert seen and not GONE & set(seen[0])


def test_the_aime_claude_arm_gets_a_clean_environment(monkeypatch):
    from model_quality_aime import runners
    dirty(monkeypatch)
    seen = []
    monkeypatch.setattr(subprocess, "run", fake_run(seen))

    class Meter:
        model = ""

        def wrap(self, counter, names):
            pass
    runners.claude_arm("haiku")(Meter())("ask", {"question": "q"})
    assert seen and not GONE & set(seen[0])
