"""The counted part of the standing instructions metric: size scoring, log-like lines, addresses and the em dash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.intelligence.proactivity import instructions_lint as il  # noqa: E402


def test_size_scores_full_at_budget_and_zero_at_cap():
    assert il.size_score("x" * 4000) == 1.0
    assert il.size_score("x" * 8000) == 0.0
    assert il.size_score("x" * 6000) == 0.5


def test_log_like_lines_and_addresses_and_em_dash():
    text = "Purpose: do the work.\n- 2026-11-24: deployed a page.\nSee https://example.org/a for the list.\nA menu item was added.\n"
    assert len(il.log_like_lines(text)) == 2
    assert il.addresses(text) == ["https://example.org/a"]
    assert il.lint("a \u2014 b")["em_dash"] is True
    assert il.lint("plain")["em_dash"] is False


def test_a_line_that_forbids_state_notes_is_not_one():
    assert il.log_like_lines("No menu items, link lists or deploy notes.\nNever add a footer link here.") == []
    assert len(il.log_like_lines("Added a menu item; no footer link yet.")) == 1


def test_quoted_characters_count_what_sits_inside_quotation_marks():
    assert il.quoted_characters('He said "do the work" and \u201cnever skip\u201d it.') == 21
    assert il.lint("plain")["quoted_characters"] == 0

