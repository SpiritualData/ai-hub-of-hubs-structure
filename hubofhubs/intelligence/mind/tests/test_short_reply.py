"""The short turns: what is judged short, the writer's structured report that the material is not enough, and the read choice."""
import json

from hubofhubs.api import ReadsChosen, acknowledge, answer_from_material, choose_reads, short_path_of
from hubofhubs.intelligence.mind.response_writer.short_reply import broken_form, copied, form_asked_for, parse_material_answer, unheld_risks
from hubofhubs.intelligence.mind.response_writer.second_reading import Fault


class Provider:
    def __init__(self, reply):
        self.reply, self.calls = reply, []

    def answer(self, messages, model=None, system=None, **kw):
        self.calls.append((messages[-1]["content"], system))
        return self.reply


def test_only_a_path_that_reads_and_a_choice_that_only_reads_make_an_account_read():
    assert short_path_of("no_action", None) == "no_action"
    assert short_path_of("account_read", True) == short_path_of("quick_operation", True) == short_path_of("ask_first", True) == short_path_of("direct_reply", True) == short_path_of("web_search", True) == "account_read"
    assert short_path_of("product_docs", False) == short_path_of("product_docs", None) == "account_read"      # the documentation is read; an order beside the question is the writer's to find
    assert short_path_of("quick_operation", False) == short_path_of("account_read", None) == short_path_of("external_environment", True) == ""


def test_a_message_that_asks_for_nothing_is_one_call_under_the_callers_rules():
    provider = Provider("Glad to.")
    assert acknowledge(provider, message="ok thx", rules="VOICE", model=None) == "Glad to."
    assert len(provider.calls) == 1 and provider.calls[0][1].startswith("VOICE")


def test_the_writer_answers_from_the_material():
    provider = Provider('{"enough": true}\nFridays.')
    answer = answer_from_material(provider, message="when?", material="Ana: Fridays", rules="VOICE", model=None, today="2030-01-02")
    assert answer.enough and answer.text == "Fridays."
    assert "Ana: Fridays" in provider.calls[0][0] and "2030-01-02" in provider.calls[0][0]


def test_the_writer_reports_what_is_missing_by_a_field():
    answer = answer_from_material(Provider('{"enough": false, "missing": "her hours"}'), message="hours?", material="x", rules="", model=None, today="2030-01-02")
    assert not answer.enough and answer.text == "" and answer.missing == "her hours"


def test_the_read_choice_names_its_reads_and_says_whether_reading_is_enough():
    catalogue = "- search(text): search"
    reads = [{"name": "search", "args": {"text": "Ana"}}]
    chosen = choose_reads(lambda prompt: json.dumps({"only_reads": True, "reads": reads}), "when can Ana?", catalogue)
    assert chosen.only_reads and chosen.reads == reads
    assert choose_reads(lambda prompt: json.dumps({"only_reads": False, "reads": reads}), "add Ana", catalogue) == ReadsChosen(False, reads, only_told=False)
    assert choose_reads(lambda prompt: json.dumps({"only_reads": True, "reads": []}), "how many?", catalogue).reads == []
    assert choose_reads(lambda prompt: "not json", "x", catalogue) is None


def test_the_read_choice_prompt_is_bounded():
    seen = []
    choose_reads(lambda prompt: seen.append(prompt) or "{}", "m" * 100000, "c" * 100000, context="h" * 100000, conversation="t" * 100000)
    assert len(seen[0]) < 25000


def test_a_reply_that_is_a_tool_call_is_not_a_reply():
    call = 'I will look.\n<invoke name="get_team_rundown">\n</invoke>'
    assert not answer_from_material(Provider(call), message="x", material="", rules="", model=None, today="2030-01-02").enough
    assert acknowledge(Provider(call), message="ok", rules="", model=None) == ""


def test_a_decline_and_a_question_say_what_the_reply_is():
    assert short_path_of("decline", False) == short_path_of("decline", None) == "decline"
    assert short_path_of("ask_first", False) == "ask_first" and short_path_of("ask_first", True) == "account_read"
    provider = Provider('{"enough": true}\nNo.')
    answer_from_material(provider, message="x", material="", rules="", model=None, today="2030-01-02", path="decline")
    assert "should not or cannot be done" in provider.calls[0][1]


