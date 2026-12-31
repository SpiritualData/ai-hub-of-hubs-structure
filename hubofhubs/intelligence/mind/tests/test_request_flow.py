"""The flow of one request: what is asked is carried out once, only when asked for, and the reply says what became of it."""
import contextvars

from dataclasses import replace

from hubofhubs.api import Asked, Finding, Operation, Passage, Receipt
from hubofhubs.intelligence.mind.request_flow import OUT_OF_ROUNDS, STOPPED_BY_PERSON, Decision, Limits, Parts, QuietHost, Step, respond_to_request, what_receipts_say
from hubofhubs.intelligence.mind.request_record import RequestRecord

OPERATIONS = (
    Operation("read_plan", "The plan is read."),
    Operation("read_notes", "The notes are read."),
    Operation("find_list", "A list is found by its name.", finds=True),
    Operation("add_item", "The item is on the list.", inputs={"required": ["title"]}, effect="adds"),
    Operation("remove_item", "The item is off the list.", effect="removes"),
    Operation("send_mail", "The mail is sent.", effect="sends", open=False, closed_because="no mail account is connected"),
)


class Shop:
    """A connected system that remembers its calls and answers from ``answers``."""

    def __init__(self, **answers):
        self.answers, self.calls = answers, []

    def offered(self, request="", person="", subject=""):
        return OPERATIONS

    def carry_out(self, name, inputs, person="", subject=""):
        self.calls.append((name, dict(inputs)))
        answer = self.answers.get(name)
        if isinstance(answer, Exception):
            raise answer
        return answer or (Receipt(name, "done", "adds", said=f"{inputs.get('title')} is on your list.") if name == "add_item" else Receipt(name, "done", passages=(Passage(f"from {name}"),)))


def run(words, decisions, shop=None, written=("the reply",), findings=(), host=None, limits=Limits(), not_asked_for=None, **asked):
    """Answer ``words`` with scripted parts. Returns the response, the system and how often the writer was called."""
    shop, decisions, written, wrote = shop or Shop(), list(decisions), list(written), []
    found = list(findings)

    def write(record):
        wrote.append(record.view())
        return written[min(len(wrote), len(written)) - 1]
    parts = Parts(lambda record, operations: decisions.pop(0) if decisions else Decision(), write, lambda record, text: found.pop(0) if found else (),
                  not_asked_for or (lambda said, changes, standards: [""] * len(changes)))
    return respond_to_request(Asked(words, person="p1", **asked), shop, parts, limits, host or QuietHost()), shop, wrote


ADD = Step("add_item", {"title": "Oil"}, "add oil")


def test_a_settled_change_is_told_by_its_receipt_and_costs_no_writing():
    response, shop, wrote = run("Please add oil!", [Decision((ADD,), settled=True)])
    assert response.text == "Oil is on your list." and shop.calls == [("add_item", {"title": "Oil"})] and wrote == []


def test_a_change_made_after_something_was_read_is_answered_and_not_only_reported():
    response, _, wrote = run("Add up the notes and add oil", [Decision((Step("read_notes"),)), Decision((ADD,), settled=True)])
    assert response.text == "the reply" and len(wrote) == 1
    response, _, wrote = run("Please add oil to the shop list", [Decision((Step("find_list"),)), Decision((ADD,), settled=True)])
    assert response.text == "Oil is on your list." and wrote == []


def test_a_change_nobody_asked_for_is_not_made_and_the_writer_knows():
    response, shop, wrote = run("What is on my list?", [Decision((ADD,), settled=True)])
    assert shop.calls == [] and "the words given for this change are not theirs" in wrote[0]


def test_words_that_are_theirs_and_do_not_ask_for_it_change_nothing():
    judged = []

    def forbids(said, changes, standards):
        judged.append((said, [step.operation for _, step in changes]))
        return ["they said not to"]
    decisions = [Decision((Step("read_notes"),)), Decision((ADD, Step("add_item", {"title": "Wax"}, "please add wax")))]
    response, shop, wrote = run("Do not add oil", decisions, not_asked_for=forbids)
    assert [name for name, _ in shop.calls] == ["read_notes"] and "they said not to" in wrote[0]
    assert judged == [("THE PERSON'S WORDS\nDo not add oil", ["add_item"])]      # only what was said, and only the change that words of theirs were given for


