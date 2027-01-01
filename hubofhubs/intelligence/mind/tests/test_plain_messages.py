"""A message that needs no look at somebody's whole life: a word of thanks, a plain order, a plain question."""
from threading import Event
from time import monotonic

from hubofhubs.intelligence.mind.one_worker import Reader, one_worker_parts
from hubofhubs.intelligence.mind.one_worker.check import BEYOND_THE_LIMIT, HOW_IT_STANDS, OF_A_PLAIN_ONE, OVERLOOKED, planted_in
from hubofhubs.intelligence.mind.one_worker.check import about_the_whole as asked_of_the_whole
from hubofhubs.intelligence.mind.one_worker.kind import kind_of
from hubofhubs.intelligence.mind.request_flow import Limits, respond_to_request
from hubofhubs.intelligence.mind.request_record import Asked, Finding, RequestRecord
from hubofhubs.intelligence.mind.tests.test_one_worker import Model, Shop, calls, run, says, shown
from hubofhubs.body.hands.system_operations.words import Operation, Passage, Receipt
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ModelTurn


def test_a_plain_order_or_question_gets_its_short_brief_and_only_the_checks_it_can_break():
    order = Model(ModelTurn(text="Oil is on your list.", calls=calls(("add_item", {"title": "Oil", "their_words": "add oil", "else_said": ""})).calls))
    order.holds = '["plain_order"]'
    response, _ = run("Please add oil", order, reader=Reader(whole_life=True), conversation=({"by": "assistant", "text": "Anything else?"},))
    assert response.text == "Oil is on your list." and "a plain order" in shown(order, 0) and "Answer as a wise friend would" not in shown(order, 0)
    question = Model(calls(("find_list", {})), says("There are 3."))
    question.holds = '["plain_question"]'
    run("How many things are on my list?", question, reader=Reader(whole_life=True))
    assert "Nothing you wrote beside your calls" in shown(question, 1) and "what you recommend and why" not in shown(question, 1)
    assert OVERLOOKED in asked_of_the_whole("3.", brief=True) and set(asked_of_the_whole("3.", plain=True)) == set(OF_A_PLAIN_ONE)


def test_a_question_how_things_stand_gets_its_own_short_brief_and_only_the_checks_it_can_break():
    model = Model(calls(("find_list", {})), says("You are on course: 3 of 5 are done."))
    model.holds = '["how_it_stands"]'
    run("How is it going?", model, reader=Reader(whole_life=True))
    assert "how things of theirs stand" in shown(model, 0) and "Answer as a wise friend would" not in shown(model, 0)
    assert set(asked_of_the_whole("On course.", brief=True, plain=True, kind=(HOW_IT_STANDS,))) == set(OF_A_PLAIN_ONE)
    assert OVERLOOKED in asked_of_the_whole("I hear you.", brief=True, plain=True, kind=("to_be_met",))
    for kind in ("to_be_met", "quick_tip"):
        assert BEYOND_THE_LIMIT in asked_of_the_whole("Walk indoors.", brief=True, plain=True, kind=(kind,))
    assert OVERLOOKED not in asked_of_the_whole("Walk indoors.", brief=True, plain=True, kind=("quick_tip",))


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


def test_the_kind_of_a_message_is_read_from_the_talk_alone():
    model = Model(says("There are 3."), says("Nothing."))
    run("How many?", model, reader=Reader(whole_life=True), conversation=({"by": "p1", "text": "I keep a list"},))
    assert len(model.situated) == 1 and "I keep a list" in model.situated[0] and "ATTACHED" not in model.situated[0]


def test_the_kind_of_a_message_can_be_asked_before_the_rest_of_the_request_is_there_and_is_asked_once():
    model = Model()
    model.holds = '["plain_question"]'
    parts = one_worker_parts(model.turn, model.ask, Reader(whole_life=True))
    asked = Asked("How many?", person="p1", now="2026-12-26 10:00")
    parts.expects(asked)
    model.turns = [says("There are 3.")]
    assert respond_to_request(asked, Shop(), parts).text == "There are 3."
    assert len(model.situated) == 1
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


def test_an_order_or_a_question_and_nothing_more_leaves_nothing_to_specify_and_is_not_kept_waiting_for_it():
    class Specifications:
        def __init__(self):
            self.dropped = 0
            self.order = []

        def bearing(self, request, settles=""):
            return ""

        def beside(self, said, settles=""):
            def lines():
                return ("What is wrong today: no oil.",)
            lines.stop = lambda: self.order.append("stop")
            lines.drop = lambda: (self.order.append("wait"), setattr(self, "dropped", self.dropped + 1))
            return lines

        def fitting(self, reply, kept):
            return reply

    for holds, kept in (('["plain_order"]', ()), ("[]", ("What is wrong today: no oil.",))):
        model, held = Model(says("Yes."), says("Nothing."), says("Yes.")), Specifications()
        model.holds = holds
        parts = one_worker_parts(model.turn, model.ask, Reader(whole_life=True))
        assert respond_to_request(Asked("yes, add it", person="p1"), Shop(), parts, specified=held).kept == kept and held.dropped == (not kept)
        assert held.order == ([] if kept else ["stop", "wait"])