def test_an_account_read_with_reads_chosen_is_taken_when_the_read_choice_doubts_it():
    assert short_path_of("account_read", False, 2) == "account_read"
    assert short_path_of("account_read", False, 0) == short_path_of("direct_reply", False, 0) == "" and short_path_of("direct_reply", False, 2) == "account_read"


def test_a_question_path_gives_way_only_when_the_material_settles_it_and_a_one_line_reply_is_kept():
    ask = lambda reply: answer_from_material(Provider(reply), message="x", material="", rules="", model=None, today="2030-01-02", path="ask_first")
    assert ask('{"settled": false}\nWhich one?').text == "Which one?"
    assert not ask('{"settled": true, "meant": "archive it"}').enough
    assert ask('{"enough": true, "answer": "Archive or delete?"}').text == "Archive or delete?"


def test_a_verdict_is_the_reply_with_how_it_stands_and_the_one_change():
    raw = '{"enough": true, "limits": [], "verdict": "Behind.", "standing": "3 of 5 days.", "one_change": "Do one today."}\nMore words.'
    assert parse_material_answer(raw).text == "Behind. 3 of 5 days.\n\nDo one today."


def test_a_message_of_judgment_gets_one_form_and_every_other_message_the_plain_line():
    from hubofhubs.intelligence.mind.response_writer.short_reply import JUDGED_KINDS, form_of
    from hubofhubs.intelligence.subconscious.focus_context.choose_reads import KINDS_ASKED
    assert set(JUDGED_KINDS) == set(KINDS_ASKED) - {"next", "text", "said", "lacks", "if_so"}
    assert all('"gist"' not in form_of("account_read", kind) for kind in JUDGED_KINDS)
    assert '"gist"' in form_of("account_read") and '"written_to"' in form_of("account_read", "text") and '"written_to"' not in form_of("account_read", "next") and "one line of JSON" in form_of("ask_first")


def test_a_question_back_is_the_question_alone():
    assert parse_material_answer('{"settled": false, "question": "Archive it or mark it complete?"}\nNote that more is open.').text == "Archive it or mark it complete?"


def test_a_question_of_judgment_is_told_even_when_the_read_choice_doubts_it():
    said = lambda asks: choose_reads(lambda prompt: json.dumps({"only_reads": False, "asks": asks, "reads": []}), "what would you try?", "")
    assert said("try").only_reads and not said("next").only_reads and not said("other").only_reads


def test_a_text_to_write_is_told_when_the_path_says_it_is_answered_in_the_reply():
    doubted = ReadsChosen(False, [], "text")
    assert doubted.tells("direct_reply") and not doubted.tells("quick_operation") and not ReadsChosen(False, []).tells("direct_reply")


def test_a_choice_that_answered_the_message_is_asked_for_once_more():
    from hubofhubs.intelligence.subconscious.focus_context.choose_reads import choose_reads
    said = iter(["The market is on Saturday.", '{"only_reads": true, "asks": "other", "reads": []}'])
    chosen = choose_reads(lambda prompt: next(said), "what did we decide?", "- open_goals(): goals")
    assert chosen is not None and chosen.only_reads
    assert choose_reads(lambda prompt: "Saturday.", "what did we decide?", "- open_goals(): goals") is None


def test_not_enough_that_names_nothing_missing_is_the_reply_written_after_it():
    from hubofhubs.intelligence.mind.response_writer.short_reply import parse_material_answer
    kept = parse_material_answer('{"enough": false, "found": "the link is not found"}\nThat link could not be opened. Paste the text here.')
    assert kept.enough and kept.text == "That link could not be opened. Paste the text here."
    assert not parse_material_answer('{"enough": false, "missing": "the due day"}\nIt is due soon.').enough
    assert not parse_material_answer('{"enough": false}').enough