def test_a_text_in_their_own_words_is_not_held_to_a_standard_where_the_system_lets_it_stand():
    seen = []

    def judge(said, changes, standards):
        seen.append(standards)
        return [""] * len(changes)
    Shop.standards = lambda self, name, inputs: [{"input": "title", "text": inputs["title"], "standard": "short", "their_words_stand": True}]
    try:
        run("Please add oil!", [Decision((ADD,))], not_asked_for=judge)
        run("Please add oil!", [Decision((Step("add_item", {"title": "Lamp oil"}, "add oil"),))], not_asked_for=judge)
    finally:
        del Shop.standards
    assert seen[0] == [[]] and len(seen[1][0]) == 1


def test_what_somebody_else_said_does_not_ask_for_a_change():
    said = ({"by": "p2", "text": "add oil"},)
    assert run("What do you think?", [Decision((ADD,))], conversation=said)[1].calls == []
    assert run("Yes, do that", [Decision((ADD,))], conversation=({"by": "p1", "text": "maybe add oil"},))[1].calls


def test_nothing_changes_while_they_only_want_to_talk():
    assert run("add oil", [Decision((ADD,))], only_talk=True)[1].calls == []


def test_a_change_is_sent_once_also_when_nobody_knows_whether_it_happened():
    response, shop, wrote = run("add oil", [Decision((ADD,)), Decision((ADD,))], Shop(add_item=TimeoutError()))
    assert len(shop.calls) == 1 and "nobody knows whether it happened" in wrote[0] and "they decide what to send next" in wrote[0]


def test_after_a_lost_answer_the_same_change_in_other_words_is_not_sent_either():
    again = Step("add_item", {"title": "oil, 1 bottle"}, "add oil")
    assert len(run("add oil", [Decision((ADD,)), Decision((Step("read_plan"),)), Decision((again,))], Shop(add_item=TimeoutError()))[1].calls) == 2


def test_after_a_lost_answer_no_other_change_is_made_either_and_reads_go_on():
    lost = Receipt("add_item", "unknown", "adds", why="it was sent and not answered")
    other = Step("remove_item", {"title": "Wax"}, "remove wax")
    response, shop, wrote = run("add oil and remove wax, then read the notes", [Decision((ADD,), settled=False), Decision((other, Step("read_notes")), settled=False)],
                                Shop(add_item=lost))
    assert [name for name, inputs in shop.calls] == ["add_item", "read_notes"] and "they decide what to send next" in wrote[0]


def test_the_record_shows_on_what_words_a_change_rested():
    response, shop, wrote = run("add oil", [Decision((ADD,), settled=False)])
    assert response.record.receipts[0].words == "add oil" and 'They asked for it with: "add oil"' in wrote[0]


def test_a_sentence_a_read_gives_is_held_back_from_others_unless_the_system_says_all_may_see_it():
    private = Receipt("read_notes", "done", said="The only note is about your diagnosis.")
    response, shop, wrote = run("what do the notes say?", [Decision((Step("read_notes"),))], Shop(read_notes=private), shared=True)
    assert "diagnosis" not in repr(response.record) and "left out" in wrote[0] and "nothing found" not in wrote[0]
    public = Receipt("read_notes", "done", said="Nothing was found.", open_to_all=True)
    assert "Nothing was found." in run("what do the notes say?", [Decision((Step("read_notes"),))], Shop(read_notes=public), shared=True)[2][0]


def test_the_reply_is_told_that_the_work_ran_out_of_time():
    response, shop, wrote = run("read the plan", [Decision((Step("read_plan"),))], limits=Limits(seconds=0))
    assert response.stopped == "out of time" and "what is not in this record was not done" in wrote[0] and "does not open by saying it is done" in wrote[0]


def test_what_is_closed_or_lacks_something_is_said_and_not_called():
    response, shop, wrote = run("send a mail and add something", [Decision((Step("send_mail", {}, "send a mail"), Step("add_item", {}, "add something"), Step("fly")))])
    assert shop.calls == []
    assert all(words in wrote[0] for words in ("no mail account is connected", "missing: title", "there is no such operation"))


def test_every_step_is_answered_also_those_beyond_what_is_taken_at_once():
    response, shop, wrote = run("read it all", [Decision((Step("read_plan"), Step("read_notes"), Step("read_plan")))], limits=Limits(steps_at_once=2))
    assert len(shop.calls) == 2 and len(response.record.receipts) == 3 and "only 2 steps are taken at once" in wrote[0]