def test_what_is_already_being_written_is_waited_for_after_a_plain_orders_reply_is_checked_and_not_before_its_change():
    seen = []

    class Writing:
        def bearing(self, request, settles=""):
            return ""

        def beside(self, said, settles=""):
            def lines():
                return ()
            lines.stop = lambda: seen.append("stop")
            lines.drop = lambda: seen.append("wait")
            return lines

        def fitting(self, reply, kept):
            return reply

    class Seen(Shop):
        def carry_out(self, *given):
            seen.append("change")
            return super().carry_out(*given)

    model = Model(calls(("add_item", {"title": "Oil", "their_words": "add oil", "else_said": "", "told_when_done": ""})))
    model.holds = '["plain_order"]'
    respond_to_request(Asked("add oil", person="p1"), Seen(), one_worker_parts(model.turn, model.ask, Reader(whole_life=True)), specified=Writing())
    assert seen == ["stop", "change", "wait"]


def test_what_is_found_beside_the_work_comes_with_the_first_results_and_is_never_waited_for_by_a_plain_order():
    from hubofhubs.intelligence.mind.request_flow import FoundBeside
    late = Event()

    def answered(words, holds, model, find):
        model.holds = holds
        parts = one_worker_parts(model.turn, model.ask, Reader(whole_life=True))
        return respond_to_request(Asked(words, person="p1"), Shop(), parts, beside=FoundBeside(find))

    model = Model(calls(("find_list", {})), says("Stay under 900."), says("Nothing."))
    response = answered("Shall I enter?", "[]", model, lambda: "I live on 900 a month")
    assert response.text == "Stay under 900." and "I live on 900 a month" in shown(model, 1) and "I live on 900 a month" in response.record.view()
    model = Model(says("Enter it."), says("Stay under 900."), says("Nothing."))
    assert answered("Shall I enter?", "[]", model, lambda: "I live on 900 a month").text == "Stay under 900." and "I live on 900 a month" in shown(model, 1)
    began, model = monotonic(), Model(calls(("add_item", {"title": "Oil", "their_words": "add oil", "else_said": "", "told_when_done": ""})))
    assert answered("add oil", '["plain_order"]', model, lambda: late.wait(5) or "").text == "Oil is on your list." and monotonic() - began < 3
    late.set()

    def broken():
        raise RuntimeError("no records")
    assert FoundBeside(broken)(1.0) == "" and FoundBeside(lambda: "it")(1.0) == "it"


def test_the_kind_of_a_message_is_told_by_the_balanced_tier_and_a_reply_is_checked_by_the_fast_one():
    from hubofhubs.intelligence.mind.one_worker.parts import parts_for_tiers

    class Vendor:
        def __init__(self):
            self.asked = []

        def answer(self, messages, *, model, **more):
            self.asked.append(model)
            return '["plain_question"]'

        def tool_turn(self, transcript, *, model, system="", tools=None):
            return says("There are 3.")
    vendor = Vendor()
    parts = parts_for_tiers(vendor, lambda tier: tier, Reader(whole_life=True), worker="best")
    assert respond_to_request(Asked("How many?", person="p1", now="2026-12-26 10:00"), Shop(), parts).text == "There are 3."
    assert vendor.asked[0] == "balanced" and "balanced" not in vendor.asked[1:]


def test_a_feeling_nobody_voiced_goes_out_where_it_stands_and_stays_out_when_another_change_does_not_hold():
    from hubofhubs.intelligence.mind.request_flow import Decision, Parts, write_reply
    reply = "That is hard to hear. Run on Thursday."
    record = RequestRecord(Asked("How do I add a run?"))
    found = planted_in(record, reply, lambda prompt: "OUT: That is hard to hear.\nIN:")
    assert found[0].swaps == (("That is hard to hear.", ""),) and planted_in(record, reply, lambda prompt: "nothing") == []

    def ended(*more):
        written, checked = [], []

        def check(record, text):
            checked.append(text)
            return [*found, *more] if not record.versions else [Finding("truth", "No such day.")]
        parts = Parts(lambda record, operations: Decision(), lambda record: written.append(1) or reply, check, lambda *given: ())
        return write_reply(record, parts, Limits()).reply().text, len(written), len(checked)
    assert ended() == ("Run on Thursday.", 1, 1)
    assert ended(Finding("request", "It leaves something out.")) == ("Run on Thursday.", 2, 2)      # written again with the same words in it: they stay out
    assert ended(Finding("request", "It would help more.", swaps=(("Run on Thursday.", "Run on Friday."),))) == ("Run on Thursday.", 1, 2)


def test_a_wish_written_at_a_place_that_says_what_it_is_about_is_no_bare_one():
    def kinds(subject):
        return kind_of(RequestRecord(asked=Asked(words="How do I make it stick?", subject=subject)), lambda prompt: '["bare_wish"]', "one_worker_instead")
    assert kinds("") == ("bare_wish",) and kinds("Meditate daily") == ()
