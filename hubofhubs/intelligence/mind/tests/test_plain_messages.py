"""A message that needs no look at somebody's whole life: a word of thanks, a plain order, a plain question."""
from threading import Event
from time import monotonic

from hubofhubs.intelligence.mind.one_worker import Reader, one_worker_parts
from hubofhubs.intelligence.mind.one_worker.check import HOW_IT_STANDS, OF_A_PLAIN_ONE, OVERLOOKED
from hubofhubs.intelligence.mind.one_worker.check import about_the_whole as asked_of_the_whole
from hubofhubs.intelligence.mind.one_worker.situations import situations
from hubofhubs.intelligence.mind.request_flow import Limits, respond_to_request
from hubofhubs.intelligence.mind.request_record import Asked, Finding, RequestRecord
from hubofhubs.intelligence.mind.tests.test_one_worker import Model, Shop, calls, run, says, shown
from hubofhubs.body.hands.system_operations.words import Operation, Passage, Receipt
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


def test_a_question_how_things_stand_gets_its_own_short_brief_and_is_asked_what_it_passes_over():
    model = Model(calls(("find_list", {})), says("You are on course: 3 of 5 are done."))
    model.holds = '["how_it_stands"]'
    run("How is it going?", model, reader=Reader(whole_life=True))
    assert "how things of theirs stand" in shown(model, 0) and "Go through today, tomorrow" not in shown(model, 0)
    assert set(asked_of_the_whole("On course.", brief=True, plain=True, situations=(HOW_IT_STANDS,))) == {*OF_A_PLAIN_ONE, OVERLOOKED}


def test_a_plain_orders_reply_comes_with_the_change_or_is_its_receipt_and_is_written_when_the_change_failed_or_more_was_said():
    def model(**more):
        found = Model(calls(("add_item", {"title": "Oil", "their_words": "add oil", "else_said": "", "told_when_done": "Oil is on it now. The shop closes at 6.", **more})), says("I could not add it."))
        found.holds = "[plain_order]"
        return found
    done, shop = run("Please add oil, I am not going today", model(), reader=Reader(whole_life=True))
    assert done.text == "Oil is on it now. The shop closes at 6." and "told_when_done" not in str(shop.calls)
    failed, _ = run("Please add oil", model(), shop=Shop(add_item=Receipt("add_item", "failed", "adds", why="The list is closed.")), reader=Reader(whole_life=True))
    more, _ = run("Please add oil, and is it Monday?", model(else_said="is it Monday?", told_when_done=""), reader=Reader(whole_life=True))
    none, _ = run("Please add oil", model(told_when_done=""), reader=Reader(whole_life=True))
    assert none.text == "Oil is on your list."
    assert failed.text == more.text == "I could not add it."


def test_only_a_plain_order_asks_its_tools_for_a_word_beside_the_receipt():
    for holds, asked in (('["plain_order"]', True), ('["body"]', False)):
        model = Model(says("Yes."))
        model.holds = holds
        run("add oil", model, reader=Reader(whole_life=True))
        tools = [t for t in model.tools[0] if t.name == "add_item"]
        assert ("Empty as a rule" in tools[0].schema["properties"]["told_when_done"]["description"]) is asked


def test_the_kind_of_a_message_is_read_from_the_talk_alone_and_what_it_holds_of_their_life_with_what_is_known():
    model = Model(says("There are 3."))
    run("How many?", model, reader=Reader(whole_life=True), conversation=({"by": "p1", "text": "I keep a list"},))
    kind, life = sorted(model.situated, key=lambda prompt: "<known>" in prompt)
    assert len(model.situated) == 2 and "<known>" not in kind and "I keep a list" in kind and "<known>" in life


def test_a_message_whose_kind_is_found_does_not_wait_for_what_it_holds_of_their_life():
    slow, record = Event(), RequestRecord(Asked("How many?", person="p1", now="2026-12-26 10:00"))

    def ask(prompt):
        if "<known>" in prompt:
            slow.wait(5)
        return '["plain_question"]'
    began = monotonic()
    found, _ = situations(record, ask, "one_worker_whole_life", "one_worker_instead")
    waited = monotonic() - began
    slow.set()
    assert found == ("plain_question",) and waited < 2


def test_the_worker_looks_things_up_while_what_the_message_holds_of_their_life_is_read_and_gets_its_brief_with_the_results():
    model = Model(says("Rest today."), says("Nothing."))      # the second answer is the second reader's
    model.holds, model.looks = '["body"]', calls(("find_list", {}))
    response, shop = run("My knee hurts", model, reader=Reader(whole_life=True))
    assert response.text == "Rest today." and [name for name, _ in shop.calls] == ["find_list"] and len(model.looked) == 1
    assert "Go through today, tomorrow" in str(model.given[0]) and "Go through today, tomorrow" not in model.looked[0]
    plain = Model(says("There are 3."))
    plain.holds = '["plain_question"]'
    run("How many?", plain, reader=Reader(whole_life=True))
    assert plain.looked == []


