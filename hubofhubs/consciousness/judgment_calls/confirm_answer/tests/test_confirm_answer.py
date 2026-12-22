"""Confirm or proceed on an AI answer: what is at stake decides, what the person said is never asked, and a stated number is corrected by what was measured."""
import pytest

from hubofhubs.consciousness.judgment_calls.confirm_answer import judging as J

TABLE = ((0.0, 40, 18), (0.75, 40, 33), (1.0, 20, 19))


def ask(sure, *harms, source="inferred", **more):
    return J.ExpectedLoss(TABLE).judge({"value": "x", "sure": sure, "source": source, **more}, [{"id": h, "harm": h} for h in harms])


def test_the_same_certainty_is_asked_about_only_where_a_mistake_costs_more_than_asking():
    assert ask(0.75, "redo")["decision"] == "proceed"
    assert ask(0.75, "noticed")["decision"] == "after"
    got = ask(0.75, "redo", "noticed", "lasting")
    assert got["decision"] == "before" and got["holds"] == ["lasting"]      # the other two go on


def test_a_step_nobody_can_undo_always_waits_and_a_stated_answer_never_does():
    assert ask(1.0, "never")["holds"] == ["never"] and ask(1.0, "never", chance_wrong=0.0)["holds"] == ["never"]
    assert ask(0.0, "never", source="stated")["decision"] == "proceed"


def test_a_stated_number_is_corrected_and_an_unstated_or_strange_one_is_not_taken_as_sure():
    assert J.chance_kept(0.0, TABLE) == pytest.approx(18 / 44) and J.chance_kept(1.0, TABLE) < 1.0
    assert J.chance_kept(0.5, TABLE) == 0.5                                  # nothing was measured there
    for strange in (None, "sure", True, float("nan")):
        assert J.chance_kept(strange, TABLE) == 0.5
    assert ask(None, "noticed")["decision"] == "before"


def test_a_step_that_does_not_say_what_a_mistake_does_is_not_taken_as_harmless():
    assert J.ExpectedLoss(TABLE).judge({"sure": 0.0}, [{"id": "s"}])["holds"] == ["s"]


def test_the_measured_table_ships_with_the_code():
    assert sum(row[1] for row in J.measured()) == 120
