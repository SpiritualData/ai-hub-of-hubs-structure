"""Ask the question that matters most: one question or none, what makes it worth asking, and what a person's skips teach."""
import pytest

from hubofhubs.consciousness.judgment_calls.next_question.choosing import MostImportantAlways, WorthLessTheInterruption

DAY = "2026-01-{:02d}T09:00:00+00:00"
ARM = WorthLessTheInterruption()


def q(name, certainty=None, **more):
    return {"id": name, "kind": more.pop("kind", "answer"), "certainty": certainty, **more}


def test_the_open_question_with_most_waiting_on_it_comes_first_and_says_why():
    got = ARM.choose([q("a"), q("b", unblocks=["x", "y"]), q("c", 0.9)], {}, DAY.format(5))
    assert got["question"] == "b" and got["why"] == ["unanswered", "unblocks"] and got["others"] == ["a", "c"]


def test_the_persons_own_order_and_a_milestone_weigh_in():
    assert ARM.choose([q("low", rank=6), q("high", rank=0)], {}, DAY.format(5))["question"] == "high"
    assert ARM.choose([q("a"), q("b", moves_milestone=True)], {}, DAY.format(5))["question"] == "b"


def test_a_settled_answer_is_left_alone_until_it_is_old_or_what_it_stood_on_changed():
    assert ARM.choose([q("a", 1.0)], {}, DAY.format(5))["quiet"] == "not_worth_it"
    assert ARM.choose([q("a", 0.75, changed_since=True, unblocks=["x"])], {}, DAY.format(5))["why"] == ["changed", "unblocks"]
    assert ARM.choose([q("a", 1.0, age_days=200, unblocks=["x"])], {}, DAY.format(5))["why"] == ["old", "unblocks"]


def test_one_question_a_day_unless_the_person_asks_for_another():
    after = ARM.learned({}, "a", "answer", "answered", DAY.format(5))
    assert ARM.choose([q("b")], after, DAY.format(5))["quiet"] == "answered_today"
    assert ARM.choose([q("b")], after, DAY.format(5), invited=True)["question"] == "b" and ARM.choose([q("b")], after, DAY.format(6))["question"] == "b"


def test_a_skipped_question_rests_longer_each_time_and_two_skips_in_a_week_make_it_quiet():
    once = ARM.learned({}, "a", "answer", "skipped", DAY.format(5))
    assert ARM.choose([q("a"), q("b")], once, DAY.format(5))["quiet"] == "resting"
    assert ARM.choose([q("a"), q("b", kind="other")], once, DAY.format(7))["question"] == "b"
    assert ARM.choose([q("a", unblocks=["x"])], once, DAY.format(9))["question"] == "a"
    twice = ARM.learned(once, "a", "answer", "skipped", DAY.format(9))
    assert not ARM.choose([q("a", unblocks=["x"])], twice, DAY.format(14))["question"]
    got = ARM.choose([q("c", unblocks=["x"])], twice, DAY.format(11))
    assert got["quiet"] == "resting" and got["next_at"].startswith("2026-01-12") and ARM.choose([q("c", unblocks=["x"])], twice, DAY.format(12))["question"] == "c"


def test_a_kind_this_person_never_answers_stops_being_asked():
    history = {}
    for day in range(1, 8):
        history = ARM.learned(history, f"s{day}", "check", "skipped", DAY.format(day))
    later = "2026-03-01T09:00:00+00:00"
    assert ARM.choose([q("new", kind="check")], history, later)["quiet"] == "not_worth_it" and ARM.choose([q("new", kind="answer")], history, later)["question"] == "new"


def test_the_same_question_on_screen_all_day_is_one_showing_and_an_unknown_outcome_is_refused():
    history = ARM.learned(ARM.learned({}, "a", "answer", "shown", DAY.format(5)), "a", "answer", "shown", DAY.format(5))
    assert history["questions"]["a"]["shown"] == 1
    with pytest.raises(ValueError):
        ARM.learned({}, "a", "answer", "liked", DAY.format(5))


def test_nothing_open_is_quiet_for_every_arm():
    assert ARM.choose([], {}, DAY.format(5))["quiet"] == MostImportantAlways().choose([], {}, DAY.format(5))["quiet"] == "nothing_open"


def test_consciousness_leaves_out_what_the_person_settled_once():
    from hubofhubs.consciousness.flow import ConsciousnessComposition

    class Representative:
        def represent(self, representative="", person="", **rest):
            return {"preferences": {"standing_answers": ["a"]}}
    whole = ConsciousnessComposition(Representative(), None, None, None, None, None, questions=ARM)
    assert whole.next_question([q("a", unblocks=["x"]), q("b")], "p", now=DAY.format(5))["question"] == "b"