def test_a_change_waits_until_the_worker_has_its_brief():
    model = Model(says("Shall I add oil?"), says("Nothing."))
    model.holds, model.looks = '["body"]', calls(("add_item", {"title": "Oil", "their_words": "add oil"}))
    _, shop = run("My knee hurts, add oil", model, reader=Reader(whole_life=True))
    assert model.looked and shop.calls == []


def test_the_kind_of_a_message_can_be_asked_before_the_rest_of_the_request_is_there_and_is_asked_once():
    model = Model()
    model.holds = '["plain_question"]'
    parts = one_worker_parts(model.turn, model.ask, Reader(whole_life=True))
    asked = Asked("How many?", person="p1", now="2026-12-26 10:00")
    parts.expects(asked)
    model.turns = [says("There are 3.")]
    assert respond_to_request(asked, Shop(), parts).text == "There are 3."
    assert sum("<known>" not in prompt for prompt in model.situated) == 1
    silent = Model()
    one_worker_parts(silent.turn, silent.ask).expects(asked)
    assert silent.situated == []


def test_a_question_about_the_app_reads_its_documentation_with_no_model_call_for_that():
    class WithDocumentation(Shop):
        def offered(self, request="", person="", subject=""):
            return (*super().offered(), Operation("read_help", "How the list works.", inputs={"type": "object", "properties": {"question": {"type": "string"}}, "required": ["question"]}, explains_itself=True))

    model, shop = Model(says("A list is seen by you alone.")), WithDocumentation(read_help=Receipt("read_help", "done", passages=(Passage("A list is private.", open_to_all=True),)))
    model.holds = '["about_the_app"]'
    response, _ = run("Who sees it?", model, shop=shop, reader=Reader(whole_life=True), conversation=({"by": "p1", "text": "I made a list"}, {"by": "assistant", "text": "Good."}))
    assert response.text == "A list is seen by you alone." and shop.calls == [("read_help", {"question": "I made a list Who sees it?"})]
    assert len(model.given) == 1 and "A list is private." in shown(model) and "They ask about this app" in shown(model)


def test_the_reason_beside_a_plain_order_needs_no_reply_and_a_question_beside_it_does():
    def model(else_said):
        found = Model(calls(("add_item", {"title": "Oil", "their_words": "add oil", "else_said": else_said, "told_when_done": ""})), says("It is Monday."))
        found.holds = '["plain_order"]'
        return found

    reason, asked = model(""), model("is it Monday?")
    done, _ = run("We ran out last week when my sister came, add oil", reason, reader=Reader(whole_life=True))
    answered, _ = run("Add oil, is it Monday?", asked, reader=Reader(whole_life=True))
    assert len(reason.given) == 1 and "Oil" in done.text and answered.text == "It is Monday."


def test_what_a_second_reader_adds_to_a_right_reply_is_put_in_without_writing_it_again_and_stays_out_when_it_does_not_hold():
    from hubofhubs.intelligence.mind.one_worker.check import read_as_they_would, swaps_in
    from hubofhubs.intelligence.mind.request_flow import Decision, Parts, write_reply
    answer = "OUT: Run on Sunday.\nIN: Run on Sunday at 9, before the rain.\nOUT: Good luck.\nIN:"
    assert swaps_in(answer, "Run on Sunday. Good luck.") == (("Run on Sunday.", "Run on Sunday at 9, before the rain."), ("Good luck.", ""))
    assert swaps_in(answer, "Run on Monday.") == () and swaps_in("Say who waits.", "Run on Sunday.") == ()

    def reply(holds):
        written = []

        def check(record, text):
            return read_as_they_would("", text, lambda prompt: answer) if not record.versions else [] if holds else [Finding("truth", "No rain is known of.")]
        parts = Parts(lambda record, operations: Decision(), lambda record: written.append(1) or "Run on Sunday. Good luck.", check, lambda *given: ())
        return write_reply(RequestRecord(Asked("When?")), parts, Limits()).reply(), written
    good, once = reply(True)
    assert good.text == "Run on Sunday at 9, before the rain." and not good.findings and len(once) == 1
    kept, once = reply(False)
    assert kept.text == "Run on Sunday. Good luck." and not kept.findings and len(once) == 1


def test_a_reply_written_with_several_proposals_is_the_reply_and_whoever_waited_long_gets_no_second_reader(monkeypatch):
    from hubofhubs.intelligence.mind.one_worker import parts
    from hubofhubs.intelligence.mind.one_worker.tools import tool_of
    read = Operation("read_day", "Reads a day.")
    assert "told_when_done" in tool_of(Operation("add", "Adds.", effect="adds"), whole_life=True).schema["required"] and "told_when_done" not in tool_of(read, whole_life=True).schema["properties"]
    asked = []
    for limit in (99.0, 0.0):
        monkeypatch.setattr(parts, "TIME_FOR_A_SECOND_READER", limit)
        model = Model(says("Rest today."), says("Nothing."), says("Rest today."))
        run("Plan my day", model, reader=Reader(whole_life=True))
        asked.append(len(model.given))
    assert asked[0] == asked[1] + 1
