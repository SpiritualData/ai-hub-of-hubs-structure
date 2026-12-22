"""The Claude subscription usage limit is a WAIT, not a failure.

Before ``core/usage_limit.py``, a keyless (claude_cli) lane that ran out of allowance read Claude
Code's refusal ("You've hit your weekly limit · resets 1pm (America/Los_Angeles)") as ordinary run
output: deep runs reported a failed goal, planner calls swallowed it, and the lane kept claiming
work, marking its whole queue failed in seconds. These tests pin the replacement:

* recognising the refusal in each wording Claude Code uses, and reading when it resets
  (weekly with and without a date, session, the monthly-spend variant, the legacy epoch form,
  a relative "resets in"), and backing off when no reset can be read;
* the structured signal in the run's own session record (``quotaLimits.resetsAt``);
* the lane-wide note (record / active / clear / persisted across a restart);
* the provider raising a typed ``UsageLimitError`` and not spawning while the lane is paused;
* the deep runner returning ``usage_limited`` with the session kept for the resume;
* the executor putting the task back in the queue (never done/failed) with the session to resume,
  and never pausing a run that genuinely succeeded;
* the poller's lane pause holding new work without claiming it, and letting a task its owner
  released ("Start now") through.

Offline: no real ``claude`` binary, no network. Messages below are copied from real transcripts.
"""
from __future__ import annotations

import json
import os
import stat
import subprocess
import time
from datetime import datetime, timedelta, timezone

import pytest

from hubofhubs.world.model_plumbing.model_tier_chooser import usage_limit

WEEKLY_DATED = "You've hit your weekly limit · resets Sep 26, 1pm (America/Los_Angeles)"
WEEKLY = "You've hit your weekly limit · resets 1pm (America/Los_Angeles)"
SESSION = "You've hit your session limit · resets 8:30am (America/Los_Angeles)"
SPEND = ("You've hit your monthly spend limit · raise it at claude.ai/settings/usage?from=cc_cli_"
         "limit_message · your weekly limit resets 1pm (America/Los_Angeles)")

# 2026-09-25 16:05 UTC = 09:05 in Los Angeles (PDT, UTC-7).
NOW = datetime(2026, 9, 25, 16, 5, tzinfo=timezone.utc)


@pytest.fixture(autouse=True)
def fresh_note():
    usage_limit.reset_for_tests()
    yield
    usage_limit.reset_for_tests()


# --- recognising it, and when it resets ----------------------------------------------------------

def test_weekly_with_a_date():
    found = usage_limit.detect_usage_limit(WEEKLY_DATED, now=NOW)
    assert found and found.kind == "weekly" and found.label() == "weekly limit"
    assert found.resets_at == datetime(2026, 9, 26, 20, 0, tzinfo=timezone.utc)   # 1pm PDT


def test_weekly_clock_time_is_the_next_one():
    found = usage_limit.detect_usage_limit(WEEKLY, now=NOW)
    assert found.resets_at == datetime(2026, 9, 25, 20, 0, tzinfo=timezone.utc)    # today 1pm
    later = datetime(2026, 9, 25, 21, 0, tzinfo=timezone.utc)                      # 2pm PDT
    assert usage_limit.detect_usage_limit(WEEKLY, now=later).resets_at == \
        datetime(2026, 9, 26, 20, 0, tzinfo=timezone.utc)                           # tomorrow


def test_session_limit_with_minutes():
    found = usage_limit.detect_usage_limit(SESSION, now=NOW)
    assert found.kind == "session"
    # 8:30am PDT already passed at 9:05, so the next one.
    assert found.resets_at == datetime(2026, 9, 26, 15, 30, tzinfo=timezone.utc)


def test_monthly_spend_reads_the_weekly_reset():
    found = usage_limit.detect_usage_limit(SPEND, now=NOW)
    assert found.kind == "monthly spend"
    assert found.resets_at == datetime(2026, 9, 25, 20, 0, tzinfo=timezone.utc)