def test_a_judged_reply_that_breaks_its_form_is_named_and_written_once_more():
    from hubofhubs.intelligence.mind.response_writer import short_reply
    good = '{"enough": true, "verdict": "You are behind on the sub-50 10K because running is paused.", "standing": "Three days logged. The last time was 54:10.", "one_change": "Swim until 1 January."}'
    bad = good.replace("because running is paused", "at 54:10").replace("The last time", "None since. The last time")
    assert short_reply.broken_form(good, "going") == [] and short_reply.broken_form(good, "") == []
    assert len(short_reply.broken_form(bad, "going")) == 2
    given = []

    class Writer:
        def answer(self, messages, **kwargs):
            given.append(messages[0]["content"])
            return bad if len(given) == 1 else good

    said = short_reply.answer_from_material(Writer(), message="how is it going?", material="records", rules="", model="m", today="2026-12-24", asks="going")
    assert len(given) == 2 and "holds a figure or a date" in given[1] and "Swim until 1 January." in said.text and "None since" not in said.text


def test_a_fault_found_on_the_second_reading_is_put_right_once_and_a_failed_reading_changes_nothing():
    from hubofhubs.intelligence.mind.response_writer import short_reply
    given = []

    class Writer:
        def answer(self, messages, **kwargs):
            given.append(messages[0]["content"])
            return '{"enough": true}\n' + ("The launch moved to 20 January." if len(given) == 1 else "The delivery moved to 20 January.")

    def written(check):
        given.clear()
        return short_reply.answer_from_material(Writer(), message="what next?", material="The delivery moved to 20 January.", rules="", model="m", today="2026-12-24", check=check).text

    def fault(prompt):
        return '{"asks": [{"part": "what next", "answered": true}], "wrong": [{"reply_says": "The launch moved", "material_says": "The delivery moved"}]}'

    def broken(prompt):
        raise RuntimeError("no model")

    assert written(fault) == "The delivery moved to 20 January." and len(given) == 2
    assert written(lambda prompt: '{"asks": [], "wrong": []}') == "The launch moved to 20 January." and len(given) == 1
    assert written(broken) == written(lambda prompt: "no json") == written(None) == "The launch moved to 20 January."
    invented = '{"asks": [], "wrong": [{"reply_says": "The launch moved", "material_says": "No record mentions a launch"}]}'
    assert written(lambda prompt: invented) == "The launch moved to 20 January." and len(given) == 1        # words that stand nowhere in the material show nothing


def test_the_second_reader_is_shown_all_the_writer_was_shown():
    from hubofhubs.intelligence.mind.response_writer.second_reading import faults_in
    shown = []
    faults_in(lambda prompt: shown.append(prompt) or "{}", message="m", reply="r", material="a line of records\n" * 3000 + "The physio said no running.", today="t")
    assert "The physio said no running." in shown[0]


def test_a_figure_of_the_aim_may_stand_in_the_verdict():
    from hubofhubs.intelligence.mind.response_writer.short_reply import broken_form
    assert broken_form('{"enough": true, "aim": "Speak on 5 days a week", "verdict": "Not yet: below the 5 days a week."}', "going") == []
    assert broken_form('{"enough": true, "aim": "Speak on 5 days a week", "verdict": "Not yet: 2 of 5 days."}', "going")


def test_a_word_that_could_mean_two_things_is_asked_about_and_a_question_of_use_is_answered():
    from hubofhubs.intelligence.mind.response_writer.short_reply import broken_form
    assert broken_form('{"vague": "clear it out", "settled": false, "told": "It is still open."}', "")
    assert broken_form('{"vague": "clear it out", "settled": false, "question": "Close it or archive it?"}', "") == []
    assert broken_form('{"vague": "", "settled": false, "told": "It is still waiting."}', "") == []
    assert broken_form('{"enough": true, "asks_if_it_works": "actually working", "shows": ""}', "going")
    assert broken_form('{"enough": true, "asks_if_it_works": "", "shows": ""}', "going") == []


def test_what_only_they_can_give_is_asked_for_and_a_time_elsewhere_is_worked_out():
    from hubofhubs.intelligence.mind.response_writer.short_reply import broken_form, clock_note
    assert "the receipt" in broken_form('{"only_they": "the receipt", "settled": false, "told": "Nothing was added."}', "")[0]
    assert broken_form('{"only_they": "", "settled": false, "told": "It is still waiting."}', "") == []
    assert "19:30" in clock_note("dubai calls at 6pm", "2026-12-25T00:01:59+05:30") and clock_note("dubai calls at 6pm", "1 May") == ""


