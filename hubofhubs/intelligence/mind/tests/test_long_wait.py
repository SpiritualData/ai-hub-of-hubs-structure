"""Somebody who has waited a while is served with what is there: one more look only where the answer would be wrong without it, and no last reading that can change nothing."""
from hubofhubs.intelligence.mind.one_worker import Reader, conversation
from hubofhubs.intelligence.mind.request_flow import Limits
from hubofhubs.intelligence.mind.tests.test_one_worker import Model, calls, run, says
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text


def read_then_answer(reader):
    model = Model(calls(("read_notes", {})), says("The launch is on 3 May."))
    run("When is the launch?", model, reader=reader)
    return str(model.given[1])


def test_only_who_waits_and_has_waited_a_while_is_answered_without_another_look(monkeypatch):
    note = brief_text("one_worker_long_wait")
    assert note not in read_then_answer(Reader(waits=True))
    monkeypatch.setattr(conversation, "A_WHILE", -1.0)
    assert note in read_then_answer(Reader(waits=True)) and note not in read_then_answer(Reader())


def test_a_reply_written_again_goes_out_unread_after_a_long_wait():
    def judged(limits):
        model = Model(calls(("read_notes", {})), says("The launch is on 5 May, in the hall."), says("The launch is on 3 May."), fails=[(1,), (1,)])
        response, _ = run("When is the launch?", model, limits=limits)
        return response.text, len(model.judged)
    (text, short), (same, long) = judged(Limits(reads_over_for=-1.0)), judged(Limits())
    assert text == same == "The launch is on 3 May." and short < long