def test_what_was_read_reaches_the_next_decision_and_the_writer_whole():
    seen = []
    parts = Parts(lambda record, operations: seen.append(record) or (Decision((Step("read_notes"),)) if len(seen) == 1 else Decision()), lambda record: record.view(), lambda record, text: (), lambda said, changes: ())
    long = "x" * 50_000
    response = respond_to_request(Asked("what do my notes say?"), Shop(read_notes=Receipt("read_notes", "done", passages=(Passage(long),))), parts)
    assert long in seen[1].view() and long in response.text


def test_nothing_private_enters_the_record_when_others_read_the_conversation():
    notes = Receipt("read_notes", "done", passages=(Passage("the launch is in May", open_to_all=True), Passage("my diagnosis")), said="2 notes, one on a diagnosis")
    response, shop, wrote = run("what do the notes say?", [Decision((Step("read_notes"),))], Shop(read_notes=notes), shared=True)
    assert "in May" in wrote[0] and "diagnosis" not in repr(response.record) and "1 left out" in repr(response.record)
    assert "diagnosis" in run("what do the notes say?", [Decision((Step("read_notes"),))], Shop(read_notes=notes))[2][0]


def test_a_change_in_a_shared_conversation_says_what_it_did_and_keeps_private_passages_out():
    """``said`` of a change is read by everyone there, so the system words it for them; a report it carries is a passage and stays out unless it is open to all."""
    added = Receipt("add_item", "done", "adds", said="Oil is on your list.", passages=(Passage("saved", open_to_all=True), Passage("they also owe the clinic")))
    response, shop, wrote = run("add oil", [Decision((ADD,), settled=False)], Shop(add_item=added), shared=True)
    assert "Oil is on your list." in wrote[0] and "saved" in wrote[0] and "clinic" not in repr(response.record) and "1 left out" in wrote[0]


def test_a_reply_with_a_fault_is_written_again_and_the_better_one_is_sent():
    fault = (Finding("truth", "the record holds no such date"),)
    assert run("when?", [], written=("in June", "I don't know"), findings=[fault, ()])[0].text == "I don't know"
    worse = fault + (Finding("request", "does not answer"),)
    assert run("when?", [], written=("in June", "hello"), findings=[fault, worse])[0].text == "in June"


def test_words_added_while_it_runs_are_heard_and_can_ask_for_a_change():
    class Adding(QuietHost):
        turns = [(), ({"by": "p1", "text": "and add oil"},)]

        def said_since(self):
            return self.turns.pop(0) if self.turns else ()
    response, shop, wrote = run("what is on it?", [Decision((Step("read_plan"),)), Decision((ADD,))], host=Adding())
    assert [name for name, _ in shop.calls] == ["read_plan", "add_item"] and "SAID SINCE\nand add oil" in wrote[0]


def test_words_that_come_while_the_reply_is_written_change_it_before_it_goes_out():
    class Late(QuietHost):
        turns = [(), ({"by": "p1", "text": "and add oil"},)]

        def said_since(self):
            return self.turns.pop(0) if self.turns else ()
    response, shop, wrote = run("what is on it?", [Decision(), Decision((ADD,))], host=Late(), written=("without oil", "with oil"))
    assert [name for name, _ in shop.calls] == ["add_item"] and "SAID SINCE\nand add oil" in wrote[-1] and response.text == "with oil" and "without oil" not in wrote[-1]


def test_two_pieces_of_work_handed_over_apart_are_said_not_to_wait_for_each_other():
    record = RequestRecord(Asked("do both", person="p1")).received(tuple(Receipt("hand", "handed_on", "hands_on", said=f"{name} is queued.") for name in ("A", "B")))
    said = what_receipts_say(record, Decision((ADD, ADD), settled=True), ())
    assert said == "A is queued. B is queued. None of these pieces of work waits for another."


def test_late_words_take_back_a_card_nobody_has_seen_before_they_are_decided_on():
    class Cards(Shop):
        aside = []

        def unshown(self, waiting):
            return waiting

        def set_aside(self, old):
            self.aside += [receipt.operation for receipt in old]
            return lambda: self.aside.clear()

    class Late(QuietHost):
        turns = [(), (), ({"by": "p1", "text": "make it twelve"},)]

        def said_since(self):
            return self.turns.pop(0) if self.turns else ()
    card = Receipt("add_item", "waiting", "adds", why="A card for eight waits.")
    for decisions, aside in (([Decision((ADD,)), Decision(), Decision((Step("add_item", {"title": "Twelve"}, "make it twelve"),))], ["add_item"]),
                             ([Decision((ADD,)), Decision(), Decision()], [])):
        shop, Late.turns = Cards(add_item=card), [(), (), ({"by": "p1", "text": "make it twelve"},)]
        shop.aside = []
        run("Please add oil!", decisions, shop=shop, host=Late())
        assert shop.aside == aside


