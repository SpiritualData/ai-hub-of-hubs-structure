"""Understand next focus with judgement: ESOI's order is kept, the interruption is weighed one candidate at a time, and a model is asked only for a tie."""
import pytest

from hubofhubs.consciousness.judgment_calls.next_focus.judging import RulesThenJudgement
from hubofhubs.consciousness.judgment_calls.next_question.choosing import WorthLessTheInterruption

ARM = RulesThenJudgement(WorthLessTheInterruption())
NOW = "2026-01-15T09:00:00+00:00"


def solution(name, *milestones, answer=None, **more):
    held = {"held": {"text": answer, "by_owner": True, "certainty": 1.0, "at": "2026-01-14"}} if answer else {}
    return {"solution_id": name, "name": name.title(), "inputs": [{"name": "how", "question": f"How will you {name}?", "leads": True, **held}], "has_metric": True, "has_last_milestone": True, "carried_out": True,
            "milestones": [{"key": m, "sentence": m, "measured": True} for m in milestones], **more}


def situation(*intents, **more):
    return {"now": NOW, "intents": [{"intent_id": f"i{n}", "name": f"Intent {n}", **i} for n, i in enumerate(intents)], **more}


ONE = situation({"solutions": [solution("prune"), solution("water", "tomatoes")]})


def ids(got):
    return [c.candidate_id for c in got["found"].candidates]


def test_what_the_next_priority_needs_asks_first_and_says_why():
    got = ARM.focus(ONE)
    assert got["candidate"].solution_id == "water" and got["why"] == ["serves_next", "unanswered", "unblocks"] and ids(got) == ["use:i0:water", "use:i0:prune"]


def test_one_that_rests_lets_the_next_in_order_ask_and_the_order_stays():
    history = ARM.learned({}, "use:i0:water", "answer", "skipped", "2026-01-13T09:00:00+00:00")
    got = ARM.focus(ONE, history, NOW)
    assert got["candidate"].solution_id == "prune" and ids(got)[0] == "use:i0:water"


def test_an_answer_today_quiets_everything_unless_the_person_asks():
    history = ARM.learned({}, "x", "answer", "answered", NOW)
    assert (ARM.focus(ONE, history, NOW)["candidate"], ARM.focus(ONE, history, NOW)["quiet"]) == (None, "answered_today")
    assert ARM.focus(ONE, history, NOW, invited=True)["candidate"].solution_id == "water"


def test_a_gap_waits_while_work_is_due_and_passing_gaps_over_never_quiets_the_questions():
    held = situation({"solutions": [solution("water", "tomatoes", answer="at dawn", has_metric=False), solution("prune")]}, work_due=True)
    assert ARM.focus(held)["candidate"].solution_id == "prune"
    held["work_due"] = False
    assert ARM.focus(held)["candidate"].lack == "metric"
    history = {}
    for day in range(1, 7):
        history = ARM.learned(history, f"g{day}", "specify", "skipped", f"2025-11-{day:02d}T09:00:00+00:00")
    assert ARM.focus(held, history, NOW)["candidate"].kind == "answer"


def test_what_was_put_aside_for_good_is_not_asked_even_of_a_person_who_asks_for_more():
    assert ARM.focus({**ONE, "set_aside": ["use:i0:water"]}, invited=True)["candidate"].solution_id == "prune"


def test_nothing_held_and_nothing_worth_it_are_told_apart():
    assert ARM.focus({"now": NOW})["quiet"] == "nothing_open"
    assert ARM.focus(situation({"solutions": [solution("water", "tomatoes", answer="at dawn", has_metric=False)]}, work_due=True))["quiet"] == "not_worth_it"


TIE = situation({"solutions": [solution("compost"), solution("prune"), solution("water", "tomatoes", answer="at dawn")]})


def test_a_model_is_asked_only_for_a_tie_and_sees_the_names():
    seen = []

    def ask(reply):
        return lambda prompt: seen.append(prompt) or reply
    got = ARM.focus(TIE, ask=ask('{"number": 2}'))
    assert got["candidate"].solution_id == "prune" and ids(got) == ["use:i0:prune", "use:i0:compost"]
    assert "tomatoes" in seen[0] and "2. Prune (Intent 0): answer: How will you prune?" in seen[0]
    ARM.focus(ONE, ask=lambda prompt: pytest.fail("no tie, no call"))
    assert ARM.focus(TIE)["candidate"].solution_id == "compost"


@pytest.mark.parametrize("reply", ['{"number": 0}', '{"number": 9}', '{"number": true}', "no idea", ""])
def test_a_reply_that_settles_nothing_leaves_esois_order(reply):
    assert ARM.focus(TIE, ask=lambda prompt: reply)["candidate"].solution_id == "compost"


def test_it_runs_by_its_id():
    import hubofhubs
    assert hubofhubs.run("understand-next-focus", {"situation": ONE, "now": NOW})["candidate"].solution_id == "water"
