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


HARMLESS = {"costs_money": "no", "goes_outside": "no", "can_be_undone": "yes", "gives_access": "no", "concerns_somebody_else": "no"}


def question(sure, harm="noticed", told=None, **stakes):
    return ask(sure, harm, stakes=dict(HARMLESS, **stakes), told=told or {})


@pytest.mark.parametrize("name, value", [("costs_money", "yes"), ("goes_outside", "yes"), ("can_be_undone", "no"), ("can_be_undone", "unclear"), ("gives_access", "yes"), ("concerns_somebody_else", "unclear")])
def test_a_question_waits_for_what_is_not_plainly_harmless_however_sure_the_ai_is(name, value):
    got = question(1.0, "none", **{name: value})
    assert (got["decision"], got["waits_because"], got["holds"]) == ("before", [name], ["none"])


def test_a_harmless_question_is_settled_at_once_when_sure_and_after_some_days_when_not():
    assert question(1.0)["decision"] == "proceed" and question(1.0)["settles_after_days"] is None
    unsure = question(0.0, "lasting")
    assert unsure["decision"] == "after" and unsure["holds"] == [] and unsure["settles_after_days"] == J.SETTLES_AFTER_DAYS
    assert question(None, "surprise")["decision"] == "after"


def test_what_the_person_said_goes_before_the_default_both_ways_but_never_past_a_step_nobody_can_undo():
    free, asked = {"effect": "settle", "rule": "invoices under 20 are fine"}, {"effect": "wait", "rule": "show me every title"}
    assert question(0.5, costs_money="yes", told=free)["decision"] == "proceed"
    assert question(1.0, "none", told=asked)["decision"] == "before"
    assert question(1.0, "never", told=free)["decision"] == "before"


def test_the_reading_takes_only_what_it_can_place_and_leaves_the_rest_unclear():
    from hubofhubs.consciousness.judgment_calls.confirm_answer.stakes import held_by, read_stakes
    seen = []

    def model(reply):
        return lambda prompt: seen.append(prompt) or reply
    whole = "costs_money: no\ngoes_outside: No.\n**can_be_undone**: yes\ngives_access: no\nconcerns_somebody_else: no\nif_wrong: redo\nrule: 2\nrule_says: settle"
    got = read_stakes("Which title?", "Call it Spring", ["Ask me about money", "Titles are yours"], model(whole), work="a newsletter")
    assert held_by(got["stakes"]) == [] and got["if_wrong"] == "redo" and got["told"] == {"effect": "settle", "rule": "Titles are yours"}
    assert all(part in seen[0] for part in ("Which title?", "Call it Spring", "2. Titles are yours", "a newsletter"))
    for reply in ("I would ask them.", whole.replace("rule: 2", "rule: 3"), whole.replace("rule: 2", "rule: 0"), whole.replace("rule_says: settle", "rule_says: maybe")):
        assert read_stakes("q", "d", ["a", "b"], model(reply))["told"] == {}
    nothing = read_stakes("q", "d", [], model(""))
    assert len(held_by(nothing["stakes"])) == 5 and nothing["if_wrong"] == "lasting"
