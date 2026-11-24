"""Why a quiet parent session is not idle: a subagent is working (``hubofhubs.world.tools.delegated_agent_sessions.session``). Offline."""
import json
import os
import time

from hubofhubs.world.tools.delegated_agent_sessions.session import subagent_work_in_flight


def _write(path, recs):
    path.write_text("\n".join(json.dumps(r) for r in recs) + "\n")


def _use(i):
    return {"message": {"content": [{"type": "tool_use", "id": i, "name": "Agent", "input": {}}]}}


def _res(i):
    return {"message": {"content": [{"type": "tool_result", "tool_use_id": i}]}}


def test_pending_agent_call_is_not_idle(tmp_path):
    p = tmp_path / "s.jsonl"
    _write(p, [_use("a")])
    assert subagent_work_in_flight(p)


def test_finished_agent_call_with_no_subagent_files_is_idle(tmp_path):
    p = tmp_path / "s.jsonl"
    _write(p, [_use("a"), _res("a")])
    assert subagent_work_in_flight(p) is None


def test_fresh_subagent_file_is_not_idle(tmp_path):
    p = tmp_path / "s.jsonl"
    _write(p, [_res("a")])
    d = tmp_path / "s" / "subagents"
    d.mkdir(parents=True)
    (d / "agent-x.jsonl").write_text("{}")
    assert subagent_work_in_flight(p)


def test_stale_subagent_file_is_idle(tmp_path):
    p = tmp_path / "s.jsonl"
    _write(p, [_res("a")])
    d = tmp_path / "s" / "subagents"
    d.mkdir(parents=True)
    f = d / "agent-x.jsonl"
    f.write_text("{}")
    old = time.time() - 3600
    os.utime(f, (old, old))
    assert subagent_work_in_flight(p) is None


def test_pending_long_shell_command_is_not_idle(tmp_path):
    p = tmp_path / "s.jsonl"
    rec = {"message": {"content": [{"type": "tool_use", "id": "b", "name": "Bash", "input": {"command": "python -m esoi run x"}}]}}
    _write(p, [rec])
    assert "Bash" in subagent_work_in_flight(p)
    _write(p, [rec, _res("b")])
    assert subagent_work_in_flight(p) is None


def test_review_skips_the_reviewer_while_the_log_is_fresh(tmp_path, monkeypatch):
    from hubofhubs.world.tools.delegated_agent_sessions import subprocess_runner as sr
    log = tmp_path / "s.jsonl"
    _write(log, [_res("a")])
    calls = []
    runner = sr.SubprocessGoalRunner(sr.SubprocessConfig(working_dir=str(tmp_path), reviewer=lambda p: calls.append(p) or '{"stop": true, "reason": "x"}'))
    monkeypatch.setattr(sr, "resolve_session_file", lambda *a, **k: log)
    stop, _reason, _limit = runner.review_liveness(str(tmp_path), "s", 900, None, "r")
    assert stop is False and calls == []
    old = time.time() - 3600
    os.utime(log, (old, old))
    stop, _reason, _limit = runner.review_liveness(str(tmp_path), "s", 900, None, "r")
    assert stop is True and len(calls) == 1
