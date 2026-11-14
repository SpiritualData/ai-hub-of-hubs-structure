"""An invalid Claude login is a typed error that stops work, not a flood: the call fails typed, no further CLI starts while it is known bad, a planner
call does not swallow it, the card index stops at its first failure, and repeats of one notice collapse. The CLI is never started: ``run_in_group`` is replaced."""
import json
import logging

import pytest

from hubofhubs.the_world.model_plumbing.vendor_model_caller import claude_cli as ccp
from hubofhubs.the_world.model_plumbing.vendor_model_caller.claude_cli import (
    LOGIN, AuthenticationError, ClaudeCliProvider, LoginState, UsageLimitError, authentication_failed, login_failure)
from hubofhubs.the_world.model_plumbing.vendor_model_caller.stops_work import stops_work

EXPIRED = {"type": "result", "subtype": "success", "is_error": True, "num_turns": 1, "total_cost_usd": 0,
           "result": "Failed to authenticate: this login reached its time limit and cannot be renewed. Run `claude auth login` to sign in again"}
OK = {"type": "result", "subtype": "success", "is_error": False, "result": "hello", "usage": {}}


@pytest.fixture(autouse=True)
def clean_login():
    LOGIN.worked()
    yield
    LOGIN.worked()


def started(monkeypatch, envelope, returncode=1):
    """Replace the CLI start: it answers ``envelope`` and counts how many times it was asked."""
    calls = []

    def fake_run(cmd, **kwargs):
        calls.append(cmd)

        class P:
            stdout = json.dumps(envelope).encode()
            stderr = b""
        P.returncode = returncode
        return P()
    monkeypatch.setattr(ccp, "run_in_group", fake_run)
    monkeypatch.setattr(ccp, "_supported_flags", lambda binary: set())
    monkeypatch.setattr(ClaudeCliProvider, "_resolve_binary", lambda self: "claude")
    return calls


def test_a_structured_401_is_an_invalid_login_and_other_statuses_are_not():
    assert authentication_failed({"api_error_status": 401, "result": "x"}, "x")
    assert not authentication_failed({"api_error_status": 404, "result": "Failed to authenticate"}, "Failed to authenticate")


def test_without_a_status_only_the_cli_s_own_message_at_its_start_counts():
    assert authentication_failed({"result": "x"}, "Failed to authenticate: this login reached its time limit")
    assert not authentication_failed({"result": "x"}, "the file said: Failed to authenticate")
    assert not authentication_failed(None, "API Error: 404 model not found")


def test_the_expired_login_envelope_raises_the_typed_error(monkeypatch):
    calls = started(monkeypatch, EXPIRED)
    with pytest.raises(AuthenticationError) as caught:
        ClaudeCliProvider().answer([{"role": "user", "content": "hi"}], model="haiku")
    assert "time limit" in str(caught.value) and stops_work(caught.value) and login_failure(caught.value) is caught.value
    assert len(calls) == 1


def test_no_cli_is_started_while_the_login_is_known_bad(monkeypatch):
    calls = started(monkeypatch, EXPIRED)
    provider = ClaudeCliProvider()
    for _ in range(6):
        with pytest.raises(AuthenticationError):
            provider.answer([{"role": "user", "content": "hi"}], model="haiku")
    assert len(calls) == 1          # six calls, one CLI


def test_the_note_lapses_so_a_fresh_sign_in_is_tried_and_a_success_clears_it(monkeypatch):
    now = [0.0]
    state = LoginState(recheck_seconds=15.0, clock=lambda: now[0])
    state.failed("bad")
    assert state.known_bad() == "bad"
    now[0] = 16.0
    assert state.known_bad() is None
    state.failed("bad")
    state.worked()
    assert state.known_bad() is None
    calls = started(monkeypatch, OK, returncode=0)
    LOGIN.failed("old failure")
    LOGIN.failed_at = LOGIN.clock() - 60            # the re-check interval has passed
    assert ClaudeCliProvider().answer([{"role": "user", "content": "hi"}], model="haiku") == "hello"
    assert len(calls) == 1 and LOGIN.known_bad() is None


def test_a_planner_call_does_not_swallow_an_invalid_login(monkeypatch):
    started(monkeypatch, EXPIRED)
    with pytest.raises(AuthenticationError):
        ClaudeCliProvider().plan("prompt", model="haiku", tool_schema={"name": "decide", "input_schema": {"type": "object"}})


def test_a_usage_limit_also_stops_work_and_an_ordinary_error_does_not():
    assert stops_work(UsageLimitError(None, "limit")) and stops_work(AuthenticationError())
    assert not stops_work(RuntimeError("claude CLI exited 1: API Error: 404"))
    wrapped = RuntimeError("outer")
    wrapped.__cause__ = AuthenticationError()
    assert stops_work(wrapped)


def test_the_area_stages_re_raise_it_so_the_pass_stops(monkeypatch):
    from hubofhubs.the_body.internal_context.card_store.context_card_extraction import discover_areas, extract_topic_cards

    class Provider:
        def answer(self, messages, model=None, **kwargs):
            raise AuthenticationError("login")
    with pytest.raises(AuthenticationError):
        discover_areas(["a.md"], Provider(), "haiku")
    with pytest.raises(AuthenticationError):
        extract_topic_cards({"name": "a", "files": ["a.md"]}, {"a.md"}, Provider(), "haiku")


def test_repeats_of_one_notice_with_other_values_are_one_line_and_a_count(tmp_path):
    from hubofhubs.the_consciousness.ai_session_experience.opencode_server.screen_log import ScreenLog
    said = []
    handler = ScreenLog(lambda text: said.append(text), tmp_path / "chat.log")
    log = logging.getLogger("hub.test.dedupe")
    log.setLevel(logging.DEBUG)
    log.addHandler(handler)
    try:
        for area in ("a", "b", "c", "d", "e"):
            log.error("context index: topic extraction failed for area %r", area)
    finally:
        log.removeHandler(handler)
        handler.write_summary()
        handler.close()
    assert said[0].startswith("context index: topic extraction failed for area 'a'")
    assert len([s for s in said if "topic extraction" in s]) == 1
    assert said[-1].startswith("4 more notices. Details:")