def test_stop_ends_it_with_no_reply_and_running_out_still_gives_one():
    class Stopped(QuietHost):
        def stopped(self):
            return True
    response, shop, wrote = run("read", [Decision((Step("read_plan"),)), Decision((Step("read_notes"),))], host=Stopped())
    assert (response.text, response.stopped, len(shop.calls), wrote) == ("", STOPPED_BY_PERSON, 1, [])
    response, shop, wrote = run("read", [Decision((Step("read_plan"),))] * 3, limits=Limits(rounds=2))
    assert (response.text, response.stopped) == ("the reply", OUT_OF_ROUNDS)


def test_whoever_decides_can_give_the_reply_and_it_is_checked_like_any_other():
    response, shop, wrote = run("what is on it?", [Decision((Step("read_plan"),)), Decision(reply="Oil.")])
    assert response.text == "Oil." and wrote == []
    fault = (Finding("truth", "the record says wax"),)
    response, shop, wrote = run("what is on it?", [Decision(reply="Oil.")], written=("Wax.",), findings=[fault, ()])
    assert response.text == "Wax." and len(wrote) == 1


def test_the_record_names_the_persons_own_turns_and_where_they_are():
    said = ({"by": "p1", "text": "add oil"}, {"by": "p2", "text": "why?"})
    view = run("yes", [], conversation=said, subject="the kitchen list")[0].record.view()
    assert "the person: add oil" in view and "p2: why?" in view and "the kitchen list" in view


def test_where_changes_wait_for_a_yes_the_system_is_asked_to_keep_the_change_and_nothing_is_made():
    class Holding(Shop):
        def hold(self, name, inputs, person="", subject=""):
            return Receipt(name, "waiting", "adds", why="Add Oil? Nothing changes until you say yes.")

    response, shop, _ = run("Please add oil!", [Decision((ADD,), settled=True)], shop=Holding(), changes_wait=True)
    assert shop.calls == [] and response.text == "Add Oil? Nothing changes until you say yes."


def test_a_proposal_needs_no_words_of_theirs_and_only_waits():
    class Holding(Shop):
        def offered(self, *given):
            return tuple(replace(o, proposable=o.name == "add_item") for o in super().offered(*given))

        def hold(self, name, inputs, person="", subject=""):
            held.append(name)
            return Receipt(name, "waiting", "adds", why="Add Oil? Nothing changes until you say yes.")
    held, judged = [], []
    judge = lambda said, changes, standards: judged.extend(changes) or [""] * len(changes)      # noqa: E731
    unasked = Decision((Step("add_item", {"title": "Oil"}, proposed=True),))
    response, shop, _ = run("What does the car need?", [unasked], shop=Holding(), not_asked_for=judge)
    assert shop.calls == [] and held == ["add_item"] and judged == [] and response.text == "the reply"
    assert run("Let us only talk", [unasked], shop=Holding(), only_talk=True)[1].calls == [] and held == ["add_item"]
    response, shop, wrote = run("What does the car need?", [Decision((Step("remove_item", {"title": "Oil"}, proposed=True),))], shop=Holding())
    assert shop.calls == [] and held == ["add_item"] and "offer it in your reply" in wrote[0]


def test_a_system_that_cannot_keep_a_change_does_not_make_it_where_changes_wait():
    response, shop, wrote = run("Please add oil!", [Decision((ADD,), settled=True)], changes_wait=True)
    assert shop.calls == [] and "can't keep one" in wrote[0]


def test_what_removes_sends_or_spends_waits_for_a_yes_however_plainly_it_was_asked_for():
    remove = Decision((Step("remove_item", {"title": "Oil"}, "take oil off"),), settled=True)
    held = []

    class Holding(Shop):
        def hold(self, name, inputs, person="", subject=""):
            held.append(name)
            return Receipt(name, "waiting", "removes", why="Take Oil off? Nothing changes until you say yes.")
    response, shop, _ = run("Please take oil off!", [remove], shop=Holding())
    assert shop.calls == [] and held == ["remove_item"] and response.text == "Take Oil off? Nothing changes until you say yes."
    response, shop, wrote = run("Please take oil off!", [remove])      # a system that keeps nothing for a yes can't have it made
    assert shop.calls == [] and "can't keep one" in wrote[0]


