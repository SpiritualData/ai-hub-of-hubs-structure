"""Promises about the reply that hold whoever the worker is: a tool call written out as text is never sent, and a form they asked for holds in a later turn.

The model is scripted and its check passes every claim, so what holds here is held by code or by what the record carries."""
from hubofhubs.intelligence.mind.tests.test_one_worker import Model, run, says

WRITTEN_OUT = '<function_calls>\n<invoke name="search_web">\n<parameter name="query">launch date</parameter>\n</invoke>\n</function_calls>'


def test_a_tool_call_written_out_as_text_is_never_sent_as_the_reply():
    model = Model(says(WRITTEN_OUT), says("I could not look that up."))
    response, _ = run("When is the launch?", model)
    assert response.text == "I could not look that up."


def test_a_call_written_as_text_twice_is_cut_and_what_it_said_beside_it_stays():
    response, _ = run("When is the launch?", Model(says(WRITTEN_OUT), says("The launch day is not in your notes. " + WRITTEN_OUT)))
    assert response.text == "The launch day is not in your notes."


def test_a_form_they_asked_for_reaches_the_worker_and_the_check_in_a_later_turn():
    model = Model(says("7"))
    earlier = ({"by": "person", "text": "How many days are in a week? Just the number."}, {"by": "assistant", "text": "7"})
    response, _ = run("And days in a fortnight?", model, conversation=earlier)
    assert "Just the number." in model.given[0][0]["text"]
    assert any("Just the number." in prompt for prompt in model.judged)
