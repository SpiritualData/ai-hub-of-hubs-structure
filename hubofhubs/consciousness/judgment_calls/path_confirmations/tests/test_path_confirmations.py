"""Limit confirmations along a path: one batch, few batches, one question for the same question, and a record of each person that never reaches a step nobody can undo."""
from hubofhubs.consciousness.judgment_calls.path_confirmations.limiting import BatchedAndLearned


def item(name, harm="noticed", sure=0.0, topic="", value="x"):
    return {"id": name, "topic": topic or name, "question": topic or name, "answer": {"value": value, "sure": sure, "source": "inferred"}, "dependents": [{"id": "step-" + name, "harm": harm}]}


def test_the_costliest_few_are_asked_at_once_and_the_rest_waits_or_is_left_for_later():
    got = BatchedAndLearned().choose([item("a"), item("b"), item("c", "never"), item("d", "lasting"), item("e", "redo", 0.75)])
    assert [q["ids"] for q in got["ask"]] == [["d"], ["c"], ["a"]] and got["later"][0]["ids"] == ["b"] and got["proceed"] == ["e"]
    assert "b" not in got["holds"] and got["holds"]["c"] == ["step-c"]


def test_after_two_batches_only_what_is_hard_to_put_right_still_asks():
    got = BatchedAndLearned().choose([item("a"), item("c", "never")], interruptions=2)
    assert [q["ids"] for q in got["ask"]] == [["c"]] and got["later"][0]["ids"] == ["a"]


def test_an_answer_that_must_be_asked_and_does_not_fit_waits_and_never_goes_on():
    got = BatchedAndLearned().choose([item(n, "never") for n in "abcd"])
    assert len(got["ask"]) == 3 and got["waiting"] == ["d"] and got["holds"]["d"] == ["step-d"]


def test_the_same_question_with_the_same_answer_is_asked_once():
    got = BatchedAndLearned().choose([item("a", topic="pace"), item("b", topic="pace"), item("c", topic="pace", value="y")])
    assert [q["ids"] for q in got["ask"]] == [["a", "b"], ["c"]]


def test_a_person_who_keeps_the_answers_is_asked_less_and_one_who_changes_them_more():
    arm, kept, changed = BatchedAndLearned(), {}, {}
    for _ in range(4):
        kept, changed = arm.learned(kept, "a", True), arm.learned(changed, "s", False)
    assert arm.choose([item("a")])["ask"] and not arm.choose([item("a")], kept)["ask"]
    assert not arm.choose([item("s", sure=1.0)])["ask"] and arm.choose([item("s", sure=1.0)], changed)["ask"]
    assert arm.choose([item("a", "never")], kept)["ask"]


def test_consciousness_leaves_out_what_the_person_settled_once():
    from hubofhubs.consciousness.flow import ConsciousnessComposition

    class Representative:
        def represent(self, representative="", person="", **rest):
            return {"preferences": {"standing_answers": ["a"]}}
    whole = ConsciousnessComposition(Representative(), None, None, None, None, None, limits=BatchedAndLearned())
    got = whole.confirmations([item("a"), item("b"), item("c", "never", topic="a")], "p")
    assert {i for q in got["ask"] for i in q["ids"]} == {"b", "c"} and got["proceed"] == ["a"]