def test_legacy_epoch_and_relative_forms():
    legacy = usage_limit.detect_usage_limit("Claude AI usage limit reached|1790452800", now=NOW)
    assert legacy.resets_at == datetime.fromtimestamp(1790452800, tz=timezone.utc)
    rel = usage_limit.detect_usage_limit("5-hour limit reached · resets in 2h 30m", now=NOW)
    assert rel.kind == "5-hour" and rel.resets_at == NOW + timedelta(hours=2, minutes=30)


def test_unparseable_reset_backs_off_and_caps():
    found = usage_limit.detect_usage_limit("You've hit your usage limit", now=NOW)
    assert found is not None and found.resets_at is None
    assert found.resume_at(hit_count=1, now=NOW) == NOW + timedelta(minutes=30)
    assert found.resume_at(hit_count=2, now=NOW) == NOW + timedelta(minutes=60)
    assert found.resume_at(hit_count=9, now=NOW) == NOW + timedelta(hours=3)


def test_known_reset_resumes_a_couple_of_minutes_after_it():
    found = usage_limit.detect_usage_limit(WEEKLY, now=NOW)
    assert found.resume_at(now=NOW) == datetime(2026, 9, 25, 20, 2, tzinfo=timezone.utc)


@pytest.mark.parametrize("text", [
    "", "The API rate limit is 60/min, we should add a cache", "increase the limit to 5",
    "Error: 404 model not found", "Failed to authenticate: OAuth session expired",
])
def test_other_errors_are_not_a_usage_limit(text):
    assert usage_limit.detect_usage_limit(text, now=NOW) is None


def test_session_record_gives_the_exact_reset(tmp_path):
    record = {
        "type": "assistant", "isApiErrorMessage": True, "error": "rate_limit",
        "quotaLimits": {"status": "rejected", "resetsAt": 1790091000, "rateLimitType": "five_hour"},
        "message": {"role": "assistant", "content": [{"type": "text", "text": SESSION}]},
    }
    path = tmp_path / "session.jsonl"
    path.write_text(json.dumps({"type": "user", "message": {"content": "go"}}) + "\n"
                    + json.dumps(record) + "\n")
    found = usage_limit.limit_from_session_file(path)
    assert found.kind == "session"
    assert found.resets_at == datetime.fromtimestamp(1790091000, tz=timezone.utc)

    ordinary = tmp_path / "ok.jsonl"
    ordinary.write_text(json.dumps({"type": "assistant", "message": {"content": [
        {"type": "text", "text": "done"}]}}) + "\n")
    assert usage_limit.limit_from_session_file(ordinary) is None


# --- the lane-wide note --------------------------------------------------------------------------

def test_note_is_active_until_the_reset_and_survives_a_restart(tmp_path):
    path = tmp_path / "state_usage_limit.json"
    usage_limit.configure_persistence(str(path))
    soon = datetime.now(timezone.utc) + timedelta(hours=1)
    usage_limit.record(usage_limit.UsageLimit(message=WEEKLY, kind="weekly", resets_at=soon))
    assert usage_limit.active_limit() is not None

    # A restarted lane reads it back.
    usage_limit.reset_for_tests()
    assert usage_limit.active_limit() is None
    usage_limit.configure_persistence(str(path))
    assert usage_limit.active_limit().kind == "weekly"

    # After the reset it is no longer in force; clear() lifts it early.
    assert usage_limit.active_limit(now=soon + timedelta(minutes=5)) is None
    usage_limit.clear("test")
    assert usage_limit.active_limit() is None and not path.exists()


def test_seen_since_only_reports_limits_from_this_run():
    started = time.time()
    assert usage_limit.seen_since(started) is None
    usage_limit.record(usage_limit.UsageLimit(message=WEEKLY))
    assert usage_limit.seen_since(started) is not None
    assert usage_limit.seen_since(time.time() + 10) is None


# --- the provider --------------------------------------------------------------------------------

