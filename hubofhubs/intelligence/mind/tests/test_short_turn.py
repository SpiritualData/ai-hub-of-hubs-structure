"""The short turns as one flow, against a made-up system: which turns take no plan, what is read, what is handed over, and what goes to the full flow."""
import contextvars
import json
from concurrent.futures import Future
from types import SimpleNamespace

import pytest

from hubofhubs.intelligence.mind.short_turn import HandOver, OwnRead, ShortTurn, Turn

RECORD = "The market opens on Saturday."


class Provider:
    """``choices``: the read choice's replies in order. ``replies``: the writer's replies in order."""

    def __init__(self, choices=(), replies=()):
        self.choices, self.replies, self.asked, self.written = list(choices), list(replies), [], []

    def list_models(self):
        return []

    def answer(self, messages, model=None, system=None, **kw):
        prompt = messages[-1]["content"]
        if "Reads it can make" in prompt:
            self.asked.append(prompt)
            return json.dumps(self.choices.pop(0))
        self.written.append(f"{system}\n{prompt}")
        return self.replies.pop(0)


class System:
    """The smallest system a short turn can be plugged into."""

    def __init__(self, provider, **over):
        self.provider, self.read, self.queued, self.statuses = provider, [], [], []
        self.over = over

    def start_ahead(self, call):
        future = Future()
        try:
            future.set_result(call())
        except Exception as error:  # noqa: BLE001
            future.set_exception(error)
        return future

    def collect(self, future):
        return future.result()

    def status(self, text):
        self.statuses.append(text)

    def chooser(self):
        return self.provider, None

    writer = chooser

    def voice(self):
        return "Write plainly."

    def held_facts(self):
        return []

    def own_reads(self):
        return [OwnRead("diary", "diary(): the entries of their diary", lambda args: self.read.append("diary") or {"text": RECORD, "lead": self.over.get("lead", "")})]

    def record_operations(self):
        return []

    def run_record_operation(self, name, args):
        return None

    def search(self):
        return self.over.get("search")

    def web(self):
        return self.over.get("web")

    def tools(self):
        spec = dict(flow_owned=False, full_description=lambda _: "Lists things.", public_parameters=lambda: {})
        return [SimpleNamespace(name="list_things", mutates=False, **spec), SimpleNamespace(name="delete_thing", mutates=True, **spec)]

    def run_tool(self, name, args):
        return {"text": name}

    def read_timeout(self):
        return 5.0

    def guidance(self):
        return ""

    def shared_cards(self):
        if "shared_cards" not in self.over:
            raise RuntimeError("cards cannot be told apart")
        return self.over["shared_cards"]

    def shared_rule(self):
        return "Everyone here reads this."

    def changes_offered(self):
        return "Only a note can be added here."

    def material(self, view, gathered):
        return "\n".join([view, *[str(entry.get("text")) for entry in gathered]])

    def waiting(self):
        return self.over.get("waiting", {})

    def reach(self):
        return self.over.get("reach")

    def connect_hint(self):
        return "Connect that computer first."

    def can_hand_over(self):
        return True

    def goal_to_hand_over(self):
        return self.over.get("goal", "Fix the page.")

    def hand_over(self, goal, brief):
        self.queued.append((goal, brief))
        return self.over.get("handover", HandOver(receipt="Queued as item 7."))

    def say_queued(self, receipt):
        return f"On its way. {receipt}", None


def guidance_future(system, result=None, error=None):
    future = Future()
    future.set_exception(error) if error else future.set_result(result)
    return future


def choice(only_reads=True, reads=("diary",), asks=""):
    return {"only_reads": only_reads, "asks": asks, "reads": [{"name": name, "args": {}} for name in reads]}


def run(path, provider, message="when is the market?", before="", shared=False, **over):
    system = System(provider, **over)
    turn = Turn(message=message, own=message, before=before, conversation=before, context_view="", today="2030-01-01", shared=shared)
    short = ShortTurn(system, turn)
    short.start(lambda own, context: {"path": path})
    return short.take(), system, turn, short


def test_a_message_that_asks_for_nothing_is_one_writing_call_and_reads_nothing():
    provider = Provider([choice()], ["You are welcome."])
    reply, system, _, _ = run("no_action", provider, "ok thanks")
    assert (reply.text, reply.exit_reason, reply.from_reads) == ("You are welcome.", "no_action", True) and not system.read and len(provider.written) == 1


def test_a_read_turn_makes_the_chosen_reads_and_writes_once():
    reply, system, turn, _ = run("account_read", Provider([choice()], ['{"enough": true}\nSaturday.']), lead="One entry.")
    assert reply.text == "One entry.\n\nSaturday." and system.read == ["diary"] and turn.gathered[0]["text"] == RECORD


def test_the_catalogue_offers_no_read_that_changes_anything():
    provider = Provider([choice(reads=())], ['{"enough": true}\nNone.'])
    run("account_read", provider)
    assert "diary()" in provider.asked[0] and "list_things" in provider.asked[0] and "delete_thing" not in provider.asked[0]