def test_a_question_back_is_one_sentence_and_the_measure_is_said_whole():
    from hubofhubs.intelligence.mind.response_writer import short_reply
    asked = {"vague": "clear", "settled": False, "question": "Archive it, or delete it?"}
    assert short_reply.broken_form(json.dumps(asked), "") == []
    assert short_reply.parse_material_answer(json.dumps(dict(asked, question="I can't do that here. Archive it, or delete it?"))).text == "Archive it, or delete it?"
    assert "more than the question" in short_reply.broken_form(json.dumps(dict(asked, question="Archive it? Or delete it?")), "")[0]
    going = {"enough": True, "measure": "20 minutes, 5 days a week", "standing": "You did it on 2 of the last 7 days, last on 20 Dec.", "asked": "The quest asks for 5 days a week."}
    assert "20 minutes, 5 days a week" in short_reply.broken_form(json.dumps(going), "going")[0]
    assert short_reply.broken_form(json.dumps(dict(going, asked="The quest asks for 20 minutes on 5 days a week.")), "going") == []


def test_a_count_is_said_with_the_log_it_comes_from():
    from hubofhubs.intelligence.mind.response_writer.short_reply import broken_form
    form = {"enough": True, "counted_in": "Run Log", "standing": "You logged running on 3 of the last 7 days."}
    assert "Run Log" in broken_form(json.dumps(form), "going")[0]
    assert broken_form(json.dumps(dict(form, standing="Your Run Log holds 3 of the last 7 days.")), "going") == []


def test_a_vague_request_is_settled_only_by_words_that_were_said():
    from hubofhubs.intelligence.mind.response_writer.short_reply import settled_by_nothing
    said = "Assistant: Shall I archive the quest or delete it?\nPerson: archive it when I say I am done"
    assert settled_by_nothing('{"settled": true, "settled_by": "", "meant": "clear it out"}', said)
    assert settled_by_nothing('{"settled": true, "settled_by": "delete it when I say I am done", "meant": "delete it"}', said)
    assert not settled_by_nothing('{"settled": true, "settled_by": "archive it when I say I am done", "meant": "archive it"}', said)
    assert not settled_by_nothing('{"settled": false, "question": "Which one?"}', said)


def test_a_statement_is_written_again_as_a_question_when_their_word_is_open():
    from hubofhubs.intelligence.mind.response_writer import short_reply
    replies = ['{"vague": "", "settled": false, "told": "Nothing was changed."}', '{"vague": "clear", "settled": false, "question": "Archive it, or delete it?"}']
    prompts = []

    class Provider:
        def answer(self, messages, **_):
            prompts.append(messages[0]["content"])
            return replies[len(prompts) - 1]
    answer = short_reply.answer_from_material(Provider(), message="clear it out", material="A goal.", rules="", model=None, today="1 May", path=short_reply.ASK_FIRST, open_word="clear out")
    assert answer.text == "Archive it, or delete it?" and len(prompts) == 2 and "clear out" in prompts[0]


def test_a_step_of_the_list_a_reply_follows_is_never_left_out():
    from hubofhubs.intelligence.mind.response_writer.reply_from_reads import reply_from_reads, skipped_steps
    page = "How to\n1. **Start.** Tap **Add trial**.\n2. **Link it:** tap **Choose data**.\n3. **Live it:** do it.\n4. **Read:** tap **Show result**.\n\nMore."
    short = "1. Tap **Add trial**.\n2. Do it.\n3. Tap **Show result**."
    assert skipped_steps(short, [page]) == ["**Link it:** tap **Choose data**."]
    assert skipped_steps(short + "\n4. Tap **Choose data**.", [page]) == [] and skipped_steps("Tap **Add trial**, later **Show result**.", [page]) == []
    assert skipped_steps("1. Tap **Other**.\n2. Tap **Add trial**.", [page]) == []
    prompts = []

    class Provider:
        def answer(self, messages, **_):
            prompts.append(messages[0]["content"])
            return short if len(prompts) == 1 else "whole"
    assert reply_from_reads(Provider(), message="how?", reads=[{"text": page}], rules="", model=None) == "whole" and "Choose data" in prompts[1]


