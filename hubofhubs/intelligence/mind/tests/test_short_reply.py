"""The short turns: what is judged short, the writer's structured report that the material is not enough, and the read choice."""
import json

from hubofhubs.api import ReadsChosen, acknowledge, answer_from_material, choose_reads, short_path_of
from hubofhubs.intelligence.mind.response_writer.short_reply import parse_material_answer


class Provider:
    def __init__(self, reply):
        self.reply, self.calls = reply, []

    def answer(self, messages, model=None, system=None, **kw):
        self.calls.append((messages[-1]["content"], system))
        return self.reply


def test_only_a_path_that_reads_and_a_choice_that_only_reads_make_an_account_read():
    assert short_path_of("no_action", None) == "no_action"
    assert short_path_of("account_read", True) == short_path_of("quick_operation", True) == short_path_of("ask_first", True) == short_path_of("direct_reply", True) == short_path_of("web_search", True) == "account_read"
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
    assert choose_reads(lambda prompt: json.dumps({"only_reads": False, "reads": reads}), "add Ana", catalogue) == ReadsChosen(False, reads)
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
    assert set(JUDGED_KINDS) == set(KINDS_ASKED) - {"next", "text", "said", "lacks"}
    assert all('"gist"' not in form_of("account_read", kind) for kind in JUDGED_KINDS)
    assert '"gist"' in form_of("account_read") and '"written_to"' in form_of("account_read", "text") and '"written_to"' not in form_of("account_read", "next") and not form_of("ask_first")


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
