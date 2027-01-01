"""The one worker: one model in one conversation decides, calls operations in its tool format and writes; a check reads the reply against the record.

The model is scripted and nothing leaves the machine. Each case is a promise of the request flow that rests on the worker."""
import json
from dataclasses import replace

from hubofhubs.intelligence.mind.one_worker import Reader, one_worker_parts, parts_for_tiers
from hubofhubs.intelligence.mind.request_flow import Limits, QuietHost, all_succeeded, respond_to_request
from hubofhubs.intelligence.mind.one_worker.check import ABOUT_THE_WHOLE, MANY_QUESTIONS, NOT_AS_LIKED, REPLY_GIVEN, TOO_LONG, untold_changes
from hubofhubs.intelligence.mind.one_worker.check import about_the_whole as asked_of_the_whole
from hubofhubs.intelligence.mind.request_record import Asked, RequestRecord, told, without_shown
from hubofhubs.body.hands.system_operations.words import Operation, Passage, Receipt
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ModelTurn, ToolCall

OPERATIONS = (
    Operation("read_notes", "The notes that match are read."),
    Operation("add_item", "The item is on the list.", inputs={"type": "object", "properties": {"title": {"type": "string"}}, "required": ["title"]}, effect="adds"),
    Operation("find_list", "A list is found by its name.", finds=True),
    Operation("search_web", "The web is searched."),
    Operation("send_mail", "The mail is sent.", effect="sends", open=False, closed_because="no mail account is connected"),
)


class Shop:
    def __init__(self, **answers):
        self.answers, self.calls = answers, []

    def offered(self, request="", person="", subject=""):
        return OPERATIONS

    def carry_out(self, name, inputs, person="", subject=""):
        self.calls.append((name, dict(inputs)))
        if name in self.answers:
            return self.answers[name]
        if name == "add_item":
            return Receipt(name, "done", "adds", said=f"{inputs.get('title')} is on your list.")
        return Receipt(name, "done", passages=(Passage("The launch is on 3 May.", where="Plan"),))


def calls(*wanted):
    """A model turn that calls tools: each wanted is ``(name, args)``."""
    return ModelTurn(calls=[ToolCall(id=f"c{i}-{name}", name=name, args=dict(args)) for i, (name, args) in enumerate(wanted)])


def says(text):
    return ModelTurn(text=text)


def about_the_whole(prompt):
    return f"\n{REPLY_GIVEN}\n" in prompt


class Model:
    """A scripted model that keeps what it was given."""

    def __init__(self, *turns, fails=(), forbidden=(), misses=()):
        self.turns, self.given, self.systems, self.tools, self.judged, self.fails = list(turns), [], [], [], [], list(fails)
        self.situated, self.holds = [], "[]"      # holds: the kind the message is found to be
        self.mends = "nothing"      # what mends the doubted sentences, as OUT and IN lines
        self.changes, self.forbidden, self.misses = [], forbidden, list(misses)      # misses: the questions about the whole reply that fail, for each reply

    def turn(self, transcript, system, tools):
        self.given.append([dict(m) for m in transcript])
        self.systems.append(system)
        self.tools.append(tools)
        return self.turns.pop(0)

    def ask(self, prompt):
        """The judge: fails the claims whose number is listed for this call. Whether a change was asked for is kept apart."""
        if "The person asks for this, or agrees to it" in prompt:
            self.changes.append(prompt)
            failing = self.forbidden
        elif "<newest_message>" in prompt:
            self.situated.append(prompt)
            return self.holds
        elif "<CLAIMS>" in prompt:
            return self.mends
        elif about_the_whole(prompt):
            failing = self.misses.pop(0) if self.misses else ()
        else:
            self.judged.append(prompt)
            failing = self.fails.pop(0) if self.fails else ()
        return json.dumps({"verdicts": [{"n": n, "fails": n in failing, "quote": ""} for n in range(1, 41)], "failing": list(failing), "judged": 40})


def run(words, model, shop=None, reader=Reader(), limits=Limits(), host=QuietHost(), **asked):
    shop = shop or Shop()
    parts = one_worker_parts(model.turn, model.ask, reader)
    return respond_to_request(Asked(words, person="p1", **asked), shop, parts, limits, host), shop


