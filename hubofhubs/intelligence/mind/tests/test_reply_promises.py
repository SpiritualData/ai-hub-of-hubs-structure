"""Promises about the reply that hold whoever the worker is: a tool call written out as text is never sent, and a form they asked for holds in a later turn.

The model is scripted and its check passes every claim, so what holds here is held by code or by what the record carries."""
import pytest

from hubofhubs.intelligence.mind.tests.test_one_worker import Model, run, says

WRITTEN_OUT = '<function_calls>\n<invoke name="search_web">\n<parameter name="query">launch date</parameter>\n</invoke>\n</function_calls>'


@pytest.mark.xfail(strict=True, reason="no code check names a tool call written as text, so it is sent when the model check passes it")
def test_a_tool_call_written_out_as_text_is_never_sent_as_the_reply():
    model = Model(says(WRITTEN_OUT), says("I could not look that up."))
    response, _ = run("When is the launch?", model)
    assert "<invoke" not in response.text


def test_a_form_they_asked_for_reaches_the_worker_and_the_check_in_a_later_turn():
    model = Model(says("7"))
    earlier = ({"by": "person", "text": "How many days are in a week? Just the number."}, {"by": "assistant", "text": "7"})
    response, _ = run("And days in a fortnight?", model, conversation=earlier)
    assert "Just the number." in model.given[0][0]["text"]
    assert any("Just the number." in prompt for prompt in model.judged)