def test_how_it_stands_is_one_sentence_when_the_whole_was_already_said():
    from hubofhubs.intelligence.mind.response_writer.short_reply import broken_form
    head = '{"enough": true, "standing": "Two of seven days. Nothing since Monday.", "asks_if_it_works": ""}'
    assert broken_form(head, "going") == [] and "at most 1" in broken_form(head, "going", opened=True)[0]


def test_a_step_the_records_do_not_name_is_written_again():
    from hubofhubs.intelligence.mind.response_writer.short_reply import answer_from_material
    form = '{"enough": true, "verdict": "You are behind.", "action_from": "cycling and swimming only", "one_change": "%s"}'
    replies = [form % "What matters most now is booking a check.", form % "What matters most now is cycling today."]
    prompts, asked = [], []

    class Provider:
        def answer(self, messages, **_):
            prompts.append(messages[0]["content"])
            return replies[len(prompts) - 1]

    def check(prompt):
        asked.append(prompt)
        return '{"tells": "book a check", "words": "", "named": false}'
    answer = answer_from_material(Provider(), message="how is it going?", material="No running, cycling and swimming only.", rules="", model=None, today="1 May", asks="going", check=check)
    assert "cycling today" in answer.text and len(asked) == 1 and "book a check" in prompts[1]


def test_a_form_without_its_closing_brace_is_read_and_one_that_cannot_be_read_is_written_again():
    from hubofhubs.intelligence.mind.response_writer.short_reply import answer_from_material, parse_material_answer
    assert parse_material_answer('{"enough": true, "verdict": "On track."').text == "On track."
    replies = ['{"enough": true, "gist": "x")\n\nHere it is.', '{"enough": true, "gist": "x"}\n\nHere it is.']
    prompts = []

    class Provider:
        def answer(self, messages, **_):
            prompts.append(messages[0]["content"])
            return replies[len(prompts) - 1]
    assert answer_from_material(Provider(), message="m", material="", rules="", model=None, today="1 May").text == "Here it is." and len(prompts) == 2


def test_a_faulty_aside_is_left_out_and_a_faulty_answer_is_written_again():
    from hubofhubs.intelligence.mind.response_writer.second_reading import Fault, faults_in
    from hubofhubs.intelligence.mind.response_writer.short_reply import without_aside
    reply = "About 3 weeks (21 days) are left. It moved from 31 December, so you have three extra weeks.\n\nRest until 1 January."
    aside = Fault.in_words("wrong", "so you have three extra weeks")
    assert without_aside(reply, [aside]) == "About 3 weeks (21 days) are left.\n\nRest until 1 January."
    assert without_aside(reply, [Fault.in_words("wrong", "About 3 weeks (21 days) are left")]) == ""
    assert without_aside(reply, [aside, Fault("it does not answer this part of the message: which race")]) == ""
    looked = "I can't mark them complete. No orders have come in yet. Nothing was changed."
    assert without_aside(looked, [Fault.in_words("unread", "No orders have come in yet.", unread=True)]) == "I can't mark them complete. Nothing was changed."
    assert without_aside(looked, [Fault.in_words("wrong", "No orders have come in yet.")]) == ""
    assert without_aside("Plan:\n- Run on Monday.", [Fault.in_words("wrong", "Run on Monday")]) == ""
    said = json.dumps({"asks": [], "wrong": [], "looked": [{"reply_says": "Nothing on your calendar conflicts.", "read_shows": ""}, {"reply_says": "Nothing is waiting for you.", "read_shows": "No open asks"}]})
    found = faults_in(lambda prompt: said, message="when is that", reply="It is at 7:30 pm. Nothing on your calendar conflicts. Nothing is waiting for you.", material="No open asks", today="1 May")
    assert len(found) == 1 and found[0].quoted == "Nothing on your calendar conflicts."


def test_what_did_not_arrive_is_said_before_it_is_asked_for():
    from hubofhubs.intelligence.mind.response_writer.short_reply import parse_material_answer
    assert parse_material_answer('{"settled": false, "question": "Can you send it again?", "did_not_come": "No receipt came with your message."}').text == "No receipt came with your message. Can you send it again?"