def shown(model, turn=-1):
    """Everything the model had been given at one of its turns, as text."""
    return json.dumps(model.given[turn], ensure_ascii=False, default=str)


def test_a_plain_change_costs_one_turn_and_one_judgement_and_its_receipt_is_the_reply():
    model = Model(calls(("add_item", {"title": "Oil", "their_words": "add oil", "else_said": ""})))
    response, shop = run("Please add oil", model)
    assert response.text == "Oil is on your list." and shop.calls == [("add_item", {"title": "Oil"})]
    assert len(model.given) == 1 and model.judged == [] and len(model.changes) == 1


def test_how_they_like_replies_is_checked_with_the_words_counted_by_code_and_only_where_they_said_it():
    claims = asked_of_the_whole("Give him a reason. [His plan](/p) \u00b7 12 lines", "at most 30 words, one idea")
    assert len(claims) == len(asked_of_the_whole("Any reply")) + 1 and len(ABOUT_THE_WHOLE) == len(claims) - 1
    assert "at most 30 words, one idea The reply has 8 words." in claims[NOT_AS_LIKED]
    long = "word " * 131
    assert TOO_LONG in asked_of_the_whole(long, brief=True) and TOO_LONG not in asked_of_the_whole(long)
    assert TOO_LONG not in asked_of_the_whole("word " * 90 + "\u201c" + "please come " * 30 + "\u201d", brief=True)


def test_words_written_beside_a_change_are_the_reply_only_where_the_whole_life_is_weighed_and_the_change_went_through():
    def turn():
        return ModelTurn(text="Oil is on your list. Get it before the drive on Friday.", calls=calls(("add_item", {"title": "Oil", "their_words": "add oil", "else_said": ""})).calls)
    whole, _ = run("Please add oil", Model(turn()), reader=Reader(whole_life=True))
    plain, _ = run("Please add oil", Model(turn()))
    assert whole.text == "Oil is on your list. Get it before the drive on Friday." and plain.text == "Oil is on your list."
    failed, _ = run("Please add oil", Model(turn(), says("I could not add oil.")), shop=Shop(add_item=Receipt("add_item", "failed", "adds", why="The list is closed.")), reader=Reader(whole_life=True))
    assert "Friday" not in failed.text


def test_their_message_is_the_last_thing_read_before_a_reply_that_weighs_the_whole_life():
    whole = Model(calls(("find_list", {})), says("Aceite, hoy mismo."))
    run("¿Qué compro hoy?", whole, reader=Reader(whole_life=True))
    ends = [json.dumps(given[-1], ensure_ascii=False, default=str) for given in whole.given[:2]]
    assert all(end.rindex("¿Qué compro hoy?") > end.rindex("Their newest message once more") for end in ends)
    plain = Model(says("Oil."))
    run("What do I buy today?", plain)
    assert "once more" not in shown(plain, 0)


def test_the_questions_of_a_reply_are_counted_by_code():
    asked = lambda text, brief=True: set(asked_of_the_whole(text, brief=brief)) - set(ABOUT_THE_WHOLE)
    assert asked("Rest until May.") == set()
    assert asked("When? And where?") == {MANY_QUESTIONS} and asked("When? And where?", brief=False) == set()
    assert asked("Ask her: \u201cShall we walk on Sunday? Or on Monday?\u201d Is she home?") == set()


def test_a_message_of_no_known_kind_gets_the_same_brief_whatever_it_is_about_and_its_kind_is_read_once():
    brief = brief_text("one_worker_whole_life")
    for holds in ("[]", "I can't say", '["weather"]'):
        model = Model(says("Rest today."), says("Nothing."))
        model.holds = holds
        run("My knee hurts", model, reader=Reader(whole_life=True), conversation=({"by": "p1", "text": "I ran yesterday"},))
        assert brief in model.given[0][0]["text"] and len(model.situated) == 1 and "I ran yesterday" in model.situated[0]
    plain = Model(says("Oil."))
    run("What do I buy today?", plain)
    assert plain.situated == [] and brief not in shown(plain, 0)