def test_what_the_writer_misses_is_read_once_more():
    provider = Provider([choice(reads=()), choice()], ['{"enough": false, "missing": "the day"}', '{"enough": true}\nSaturday.'])
    reply, system, _, _ = run("account_read", provider)
    assert reply.text == "Saturday." and system.read == ["diary"] and "the day" in provider.asked[1]


def test_material_that_is_not_enough_goes_to_the_full_flow_with_the_reads_kept():
    reply, _, turn, _ = run("account_read", Provider([choice(), choice()], ['{"enough": false, "missing": "hours"}']))
    assert reply is None and [entry["text"] for entry in turn.gathered] == [RECORD]


@pytest.mark.parametrize("path", ["quick_operation", "account_read", "multi_step"])
def test_a_change_request_keeps_the_full_flow(path):
    reply, system, _, _ = run(path, Provider([choice(only_reads=False, reads=())]), "add it")
    assert reply is None and not system.read


@pytest.mark.parametrize("waiting, path, taken", [({"matched_operation": "x"}, "account_read", True), ({"matched_operation": "x"}, "no_action", False),
                                                  ({"attachments": ["f"]}, "account_read", False), ({"open_confirm": {}}, "account_read", True)])
def test_what_waits_on_a_message_keeps_the_full_flow(waiting, path, taken):
    reply, *_ = run(path, Provider([choice()], ['{"enough": true}\nYes.']), waiting=waiting)
    assert (reply is not None) is taken


def test_a_refusal_is_offered_only_what_can_be_done_here():
    provider = Provider([choice(only_reads=False, reads=())], ['{"enough": true}\nI will not. Nothing was changed.'])
    reply, *_ = run("decline", provider, "mark it all done")
    assert reply.exit_reason == "decline" and "Only a note can be added here." in provider.written[0]


def test_a_shared_conversation_whose_private_cards_cannot_be_told_apart_keeps_the_full_flow():
    assert run("account_read", Provider([choice()]), shared=True)[0] is None
    provider = Provider([choice()], ['{"enough": true}\nSaturday.'])
    reply, _, turn, _ = run("account_read", provider, shared=True, shared_cards=("A card for all.", ["secret"]))
    assert reply.text == "Saturday." and turn.private == ["secret"] and "Everyone here reads this." in provider.written[0]


UNCOVERED = {"reach": "outside", "covered_by": None, "asks_change": False, "needs_records": False}
COVERED = {"reach": "outside", "covered_by": "a server", "asks_change": True, "needs_records": False}
ELSEWHERE = choice(only_reads=False, reads=())


def test_work_nothing_connected_covers_is_one_writing_call():
    provider = Provider([ELSEWHERE], ["I have not opened it."])
    reply, system, _, _ = run("external_environment", provider, "open the file on my laptop", reach=UNCOVERED)
    assert reply.exit_reason == "out_of_reach" and not system.queued and "Connect that computer first." in provider.written[0]


def test_covered_work_is_reported_after_the_queue_confirms():
    reply, system, _, _ = run("external_environment", Provider([ELSEWHERE]), "fix the page", before="We spoke of the page.", reach=COVERED)
    assert reply.text == "On its way. Queued as item 7." and reply.exit_reason == "handed_over" and "We spoke of the page." in system.queued[0][1]


@pytest.mark.parametrize("handover, text", [(HandOver(), None), (HandOver(parked="Approve this first?", decision_id="d1"), "Approve this first?")])
def test_a_queue_that_does_not_confirm_is_never_reported_as_queued(handover, text):
    reply, *_ = run("external_environment", Provider([ELSEWHERE]), "fix the page", reach=COVERED, handover=handover)
    assert getattr(reply, "text", None) == text


@pytest.mark.parametrize("verdict", [dict(COVERED, needs_records=True), dict(COVERED, asks_change=False), dict(UNCOVERED, asks_own_updates=True), None])
def test_an_unsettled_reach_keeps_the_full_flow(verdict):
    reply, system, _, _ = run("external_environment", Provider([ELSEWHERE]), "fix the page", reach=verdict)
    assert reply is None and not system.queued


def test_a_link_that_reading_serves_is_read_before_it_is_called_out_of_reach():
    reply, system, _, _ = run("external_environment", Provider([choice()], ['{"enough": true}\nSaturday.']), reach=UNCOVERED)
    assert reply.exit_reason == "account_read" and system.read == ["diary"]


@pytest.mark.parametrize("path, chosen, alone", [("direct_reply", choice(reads=()), True), ("direct_reply", choice(only_reads=False, reads=()), False),
                                                 ("direct_reply", choice(), True), ("account_read", choice(), True), ("account_read", choice(reads=()), False), ("quick_operation", choice(reads=()), False)])