def test_a_count_over_the_last_days_is_not_told_as_this_week():
    from hubofhubs.intelligence.mind.response_writer.short_reply import right_window
    counted = "Speaking (habit): logged on 2 of the last 7 days (Sat 19 Dec, Mon 21 Dec)"
    assert right_window("Practise today, because only 2 of the 5 days were logged this week.", counted) == "Practise today, because only 2 of the 5 days were logged in the last 7 days."
    kept = "The goal to speak five days this week is due on Sunday."
    assert right_window(kept, counted) == kept and right_window("Logged twice this week.", "") == "Logged twice this week."


def test_a_writer_that_calls_something_missing_after_everything_was_read_writes_again():
    replies = ['{"enough": false, "missing": "a working link"}', '{"enough": true}\nThe link would not open. Paste the text here.']
    provider = Provider("")
    provider.answer = lambda *a, **kw: replies.pop(0)
    answer = answer_from_material(provider, message="read this link", material="404", rules="", model=None, today="2030-01-02", all_read=True)
    assert answer.enough and answer.text.startswith("The link would not open")


# A reply on what is behind is made of matters, each beside the words it is taken from.
BEHIND_MATERIAL = "Goal: Run one tempo session (due 2026-12-27)\nLaunch budget: cap 2,000 USD\nLaunch Expenses: totals 2340 USD"

def behind_form(*risks):
    return json.dumps({"enough": True, "limits": [], "spent": "", "at_risk": [{"from": f, "say": s} for f, s in risks], "verdict": "You are behind on two things."})


def test_the_matters_are_read_after_the_verdict():
    raw = behind_form(("Launch budget: cap 2,000 USD; totals 2340 USD", "Deal with the launch budget first: 2,340 USD is spent of 2,000 USD."), ("Run one tempo session (due 2026-12-27)", "One tempo session is due 27 Dec."))
    assert broken_form(raw, "behind") == []
    assert parse_material_answer(raw).text == "You are behind on two things.\n\nDeal with the launch budget first: 2,340 USD is spent of 2,000 USD.\n\n- One tempo session is due 27 Dec."


def test_a_figure_or_words_the_material_does_not_hold_are_a_fault():
    assert unheld_risks(json.loads(behind_form(("Run one tempo session", "Your long run is due 29 Dec."))), BEHIND_MATERIAL)
    assert unheld_risks(json.loads(behind_form(("Your plumber is booked", "Your plumber is booked."))), BEHIND_MATERIAL)
    assert not unheld_risks(json.loads(behind_form(("Run one tempo session", "One tempo session is due 27 Dec."))), BEHIND_MATERIAL)


def test_words_the_material_does_not_hold_are_not_copied():
    assert copied("Run one tempo session (due 2026-12-27)", BEHIND_MATERIAL)
    assert not copied("Your plumber is booked for Tuesday", BEHIND_MATERIAL)


def test_a_thing_that_only_starts_later_is_no_condition():
    reads = [{"name": "notes", "args": {}}]

    def chosen(later):
        return choose_reads(lambda prompt: json.dumps({"only_reads": False, "starts_later": later, "asks": "if_so", "reads": reads}), "set it up once the ban is over", "notes: the notes")
    assert chosen(True).asks == "" and not chosen(True).only_reads
    assert chosen(False).asks == "if_so" and chosen(False).only_reads


def test_an_order_to_change_something_is_not_answered_by_reading():
    message = "Check my log, then add a weekly goal that fits."
    ordered = Provider('{"to_change": "add a weekly goal", "enough": false}')
    answer = answer_from_material(ordered, message=message, material="log", rules="", model=None, today="2030-01-02", may_change=True)
    assert not answer.enough and answer.to_change == "add a weekly goal" and len(ordered.calls) == 1
    only_asks = answer_from_material(Provider('{"to_change": "", "enough": true}\nHere it is.'), message="What could I add?", material="log", rules="", model=None, today="2030-01-02", may_change=True)
    assert only_asks.enough and only_asks.text == "Here it is."
    plain = Provider('{"enough": true}\nHere it is.')
    answer_from_material(plain, message=message, material="log", rules="", model=None, today="2030-01-02")
    assert "to_change" not in plain.calls[0][0]