def test_a_plain_thanks_gets_the_short_brief_and_never_the_look_at_their_whole_life():
    friendly, days = "They only thank you", "Answer as a wise friend would"
    for holds, wanted in (('["only_thanks"]', (True, False)), ('["only_thanks", "body"]', (False, True)), ("[]", (False, True)), ("I can't say", (False, True))):
        model = Model(says("You're welcome!"))
        model.holds = holds
        run("ok thx", model, reader=Reader(whole_life=True))
        assert (friendly in shown(model, 0), days in shown(model, 0)) == wanted
    accepting = Model(says("Done."))
    accepting.holds = '["only_thanks"]'
    run("ok", accepting, reader=Reader(whole_life=True), conversation=({"by": "assistant", "text": "Shall I add oil to your list?"},))
    assert friendly not in shown(accepting, 0) and days in shown(accepting, 0)


def test_a_change_after_a_read_that_only_found_its_place_is_its_own_reply_and_is_not_judged():
    model = Model(calls(("find_list", {})), calls(("add_item", {"title": "Oil", "their_words": "add oil", "else_said": ""})))
    response, _ = run("Please add oil", model)
    assert response.text == "Oil is on your list." and model.judged == []


def test_a_change_their_words_forbid_is_not_made_and_what_was_read_is_not_shown_to_the_judge():
    model = Model(calls(("read_notes", {})), calls(("add_item", {"title": "Oil", "their_words": "add oil"})), says("Nothing was added."), forbidden=(1,))
    response, shop = run("Read my notes. Do not add oil.", model)
    assert [name for name, _ in shop.calls] == ["read_notes"] and "their words do not ask for this change" in shown(model)
    assert "Do not add oil" in model.changes[0] and "3 May" not in model.changes[0]


def test_a_change_nobody_could_judge_is_not_made():
    model = Model(calls(("add_item", {"title": "Oil", "their_words": "add oil"})), says("Nothing was added."), says("Nothing was added."))
    model.ask = lambda prompt: "no verdicts here"
    assert run("add oil", model)[1].calls == []


def test_a_change_needs_the_persons_own_words():
    model = Model(calls(("add_item", {"title": "Oil", "their_words": "please buy oil", "else_said": ""})), says("Nothing was added."))
    response, shop = run("What is on my list?", model)
    assert shop.calls == [] and "the words given for this change are not theirs" in shown(model)


def test_the_offered_operations_are_the_tools_and_a_closed_one_is_named_with_why():
    model = Model(says("I can't send it: no mail account is connected."))
    run("mail Sam", model)
    names = {tool.name for tool in model.tools[0]}
    assert names == {"read_notes", "find_list", "add_item", "search_web"}
    assert "send_mail" in shown(model, 0) and "no mail account is connected" in shown(model, 0)
    add = next(tool for tool in model.tools[0] if tool.name == "add_item")
    read = next(tool for tool in model.tools[0] if tool.name == "read_notes")
    assert "their_words" in add.schema["required"] and "their_words" not in read.schema["properties"]


def test_a_change_with_no_words_of_theirs_is_a_proposal_where_the_operation_can_be_proposed():
    from hubofhubs.intelligence.mind.one_worker.tools import settles, step_of, tool_of
    from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ToolCall
    plain = Operation("add_item", "An item is on the list.", effect="adds", inputs={"required": ["title"]})
    open_to_it = Operation("add_item", "An item is on the list.", effect="adds", inputs={"required": ["title"]}, proposable=True)
    unasked = ToolCall(id="1", name="add_item", args={"title": "Oil", "else_said": ""})
    assert "proposed" in tool_of(open_to_it).schema["properties"] and "their_words" not in tool_of(open_to_it).schema["required"]
    assert "proposed" not in tool_of(plain).schema["properties"]
    assert step_of(unasked, {"add_item": open_to_it}).proposed and not step_of(unasked, {"add_item": plain}).proposed
    assert not settles([unasked], {"add_item": open_to_it}, "Oil") and settles([unasked], {"add_item": plain}, "Oil")


def test_what_a_read_gave_comes_back_uncut_in_the_same_conversation():
    long = "x" * 60_000
    model = Model(calls(("read_notes", {})), says("Your notes hold one long line."))
    run("what do my notes say?", model, Shop(read_notes=Receipt("read_notes", "done", passages=(Passage(long),))))
    assert long in shown(model, 1) and model.given[1][:1] == model.given[0] and model.systems[0] == model.systems[1]
    assert [m["role"] for m in model.given[1]] == ["user", "assistant", "tool"]


