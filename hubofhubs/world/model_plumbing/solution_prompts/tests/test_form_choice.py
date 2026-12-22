"""The form of a prompt is chosen on paired evidence: noise never decides it, and the recorded lesson claims no more than was shown."""
import pytest

from hubofhubs.world.model_plumbing.solution_prompts.form_choice import COMPACT, STANDARD, chance_of, choose_form, form_rows


def arm(scores, tokens):
    return {"per_case": {f"c{n}": s for n, s in enumerate(scores)}, "tokens": tokens}


def test_one_case_run_of_difference_decides_nothing():
    standard, compact = arm([1.0] * 15 + [1.0], 870), arm([1.0] * 15 + [2 / 3], 480)
    assert chance_of([0.0] * 15 + [1 / 3]) == 1.0
    assert choose_form(standard, compact, tokens_matter=True) == COMPACT and choose_form(standard, compact, tokens_matter=False) == STANDARD
    why = form_rows("s", standard, compact, False, "16 cases", "2026-12-21", "s")[1]["claim"]
    assert "No difference" in why and "not because its context was shown to help" in why


def test_a_difference_chance_does_not_explain_wins_whatever_the_tokens():
    good, poor = [1.0] * 12, [1.0] * 4 + [0.0] * 8
    assert choose_form(arm(good, 900), arm(poor, 200), tokens_matter=True) == STANDARD
    assert choose_form(arm(poor, 900), arm(good, 200), tokens_matter=False) == COMPACT


def test_compact_is_never_taken_for_tokens_it_does_not_save_and_the_cases_must_be_the_same():
    same = [1.0, 0.0, 1.0]
    assert choose_form(arm(same, 100), arm(same, 100), tokens_matter=True) == STANDARD
    assert choose_form(arm(same, 100), arm(same, 76), tokens_matter=True) == STANDARD      # a small saving does not buy out the default context
    assert choose_form(arm(same, 100), arm(same, 75), tokens_matter=True) == COMPACT
    with pytest.raises(ValueError):
        choose_form(arm(same, 100), arm(same[:2], 90), tokens_matter=True)
