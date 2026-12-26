"""A message that needs no look at somebody's whole life: a word of thanks, a plain order, a plain question."""
from hubofhubs.intelligence.mind.one_worker import Reader
from hubofhubs.intelligence.mind.one_worker.check import OF_A_PLAIN_ONE, OVERLOOKED
from hubofhubs.intelligence.mind.one_worker.check import about_the_whole as asked_of_the_whole
from hubofhubs.intelligence.mind.tests.test_one_worker import Model, calls, run, says, shown
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ModelTurn


def test_a_plain_order_or_question_gets_its_short_brief_and_only_the_checks_it_can_break():
    order = Model(ModelTurn(text="Oil is on your list.", calls=calls(("add_item", {"title": "Oil", "their_words": "add oil", "else_said": ""})).calls))
    order.holds = '["plain_order"]'
    response, _ = run("Please add oil", order, reader=Reader(whole_life=True), conversation=({"by": "assistant", "text": "Anything else?"},))
    assert response.text == "Oil is on your list." and "a plain order" in shown(order, 0) and "Go through today, tomorrow" not in shown(order, 0)
    question = Model(calls(("find_list", {})), says("There are 3."))
    question.holds = '["plain_question"]'
    run("How many things are on my list?", question, reader=Reader(whole_life=True))
    assert "Nothing you wrote beside your calls" in shown(question, 1) and "what you recommend and why" not in shown(question, 1)
    assert OVERLOOKED in asked_of_the_whole("3.", brief=True) and set(asked_of_the_whole("3.", plain=True)) == set(OF_A_PLAIN_ONE)