def test_each_result_answers_its_own_call():
    model = Model(calls(("add_item", {"title": "Oil", "their_words": "add oil"}), ("read_notes", {}), ("add_item", {"title": "Wax", "their_words": "add oil"})),
                  says("Both are on the list and the launch is on 3 May."))
    run("add oil and wax, and when is the launch?", model)
    results = {r["id"]: r["text"] for r in model.given[1][-1]["results"]}
    assert "Oil is on" in results["c0-add_item"] and "3 May" in results["c1-read_notes"] and "Wax is on" in results["c2-add_item"]


def test_a_follow_up_yes_has_the_conversation_and_can_order_the_change():
    before = ({"by": "p1", "text": "what should I buy?"}, {"by": "assistant", "text": "Shall I add oil to your list?"})
    model = Model(calls(("add_item", {"title": "Oil", "their_words": "yes", "else_said": ""})))
    response, shop = run("yes", model, conversation=before)
    assert shop.calls and "Shall I add oil" in shown(model, 0)


def test_the_time_and_what_did_not_arrive_are_told():
    model = Model(says("The file did not arrive."))
    run("sum the attached sheet", model, now="2026-03-02 09:00")
    assert "2026-03-02 09:00" in shown(model, 0) and "Nothing arrived with this message." in shown(model, 0)


def test_the_readers_voice_and_preferences_reach_the_worker():
    model = Model(says("Ok."))
    run("hello", model, reader=Reader(voice="warm and brief", preferences=("no lists",)))
    assert "warm and brief" in model.systems[0] and "no lists" in model.systems[0]


def test_a_figure_or_link_no_read_gave_is_written_again():
    model = Model(calls(("read_notes", {})), says("The launch is on 9 May, see https://example.com/plan"), says("The launch is on 3 May."))
    response, shop = run("when is the launch?", model)
    assert response.text == "The launch is on 3 May."
    told = model.given[2][-1]["text"]
    assert "9" in told and "https://example.com/plan" in told and "launch is on 9 May" in told
    assert model.given[2][-2]["role"] == "assistant"


def test_a_weekday_that_the_calendar_denies_is_a_finding():
    record_says = Receipt("read_notes", "done", passages=(Passage("The launch is on 14 January 2027."),))
    model = Model(calls(("read_notes", {})), says("It is Wednesday 14 January 2027."), says("It is 14 January 2027."))
    assert run("when?", model, Shop(read_notes=record_says), now="2026-12-24")[0].text == "It is 14 January 2027."


def test_one_model_check_reads_the_reply_against_the_record():
    model = Model(calls(("read_notes", {})), says("Sam owns it. The launch is on 3 May."), says("The launch is on 3 May."), fails=[(1,), (1,)])
    response, shop = run("when is the launch?", model)
    assert response.text == "The launch is on 3 May." and len(model.judged) == 2
    assert "Sam owns it." in model.given[2][-1]["text"] and "The launch is on 3 May." in model.judged[0] and "send_mail" in model.judged[0]
    assert response.record.versions[0].findings[0].about == "truth"


def test_a_sentence_that_passed_before_cannot_send_the_mended_reply_back():
    model = Model(calls(("read_notes", {})), says("Sam is booked. The launch is on 3 May."), says("Sam can come. The launch is on 3 May."), fails=[(1,), (1,), (1,)])
    assert run("when is the launch?", model)[0].text == "Sam can come. The launch is on 3 May."
    claims = [prompt.split("<claims>")[1].split("</claims>")[0] for prompt in model.judged]
    assert "The launch is on 3 May." in claims[0] and not any("The launch is on 3 May." in later for later in claims[1:])


def test_a_doubted_sentence_is_mended_in_its_place_and_nothing_else_is_written_again():
    model = Model(calls(("read_notes", {})), says("The launch is on 3 May. Sam is booked."), fails=[(2,), (1,)])
    model.mends = "OUT: Sam is booked.\nIN: Sam can come."
    response, _ = run("when is the launch?", model)
    assert response.text == "The launch is on 3 May. Sam can come." and len(model.given) == 2 and len(model.judged) == 2


def test_a_mend_that_changes_nothing_leaves_the_sentence_to_the_writer():
    model = Model(calls(("read_notes", {})), says("The launch is on 3 May. Sam is booked."), says("The launch is on 3 May."), fails=[(2,), (1,)])
    model.mends = "OUT: Sam is booked.\nIN: Sam is booked."
    assert run("when is the launch?", model)[0].text == "The launch is on 3 May."