def test_a_moment_of_their_day_nobody_told_of_is_written_again():
    form = '{"enough": true, "limits": [], "follows": "%s", "change": "c", "one_change": "Ten minutes at that moment.", "care": "", "why": "w"}'
    for follows, calls in (("evening coffee", 2), ("after dinner", 1), ("", 1)):
        provider = Provider(form % follows)
        answer_from_material(provider, message="what would you try?", material="I read after dinner", rules="", model=None, today="2030-01-02", asks="try")
        assert len(provider.calls) == calls, follows


def test_what_is_offered_instead_rests_on_words_of_the_records():
    for fact, calls in (("Nothing was changed", 2), ("the shipment moved to 20 Jan", 1)):
        provider = Provider('{"enough": true, "offer_rests_on": "%s", "offer": "o"}\nI will not. Nothing was changed.' % fact)
        answer = answer_from_material(provider, message="mark it all done", material="Note: the shipment moved to 20 Jan.", rules="", model=None, today="2030-01-02", path="decline")
        assert len(provider.calls) == calls and answer.text == "I will not. Nothing was changed."


def test_a_range_of_days_is_told_whole():
    material = "Book the plumber (due 27 December). The plumber can only come 26-28 Dec. Logged 2030-12-22."
    risk = lambda say: {"at_risk": [{"from": "Book the plumber (due 27 December); The plumber can only come 26-28 Dec", "say": say}]}
    assert "26-28 Dec" in unheld_risks(risk("Book the plumber before 27 December, the only window they can come."), material)[0]
    assert unheld_risks(risk("Book the plumber by 27 December: they can only come 26 to 28 December."), material) == []
    assert unheld_risks({"at_risk": [{"from": "Logged 2030-12-22", "say": "Your last entry was 22 December."}]}, material) == []


def test_a_date_of_another_matter_is_not_this_ones():
    material = "Chapter: draft it (due 31 December)\n- The deadline moved from 7 Feb to 26 Jan\nRun: time trial (due 3 January)\n- 2030-12-22, sharp pain in my knee, no running for 10 days"
    risk = lambda words, say: {"at_risk": [{"from": words, "say": say}]}
    assert unheld_risks(risk("The deadline moved from 7 Feb to 26 Jan", "The deadline is now 26 Jan, so the 3 January goals must hold."), material)
    assert unheld_risks(risk("sharp pain in my knee, no running for 10 days", "Your knee pain on 22 December means no running for 10 days."), material) == []


def test_a_passed_limit_is_told_when_the_reply_leaves_it_out():
    from hubofhubs.intelligence.mind.response_writer.short_reply import passed_caps, with_passed_caps
    material = "Budget cap is 2,000 USD.\nExpenses: 7 entries; totals over all entries: Amount USD 2340\nFood cap is 300 USD.\nFood: Amount USD 120"
    over = {"cap": "Budget cap is 2,000 USD", "used": "totals over all entries: Amount USD 2340", "say": "You spent 2,340 USD against a cap of 2,000 USD."}
    under = {"cap": "Food cap is 300 USD", "used": "Amount USD 120", "say": "Food is at 120 of 300 USD."}
    invented = {"cap": "Travel cap is 500 USD", "used": "Amount USD 900", "say": "Travel is at 900 of 500 USD."}
    passed = passed_caps(lambda prompt: json.dumps({"caps": [over, under, invented]}), message="am I behind?", material=material)
    assert passed == [over["say"]]
    assert with_passed_caps("Yes.\n\nDeal with the leak first.\n\n- Call Ana.", passed).endswith(f"- Call Ana.\n- {over['say']}")
    assert with_passed_caps("Yes, you spent 2340 USD of 2000.", passed) == "Yes, you spent 2340 USD of 2000."
    assert passed_caps(lambda prompt: "no JSON", message="", material=material) == []


def test_the_opening_of_a_reply_on_what_is_behind_names_no_matter():
    raw = {"enough": True, "at_risk": [], "verdict": "Yes, on a few things."}
    assert broken_form(json.dumps(raw), "behind") == []
    assert broken_form(json.dumps({**raw, "verdict": "Yes, you are behind on the pace of the run and the language quest has no entry since Monday"}), "behind")
    assert broken_form(json.dumps({**raw, "verdict": "No, 3 goals are open."}), "behind")


