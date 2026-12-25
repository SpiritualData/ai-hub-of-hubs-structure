"""The line on logged days counts each recent day once and says the gap."""
from datetime import date

from hubofhubs.api import logged_days_line

TODAY = date(2026, 12, 24)


def test_days_are_counted_once_and_the_gap_is_said():
    line = logged_days_line(["2026-12-21", "2026-12-19", "2026-12-19", "2026-12-17", "2026-12-30", "", "not a day"], TODAY)
    assert "logged on 2 of them (Sat 19 Dec, Mon 21 Dec)" in line and "3 days ago, nothing logged since" in line and "Fri 18 Dec to Thu 24 Dec" in line


def test_no_recent_day_and_no_day_at_all():
    assert "on none of them" in logged_days_line(["2026-12-01"], TODAY)
    assert logged_days_line([], TODAY) == ""