def test_a_doubted_sentence_is_read_once_more_alone_and_stands_when_it_follows_from_the_record():
    model = Model(calls(("read_notes", {})), says("The launch is on 3 May. That leaves 17 days."), fails=[(2,), ()])
    response, _ = run("when is the launch?", model)
    assert response.text == "The launch is on 3 May. That leaves 17 days." and len(response.record.versions) == 1
    again = model.judged[1]
    assert "1. That leaves 17 days." in again and "1. The launch is on 3 May." not in again and "worked out right" in again


def test_a_sentence_the_check_passed_over_is_asked_once_more_and_then_counts_as_not_checked():
    model = Model(says("Oil is a lubricant. Wax is a solid."), says("Oil is a lubricant."))
    asked, whole = [], {"n": 1, "fails": False}

    def ask(prompt):
        if about_the_whole(prompt):
            return json.dumps({"verdicts": [{"n": n, "fails": False} for n in range(1, 10)]})
        asked.append(prompt)
        rows = [whole] if len(asked) == 1 else [] if len(asked) == 2 else [whole, {"n": 2, "fails": False}]
        return json.dumps({"verdicts": rows})

    model.ask = ask
    response, shop = run("what are oil and wax?", model)
    assert "Wax is a solid." in asked[1] and response.text == "Oil is a lubricant."
    finding = response.record.versions[0].findings[0]
    assert finding.about == "truth" and "could not be checked" in finding.why


def test_a_part_of_the_request_left_out_is_a_finding():
    model = Model(says("Oil is a lubricant."), says("Oil is a lubricant. Wax is a solid."), misses=[(1,)], fails=[(), (1,)])
    response, shop = run("what are oil and wax?", model)
    assert response.text.endswith("solid.") and response.record.versions[0].findings[0].about == "request"


def test_a_reply_that_only_asks_is_not_judged():
    model = Model(says("Which list do you mean?"))
    run("add it", model)
    assert model.judged == []


def test_dashes_and_private_folders_never_reach_the_reader():
    model = Model(says("See /srv/work/run/notes.md \u2014 it is there."))
    response, shop = run("where?", model, reader=Reader(private_roots=("/srv/work/run",)))
    assert "\u2014" not in response.text and "/srv/work" not in response.text and "notes.md" in response.text


def test_when_no_more_steps_are_taken_the_reply_is_still_written():
    model = Model(calls(("read_notes", {})), calls(("search_web", {})), says("I read the notes only: the launch is on 3 May."))
    response, shop = run("tell me all", model, limits=Limits(rounds=1))
    assert response.text.startswith("I read the notes") and len(shop.calls) == 1 and "no more" in shown(model).lower()
    assert "Write the reply now" in model.given[1][-1]["text"]


def test_words_added_while_it_runs_reach_the_worker():
    class Adding(QuietHost):
        turns = [(), ({"by": "p1", "text": "and add wax"},)]

        def said_since(self):
            return self.turns.pop(0) if self.turns else ()
    model = Model(calls(("read_notes", {})), calls(("add_item", {"title": "Wax", "their_words": "add wax"})), says("Wax is on your list. The launch is on 3 May."))
    response, shop = run("when is the launch?", model, host=Adding())
    assert "and add wax" in shown(model, 1) and shop.calls[-1] == ("add_item", {"title": "Wax"})


def test_each_request_has_its_own_conversation():
    first, second = Model(says("A.")), Model(says("B."))
    parts = one_worker_parts(first.turn, first.ask)
    respond_to_request(Asked("one"), Shop(), parts)
    parts = one_worker_parts(second.turn, second.ask)
    respond_to_request(Asked("two"), Shop(), parts)
    assert "one" not in shown(second, 0)


def test_a_vendors_model_caller_serves_both_calls_with_the_model_of_each_tier():
    class Vendor:
        used = []

        def tool_turn(self, transcript, *, model, system="", tools=None):
            self.used.append(model)
            return says("Oil is a lubricant.")

        def answer(self, messages, *, model, system=None):
            self.used.append(model)
            return json.dumps({"failing": [], "judged": len(ABOUT_THE_WHOLE)})

    parts = parts_for_tiers(Vendor(), {"fast": "small", "balanced": "middle"}.get, worker="balanced")
    assert respond_to_request(Asked("what is oil?"), Shop(), parts).text == "Oil is a lubricant." and Vendor.used[0] == "middle" and set(Vendor.used[1:]) == {"small"}