def test_a_form_asked_for_earlier_is_held_only_in_their_own_words():
    before = "user: for the rest of this chat just the number, nothing else\nassistant: 12"
    assert form_asked_for(lambda _: '{"words": "just the number, nothing else"}', message="and in May?", conversation=before) == "just the number, nothing else"
    assert form_asked_for(lambda _: '{"words": "answer in rhyme"}', message="and in May?", conversation=before) == ""
    assert form_asked_for(lambda _: '{"words": "just the number", "taken_back": "talk normally"}', message="talk normally: and in May?", conversation=before) == ""
    assert form_asked_for(lambda _: '{"words": ""}', message="and in May?", conversation=before) == form_asked_for(lambda _: "no idea", message="and in May?", conversation=before) == ""
    assert form_asked_for(lambda _: 1 / 0, message="hello", conversation=" ") == ""
    provider = Provider('{"enough": true}\n14')
    answer_from_material(provider, message="and in May?", material="May: 14", rules="", model=None, today="2030-06-02", asked_form="just the number, nothing else")
    assert '"just the number, nothing else"' in provider.calls[0][0]


def day_reply(blocks, text="A plan.\n\n[DAY]\n\nNothing is saved.", **head):
    return parse_material_answer(json.dumps({"limits": [], "day": [dict(zip(("time", "what", "kind", "stopped_by"), block)) for block in blocks], "enough": True, **head}) + "\n" + text).text


def test_a_planned_day_always_has_an_open_hour_between_its_things():
    fixed = [("09:00-10:00", "Call", "fixed"), ("12:30-13:30", "Lunch", "fixed")]
    said = day_reply([*fixed, ("10:00-12:30", "Write", "work"), ("13:30-17:00", "Read", "work"), ("17:00-18:00", "Concert", "fixed")])
    assert said == "A plan.\n\n- 09:00-10:00: Call\n- 10:00-12:30: Write\n- 12:30-13:30: Lunch\n- 13:30-16:00: Read\n- 16:00-17:00: Open time\n- 17:00-18:00: Concert\n\nNothing is saved."
    assert "4:00 PM-5:00 PM: Open time" in day_reply([("9:00 AM-1:00 PM", "Call", "fixed"), ("1:00 PM-5:00 PM", "Read", "work"), ("5:00 PM-6:00 PM", "Concert", "fixed")])
    kept = day_reply([*fixed, ("10:00-12:30", "Tempo libero", "open"), ("00:00-09:00", "Tempo libero", "open"), ("13:30-24:00", "Tempo libero", "open"), ("14:00-15:00", "Run", "work", "no running")])
    assert "- 10:00-12:30: Tempo libero" in kept and "00:00" not in kept and "Run" not in kept
    assert "16:00-17:00" not in day_reply([*fixed, ("14:30-17:00", "Read", "work")])      # an hour with nothing in it is open already
    assert day_reply([("09:00-10:00", "Call", "fixed")], "A plan.\n\nNothing is saved.") == "A plan.\n\n- 09:00-10:00: Call\n\nNothing is saved."
    assert day_reply([], "Two things are due.") == "Two things are due."


def test_a_private_line_without_its_last_field_is_not_shown():
    answer = parse_material_answer('{"limits": ["x"], "found": "y"}\nTwo things.')
    assert answer.enough and answer.text == "Two things."
    assert not parse_material_answer('{"limits": ["x"], "found": "y"}').enough


def test_advice_on_a_skipped_practice_keeps_it_as_often_as_it_is_to_be_done():
    from hubofhubs.intelligence.mind.response_writer.short_reply import days_not_theirs
    assert days_not_theirs(json.dumps({"how_often": "daily", "one_change": "Practise on Tuesday evening, when Ana teaches."}))
    assert days_not_theirs(json.dumps({"how_often": "", "one_change": "Practise on Tuesdays."}))
    assert not days_not_theirs(json.dumps({"how_often": "every Tuesday and Friday", "one_change": "Practise on Tuesdays at 19:00."}))
    assert not days_not_theirs(json.dumps({"how_often": "daily", "one_change": "Practise at 19:00 every day."}))