def test_operations_are_not_asked_about_when_two_judgments_agree_the_turn_only_tells(path, chosen, alone):
    short = run(path, Provider([chosen, chosen], ['{"enough": true}\nYes.'] * 2))[3]
    assert short.only_telling_asked() is alone and short.only_telling_asked(awaiting_value={"op": 1}) is False


def test_a_text_in_their_name_also_searches_how_they_write():
    searched = []
    provider = Provider([choice(reads=(), asks="text")], ['{"enough": true}\nBest, Ana.'])
    reply, system, _, _ = run("account_read", provider, "write the note", search=lambda text: searched.append(text) or {"text": "Sign off with Best."})
    assert reply.text == "Best, Ana." and searched == ["brand voice notes, writing preferences, words to avoid and sign-off for messages"]


def test_when_nothing_more_can_be_read_the_writer_answers_from_what_there_is():
    provider = Provider([choice(), choice()], ['{"enough": false, "missing": "hours"}', '{"enough": true}\nThe hours are not recorded.'])
    reply, system, _, _ = run("account_read", provider)
    assert reply.text == "The hours are not recorded." and system.read == ["diary"] and "EVERYTHING THAT COULD HOLD THE ANSWER WAS READ" in provider.written[1]


def test_a_text_to_write_is_read_and_written_though_the_path_took_it_for_a_change():
    reply, *_ = run("direct_reply", Provider([choice(only_reads=False, reads=(), asks="text")], ['{"enough": true}\nEggs, milk.']), "put that as one line")
    assert reply.text == "Eggs, milk."
    assert run("quick_operation", Provider([choice(reads=(), asks="text")], ['{"enough": true}\nEggs.']))[3].only_telling_asked() is True


def test_the_reads_are_told_what_kind_of_judgment_is_asked():
    _, _, turn, _ = run("account_read", Provider([choice(asks="next")], ['{"enough": true, "one_change": "Call Ana."}']))
    assert turn.asks == "next"


def test_queued_work_is_reported_even_when_nothing_was_written_about_it():
    system_reply = lambda receipt: ("", None)
    system = System(Provider([ELSEWHERE]), reach=COVERED)
    system.say_queued = system_reply
    turn = Turn(message="fix the page", own="fix the page", before="", conversation="", context_view="", today="2030-01-01")
    short = ShortTurn(system, turn)
    short.start(lambda own, context: {"path": "external_environment"})
    assert short.take().text == "Queued as item 7."


def test_a_read_runs_with_the_turns_context_variables():
    audience = contextvars.ContextVar("audience", default="private")
    _, _, _, short = run("no_action", Provider([choice()], ["Yes."]))
    audience.set("shared")
    short.runners["who"] = lambda args: {"text": audience.get()}
    assert short.make_reads([{"name": "who", "args": {}}], [])[0] == [{"text": "shared"}]


def test_guidance_searched_ahead_is_used_and_searched_again_only_when_that_failed():
    _, system, _, short = run("no_action", Provider([choice()], ["Yes."]))
    searched = []
    system.guidance = lambda: searched.append(1) or "searched now"
    short.guidance_ahead = guidance_future(system, "searched ahead")
    assert short.guidance() == "searched ahead" and not searched
    short.guidance_ahead = guidance_future(system, error=RuntimeError("search down"))
    assert short.guidance() == "searched now"


def test_a_change_that_waits_on_a_read_is_answered_by_the_read_when_it_does_not_hold():
    waiting = dict(choice(only_reads=False), asks="if_so")
    reply, system, _, short = run("external_environment", Provider([waiting], ['{"enough": true}\nNot yet, so nothing was added.']))
    assert short.only_telling_asked() and system.read == ["diary"] and reply.text == "Not yet, so nothing was added."


def test_their_records_are_searched_before_something_is_said_not_to_be_recorded():
    searched = []
    provider = Provider([choice(reads=()), choice(reads=())], ['{"enough": false, "missing": "the paper"}', '{"enough": true}\nTwo ways.'])
    reply = run("direct_reply", provider, search=lambda text: searched.append(text) or {"text": "The paper."})[0]
    assert len(searched) == 1 and reply.text == "Two ways."


def test_a_yes_to_advice_is_carried_out_not_advised_on_again():
    yes = dict(choice(only_reads=False, reads=()), asks="try")
    assert run("quick_operation", Provider([yes], []))[0] is None
    assert run("direct_reply", Provider([yes], ['{"enough": true}\nTen minutes after dinner.']))[0] is not None


@pytest.mark.parametrize("second, asks", [("text", "text"), ("lacks", "lacks")])
def test_a_choice_that_overrides_the_judged_path_holds_only_when_made_twice(second, asks):
    provider = Provider(choices=[choice(False, (), "lacks"), choice(True, (), second)])
    turn = ShortTurn(System(provider), Turn(message="answer Mia", own="answer Mia", before="", conversation="", context_view="", today="2030-01-02"))
    turn.start(lambda message, context: {"path": "direct_reply"})
    assert turn.reads_chosen().asks == asks and turn.reads_chosen().asks == asks and len(provider.asked) == 2