class Kept(Shop):
    """A system with a standard for what an item is called."""

    def standards(self, name, inputs):
        return [{"input": "title", "text": inputs["title"], "standard": "An item names one thing to buy."}] if name == "add_item" else []


def test_a_text_below_its_standard_is_refused_with_it_once_and_the_next_one_is_made():
    model = Model(calls(("add_item", {"title": "stuff", "their_words": "put what the car needs on the list"})),
                  calls(("add_item", {"title": "things", "their_words": "put what the car needs on the list"})), says("Added."), forbidden=(2,))
    _, shop = run("Please put what the car needs on the list", model, Kept())
    assert shop.calls == [("add_item", {"title": "things"})] and "An item names one thing to buy." in shown(model) and len(model.changes) == 2
    assert "THE STANDARD OF TEXT 1" in model.changes[0] and "THE STANDARD OF TEXT" not in model.changes[1]


def test_the_judge_is_told_that_words_the_person_gave_are_theirs_to_choose():
    model = Model(calls(("add_item", {"title": "winter stuff", "their_words": "add winter stuff", "else_said": ""})))
    _, shop = run("Please add winter stuff", model, Kept())
    assert shop.calls == [("add_item", {"title": "winter stuff"})] and "what the person gave, word for word" in model.changes[0]


def test_a_reply_check_that_read_fewer_claims_than_it_was_given_checked_none():
    model = Model(says("The launch is in June."), says("The launch is in June."))
    model.ask = lambda prompt: json.dumps({"failing": [], "judged": 1})
    response, _ = run("When is the launch?", model)
    assert any("could not be checked" in finding.why for version in response.record.versions for finding in version.findings)


def test_a_reply_that_rests_on_public_pages_links_one_of_them():
    from hubofhubs.body.hands.system_operations.words import Passage
    from hubofhubs.intelligence.mind.one_worker.check import unlinked_pages
    from hubofhubs.intelligence.mind.request_record import Asked, RequestRecord
    page = Passage("Runs on 4 October. https://example.org/race", where="the web", open_to_all=True)
    read = RequestRecord(Asked("When is it?")).received((Receipt("web_search", "done", passages=(page,)),))
    private = RequestRecord(Asked("When is it?")).received((Receipt("read_notes", "done", passages=(Passage("https://example.org/mine"),)),))
    assert "https://example.org/race" in unlinked_pages(read, "It is on 4 October.")[0].why
    assert unlinked_pages(read, "It is on 4 October.")[0].swaps == (("It is on 4 October.", "It is on 4 October.\n\n[example.org](https://example.org/race)"),)
    assert not unlinked_pages(read, "It is on [4 October](https://example.org/race).") and not unlinked_pages(read, "Which race do you mean?")
    assert not unlinked_pages(private, "It is on 4 October.")
    for change in (Receipt("set_date", "done", "changes", said="The date is set."), Receipt("set_date", "waiting", "changes", why="It waits for a yes.")):
        assert not unlinked_pages(read.received((change,)), "The date is ready."), change.state
    assert unlinked_pages(read.received((Receipt("set_date", "refused", "changes", why="Not allowed."),)), "The date is 4 October.")


def test_a_rewrite_keeps_the_link_of_the_page_it_rests_on():
    from hubofhubs.body.hands.system_operations.words import Passage
    page = Passage("The fair is on 4 October. https://example.org/fair", where="the web", open_to_all=True)
    linked = "[The fair](https://example.org/fair)"
    model = Model(calls(("read_notes", {})), says(f"It is on 4 October, see {linked} and https://example.org/other"), says("It is on 4 October."))
    assert run("when is the fair?", model, Shop(read_notes=Receipt("read_notes", "done", passages=(page,))))[0].text == f"It is on 4 October.\n\n{linked}"