def test_what_the_check_still_doubts_in_the_reply_that_is_sent_is_handed_out_beside_it():
    fault, form = Finding("truth", "the record holds no such date", "in June"), Finding("form", "it is long")
    response = run("when?", [], written=("in June", "in June"), findings=[(fault, form), (fault, form)])[0]
    assert response.text == "in June" and response.unsettled == (fault,)
    assert run("when?", [])[0].unsettled == ()


def test_only_what_ends_only_talk_passes_while_they_talk_it_through_and_what_follows_it_is_made():
    release = Operation("back_to_doing", "Changes can be made again.", effect="changes", ends_only_talk=True)

    class Talking(Shop):
        def offered(self, request="", person="", subject=""):
            return (*OPERATIONS, release)

        def carry_out(self, name, inputs, person="", subject=""):
            if name != "back_to_doing":
                return super().carry_out(name, inputs, person, subject)
            return Receipt(name, "done", "changes", said="Changes can be made again.")

    steps = (ADD, Step("back_to_doing", {}, "add oil"))
    response, shop, _ = run("Please add oil!", [Decision(steps, settled=True)], shop=Talking(), only_talk=True)
    assert shop.calls == [("add_item", {"title": "Oil"})] and response.text == "Changes can be made again. Oil is on your list."


def test_what_was_done_before_a_request_stopped_is_not_done_again():
    response, shop, wrote = run("Please add oil!", [Decision((ADD,), settled=True)], already_done=(("add_item", {"title": "Oil"}),))
    assert shop.calls == [] and "done before the request stopped" in wrote[0]


def test_reads_made_together_still_know_for_whom_they_are_made():
    payer, seen = contextvars.ContextVar("payer", default="nobody"), []

    class Billed(Shop):
        def carry_out(self, name, inputs, person="", subject=""):
            seen.append(payer.get())
            return super().carry_out(name, inputs, person, subject)
    payer.set("sam")
    run("what is on my list and what is due?", [Decision((Step("read_plan", {}), Step("read_notes", {})))], shop=Billed())
    assert seen == ["sam", "sam"]


def test_who_waits_hears_what_takes_time_between_the_steps():
    class Listening(QuietHost):
        def __init__(self):
            self.heard = []

        def busy(self, phase):
            self.heard.append(phase)

    host = Listening()
    run("Which kinds are there?", [Decision((Step("read_notes"),))], host=host)
    assert host.heard[0] == "thinking" and host.heard[-2:] == ["answering", "checking"]


def test_what_only_puts_something_before_the_person_needs_no_asking_for():
    report = Operation("draft_report", "A report is written up for them to confirm.", effect="changes", only_shows=True)

    class Reporting(Shop):
        def offered(self, request="", person="", subject=""):
            return (*OPERATIONS, report)

        def carry_out(self, name, inputs, person="", subject=""):
            return Receipt(name, "done", "changes", said="The report is below; nothing is sent until you confirm it.")

    def forbids(said, changes, standards):
        return ["they did not ask"] * len(changes)
    response, _, _ = run("The timer is broken", [Decision((Step("draft_report", {}, "The timer is broken"),), settled=True)], shop=Reporting(), not_asked_for=forbids)
    assert response.text.startswith("The report is below")


def test_an_address_nothing_holds_leaves_the_reply_and_its_words_stay():
    from hubofhubs.intelligence.mind.request_flow import only_seen_links
    from hubofhubs.intelligence.mind.request_record import Asked, RequestRecord

    record = RequestRecord(Asked("See https://quest-docs.example/plans for me"))
    reply = "Candles [cure in two weeks](https://made-up.example/cure), see [plans](https://quest-docs.example/plans) or https://made-up.example/x."
    assert only_seen_links(record, reply) == "Candles cure in two weeks, see [plans](https://quest-docs.example/plans) or ."


def test_after_a_change_that_failed_or_waits_the_later_ones_of_the_round_are_held():
    for state in ("failed", "waiting"):
        shop = Shop(add_item=Receipt("add_item", state, "adds", why="no"))
        response, shop, _ = run("add oil, then take it off", [Decision((ADD, Step("read_notes"), Step("add_item", {"title": "Wax"}, "add oil")))], shop)
        assert [name for name, _ in shop.calls] == ["read_notes", "add_item"]
        assert "before it" in response.record.receipts[-1].why