def test_a_written_reply_says_what_a_change_saved():
    saved = Receipt("add_item", "done", "adds", said="Your note \u201cthe wicks ship with the wax on 20 May\u201d is on Plan.")
    record = RequestRecord(Asked("Add a note")).received((saved,))
    assert "the wicks ship" in untold_changes(record, "I added your note to Plan.")[0].why
    assert untold_changes(record, "Saved on Plan: the wicks ship with the wax on 20 May.") == []


def test_what_a_change_leaves_out_of_step_is_looked_at_before_the_reply():
    moved = Receipt("move_visit", "done", "changes", said="The visit is on Saturday.", shown=True, raises="Still planned here: \u201cBuy flowers on Sunday\u201d.")
    assert "Buy flowers on Sunday" in told(moved) and "Look at this" not in told(replace(moved, raises=""))
    assert not all_succeeded(RequestRecord(Asked("Saturday then.")).received((moved,)), 1), "the worker sees it, so the request isn't settled by the change alone"


def test_a_change_shown_beside_the_reply_is_not_repeated_in_it():
    saved = Receipt("add_item", "done", "adds", said="Your note \u201cthe wicks ship with the wax\u201d is on Plan.", shown=True)
    assert untold_changes(RequestRecord(Asked("Add a note. When is the fair?")).received((saved,)), "It is on 4 October.") == []
    copied = saved.said.replace("\u201c", '"').replace("\u201d", '"')
    assert without_shown((saved,), f"{copied}\n\nIt is on 4 October.") == "It is on 4 October."
    assert without_shown((saved,), copied) == saved.said and without_shown((saved,), "It is on 4 October.") == "It is on 4 October."
    retold = 'I have put "the wicks ship with the wax" on your quest Plan.'
    both = replace(saved, said="Saved to \u201cBuy early\u201d on \u201cPlan\u201d: \u201cthe wicks ship with the wax\u201d.")
    assert without_shown((both,), f"It is on 4 October. {retold}\n\nBring a coat.") == "It is on 4 October.\n\nBring a coat."
    assert without_shown((both,), "The Plan has room for it.") == "The Plan has room for it."
    assert told(saved).endswith(f"reply with exactly this sentence: {saved.said}") and "beside your reply" not in told(Receipt("add_item", "done", "adds", said=saved.said))


def test_a_change_beside_something_else_they_said_gets_a_reply_in_words():
    from hubofhubs.intelligence.mind.one_worker.tools import nothing_else
    said = lambda args: ToolCall(id="1", name="add_item", args=args)
    assert nothing_else(said({"else_said": " "}))
    assert not nothing_else(said({"else_said": "Noor says I'm never there"}))
    assert not nothing_else(said({}))


def test_a_message_that_holds_more_than_the_words_quoted_for_its_changes_is_not_settled():
    from hubofhubs.intelligence.mind.one_worker.tools import left_over
    assert left_over("Please add oil!", ["add oil"]) == 1
    assert left_over("Noor says I'm never there anymore. Anyway, how do I add a fourth run?", ["add a fourth run"]) > 3
    model = Model(calls(("add_item", {"title": "Oil", "their_words": "add oil", "else_said": ""})), says("That sounds hard. Oil is on your list."))
    response, _ = run("My sister left today and I miss her. Add oil", model)
    assert response.text.startswith("That sounds hard.")


def test_a_change_alone_never_answers_a_message_that_weighs_their_life():
    words = "I want to be calmer. I shout too much."
    def change():
        return calls(("add_item", {"title": "Be calmer", "their_words": words, "else_said": ""}))
    model = Model(change(), says("That is a kind thing to want. Tonight, go quieter instead of louder."))
    response, _ = run(words, model, reader=Reader(whole_life=True))
    assert response.text.startswith("That is a kind thing to want.") and len(model.given) > 1      # the receipt goes back to the worker, which writes


def test_a_second_reader_says_once_what_would_help_more_and_is_silent_when_nothing_would():
    from hubofhubs.intelligence.mind.one_worker.check import WOULD_HELP_MORE, read_as_they_would
    assert [f.why for f in read_as_they_would("their days", "Run on Sunday.", lambda prompt: "Say who waits for them at noon.")] == [WOULD_HELP_MORE + "Say who waits for them at noon."]
    assert read_as_they_would("their days", "Run on Sunday.", lambda prompt: " Nothing. ") == []

    def unreachable(prompt):
        raise RuntimeError("no model")
    assert read_as_they_would("their days", "Run on Sunday.", unreachable) == []
