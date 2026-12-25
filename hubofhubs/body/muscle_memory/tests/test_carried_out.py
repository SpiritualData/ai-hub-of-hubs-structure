"""A confirmed practiced operation is carried all the way through, filling and running its steps."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.api import carry_out, learned_example, unlearned  # noqa: E402

READ_DAY = {
    "name": "read_day", "when": "show the events on the calendar for a given day",
    "examples": ["what is on my schedule tomorrow", "what do I have today", "show my calendar for friday"],
    "steps": [{"call": "get_day", "arguments": {"day": "the date asked for"}, "from": "request"}],
    "reply": "result", "read_only": True,
}
ADD_ITEM = {
    "name": "add_item", "when": "add a new item to the list",
    "examples": ["remind me to renew the passport", "add a task to book the dentist"],
    "steps": [
        {"call": "list_items", "arguments": {}, "from": "request"},
        {"call": "create_item", "arguments": {"title": "the item's title"}, "from": "request"},
    ],
    "reply": "result", "read_only": False,
}
PLACE_ITEMS = {
    "name": "place_items", "when": "place one or more items at a time on the schedule",
    "examples": ["put a task after lunch", "schedule two tasks tomorrow"],
    "steps": [
        {"call": "get_day", "arguments": {"day": "the date"}, "from": "request"},
        {"call": "create_item_at", "arguments": {"title": "the item title", "start": "the chosen start time"}, "from": "results"},
    ],
    "repeat": True, "reply": "say", "read_only": False,
}


class Candidates:
    def __init__(self, rows):
        self.rows = rows

    def candidates(self, request, limit=3):
        return self.rows


def scripted_ask(replies):
    calls = []

    def ask(prompt):
        calls.append(prompt)
        return replies[len(calls) - 1]
    return ask, calls


def scripted_run_step(ok=True, text="done"):
    calls = []

    def run_step(call, arguments):
        calls.append((call, dict(arguments)))
        return {"ok": ok, "text": text}
    return run_step, calls


def test_a_read_takes_exactly_one_model_call():
    ask, _ = scripted_ask(['{"operation": "read_day", "confidence": 0.95, "whole_request": true, '
                           '"calls": [{"call": "get_day", "arguments": {"day": "tomorrow"}}]}'])
    run_step, done = scripted_run_step(text="free all day")
    out = carry_out("what is on my schedule tomorrow", Candidates([READ_DAY]), ask, run_step)
    assert out["direct"] is True
    assert out["model_calls"] == 1
    assert out["reply"] == "free all day"
    assert done == [("get_day", {"day": "tomorrow"})]


def test_a_write_with_a_choice_takes_two_calls_a_read_then_the_write():
    ask, _ = scripted_ask(['{"operation": "add_item", "confidence": 0.9, "whole_request": true, '
                           '"calls": [{"call": "create_item", "arguments": {"title": "renew the passport"}}]}'])
    run_step, done = scripted_run_step()
    out = carry_out("remind me to renew the passport", Candidates([ADD_ITEM]), ask, run_step)
    assert out["direct"] is True
    assert out["model_calls"] == 1
    assert [c for c, _ in done] == ["list_items", "create_item"]


def test_repeated_calls_run_once_per_item_and_say_adds_a_call():
    confirm = ('{"operation": "place_items", "confidence": 0.9, "whole_request": true, '
               '"calls": [{"call": "get_day", "arguments": {"day": "tomorrow"}}]}')
    fill = ('{"confidence": 0.9, "calls": [{"arguments": {"title": "call the dentist", "start": "09:00"}}, '
            '{"arguments": {"title": "pay rent", "start": "10:00"}}]}')
    say = "Both items are placed."
    ask, calls = scripted_ask([confirm, fill, say])
    run_step, done = scripted_run_step()
    out = carry_out("put two tasks tomorrow", Candidates([PLACE_ITEMS]), ask, run_step)
    assert out["direct"] is True
    assert out["model_calls"] == 3          # confirm+fill, results-fill, say
    assert [c for c, _ in done] == ["get_day", "create_item_at", "create_item_at"]
    assert out["reply"] == say


def test_an_unreadable_reply_falls_back():
    ask, _ = scripted_ask(["not json at all"])
    run_step, done = scripted_run_step()
    out = carry_out("what is on my schedule", Candidates([READ_DAY]), ask, run_step)
    assert out["direct"] is False
    assert out["why"]
    assert done == []


def test_an_unknown_operation_falls_back():
    ask, _ = scripted_ask(['{"operation": "not_a_real_operation", "confidence": 0.99, "whole_request": true, "calls": []}'])
    run_step, done = scripted_run_step()
    out = carry_out("what is on my schedule", Candidates([READ_DAY]), ask, run_step)
    assert out["direct"] is False
    assert done == []


def test_low_confidence_falls_back():
    ask, _ = scripted_ask(['{"operation": "read_day", "confidence": 0.4, "whole_request": true, '
                           '"calls": [{"call": "get_day", "arguments": {"day": "today"}}]}'])
    run_step, done = scripted_run_step()
    out = carry_out("what is on today", Candidates([READ_DAY]), ask, run_step)
    assert out["direct"] is False
    assert done == []


def test_a_reading_that_leaves_the_arguments_open_is_asked_about():
    name = PLACE_ITEMS["name"]
    first = next(step for step in PLACE_ITEMS["steps"] if step.get("from") != "results")
    confirm = json.dumps({"operation": name, "confidence": 0.95, "whole_request": True, "calls": [{"call": first["call"], "arguments": {key: "today" for key in first["arguments"]}}]})
    for reply, unsure in (('{"confidence": 0.7, "calls": [{"arguments": {"title": "Call", "start": "14:00"}}]}', True), ("not readable", None)):
        ask, _ = scripted_ask([confirm, reply])
        run_step, _ = scripted_run_step()
        out = carry_out("call at two", Candidates([PLACE_ITEMS]), ask, run_step)
        assert out["direct"] is False and out.get("unsure") is unsure and out["candidate"] == name


def test_a_missing_argument_falls_back():
    ask, _ = scripted_ask(['{"operation": "read_day", "confidence": 0.95, "whole_request": true, '
                           '"calls": [{"call": "get_day", "arguments": {}}]}'])
    run_step, done = scripted_run_step()
    out = carry_out("what is on my schedule", Candidates([READ_DAY]), ask, run_step)
    assert out["direct"] is False
    assert done == []


def test_whole_request_false_never_runs_anything():
    ask, _ = scripted_ask(['{"operation": "read_day", "confidence": 0.95, "whole_request": false, '
                           '"calls": [{"call": "get_day", "arguments": {"day": "today"}}]}'])
    run_step, done = scripted_run_step()
    out = carry_out("what is on today and also email it to my coach", Candidates([READ_DAY]), ask, run_step)
    assert out["direct"] is False
    assert done == []


def test_a_request_beyond_the_operation_hands_back_the_arguments_it_filled():
    ask, _ = scripted_ask(['{"operation": "read_day", "confidence": 0.95, "whole_request": false, '
                           '"calls": [{"call": "get_day", "arguments": {"day": "tomorrow"}}]}'])
    run_step, done = scripted_run_step()
    out = carry_out("what is on tomorrow and do any of the items overlap", Candidates([READ_DAY]), ask, run_step)
    assert out["direct"] is False and out["candidate"] == "read_day"
    assert out["calls"] == [{"call": "get_day", "arguments": {"day": "tomorrow"}}]
    assert done == []


def test_nothing_runs_when_confirmation_is_absent():
    run_step, done = scripted_run_step()
    out = carry_out("what is on my schedule", Candidates([READ_DAY]), None, run_step)
    assert out["direct"] is False
    assert done == []


def test_no_candidates_falls_back_without_calling_ask():
    seen = []

    def ask(prompt):
        seen.append(prompt)
        return "{}"
    run_step, done = scripted_run_step()
    out = carry_out("tell me a story", Candidates([]), ask, run_step)
    assert out["direct"] is False
    assert seen == []
    assert done == []


def test_a_failing_step_stops_and_reports_what_already_ran():
    confirm = ('{"operation": "place_items", "confidence": 0.9, "whole_request": true, '
               '"calls": [{"call": "get_day", "arguments": {"day": "tomorrow"}}]}')
    fill = '{"confidence": 0.9, "calls": [{"arguments": {"title": "call the dentist", "start": "09:00"}}]}'
    ask, _ = scripted_ask([confirm, fill])
    calls = []

    def run_step(call, arguments):
        calls.append(call)
        if call == "create_item_at":
            return {"ok": False, "text": "the slot is already taken"}
        return {"ok": True, "text": "9am-5pm free"}
    out = carry_out("put a task tomorrow", Candidates([PLACE_ITEMS]), ask, run_step)
    assert out["direct"] is False
    assert [entry["call"] for entry in out["done"]] == ["get_day", "create_item_at"]
    assert out["done"][-1]["ok"] is False


def test_a_step_that_raises_stops_and_reports_what_already_ran():
    ask, _ = scripted_ask(['{"operation": "add_item", "confidence": 0.9, "whole_request": true, '
                           '"calls": [{"call": "create_item", "arguments": {"title": "x"}}]}'])

    def run_step(call, arguments):
        if call == "list_items":
            return {"ok": True, "text": "2 items"}
        raise RuntimeError("down")
    out = carry_out("add a task", Candidates([ADD_ITEM]), ask, run_step)
    assert [(entry["call"], entry["ok"]) for entry in out["steps"]] == [("list_items", True), ("create_item", False)]
    assert out["state"] == "unfinished" and out["unknown"]


TWO_CHANGES = {"name": "add_and_tell", "when": "add an item and tell the team", "examples": [], "reply": "say", "read_only": False,
               "steps": [{"call": "create_item", "arguments": {"title": "the title"}, "from": "request", "writes": True},
                         {"call": "send_note", "arguments": {"text": "the text"}, "from": "request", "writes": True}]}
BOTH = ('{"operation": "add_and_tell", "confidence": 0.95, "whole_request": true, "calls": [{"call": "create_item", "arguments": {"title": "Milk"}}, '
        '{"call": "send_note", "arguments": {"text": "Milk is on the list"}}]}')


def two_changes(second):
    """Carry both changes out, the second ending as ``second`` says (a result, or an error to raise)."""
    def run_step(call, arguments):
        if call == "create_item":
            return {"ok": True, "text": "Milk was added."}
        if isinstance(second, Exception):
            raise second
        return second
    ask, _ = scripted_ask([BOTH])
    return carry_out("add milk and tell the team", Candidates([TWO_CHANGES]), ask, run_step)


def test_a_change_that_got_no_answer_is_never_handed_on_to_be_made_again():
    """Promise: when nobody knows whether a change was made, the request ends there, and the person is told that nobody knows."""
    for second in (TimeoutError("no answer"), {"ok": False, "unknown": True, "text": "timed out"}):
        out = two_changes(second)
        assert out["direct"] and out["state"] == "unfinished" and out["unknown"]
        assert "Milk was added." in out["reply"] and "don't know whether it was made" in out["reply"]


def test_a_change_made_before_a_refused_step_is_told_and_not_made_again():
    out = two_changes({"ok": False, "text": "you are not in that team"})
    assert out["direct"] and out["state"] == "unfinished" and not out["unknown"]
    assert "Milk was added." in out["reply"] and "you are not in that team" in out["reply"]


def test_a_refusal_with_nothing_changed_still_goes_to_the_normal_path():
    ask, _ = scripted_ask([BOTH])
    out = carry_out("add milk and tell the team", Candidates([TWO_CHANGES]), ask, lambda call, arguments: {"ok": False, "text": "the list is closed"})
    assert out["direct"] is False and "the list is closed" in out["why"]


def test_an_approved_change_that_got_no_answer_is_not_handed_on_either():
    from hubofhubs.body.muscle_memory.operation_records import run_proposed
    held = {"declared": TWO_CHANGES, "request": "add milk and tell the team", "arguments": {},
            "proposed_steps": [{"call": "create_item", "from": "request", "arguments": {"title": "Milk"}}]}

    def run_step(call, arguments):
        raise TimeoutError("no answer")
    out = run_proposed(held, {}, run_step)
    assert out["direct"] and out["state"] == "unfinished" and out["unknown"]


def test_learned_example_and_unlearned_are_the_consumers_to_write():
    assert learned_example("what is on my schedule", "read_day") == {"operation": "read_day", "example": "what is on my schedule"}
    assert unlearned("what is on my schedule", "read_day") == {"operation": "read_day", "example": "what is on my schedule", "remove": True}


ADD_TEMPLATED = {
    "name": "add_templated", "when": "add a new item to the list", "examples": ["add a task to book the dentist"],
    "steps": [{"call": "create_item", "arguments": {"title": "the item's title", "quest_id": "the list's id"}, "from": "request"}],
    "reply": "template", "template": "Added '{title}' to {quest_id}[ at {start}].", "read_only": False,
}


def confirmation(operation, calls, narrow=False):
    import json
    return json.dumps({"operation": operation, "confidence": 0.95, "whole_request": True, "narrow": narrow, "calls": calls})


def test_a_template_reply_is_filled_from_the_arguments_with_no_second_model_call_and_names_for_ids():
    ask, asked = scripted_ask([confirmation("add_templated", [{"call": "create_item", "arguments": {"title": "Call the dentist", "quest_id": "q_123abc456"}}])])
    run_step, _ = scripted_run_step(text="Created item q_123abc456-77")
    out = carry_out("add call the dentist", Candidates([ADD_TEMPLATED]), ask, run_step, show=lambda name, value: "Spanish" if name == "quest_id" else None)
    assert out["direct"] and out["reply"] == "Added 'Call the dentist' to Spanish." and out["model_calls"] == 1 and len(asked) == 1


def test_a_part_of_a_template_in_brackets_needs_every_value_in_it():
    ask, _ = scripted_ask([confirmation("add_templated", [{"call": "create_item", "arguments": {"title": "Stretch", "quest_id": "q1"}}])])

    def run_step(call, arguments):
        return {"ok": True, "text": "ok", "data": {"start": "7:30 AM"}}
    out = carry_out("add stretch", Candidates([ADD_TEMPLATED]), ask, run_step)
    assert out["reply"] == "Added 'Stretch' to q1 at 7:30 AM."


def test_a_narrow_read_is_worded_by_one_more_model_call_and_a_plain_read_is_not():
    ask, asked = scripted_ask([confirmation("read_day", [{"call": "get_day", "arguments": {"day": "tomorrow"}}], narrow=True), "Free from 1 PM."])
    run_step, _ = scripted_run_step(text="09:00 Standup\nFree: 13:00-17:00")
    out = carry_out("when am I free tomorrow afternoon", Candidates([READ_DAY]), ask, run_step)
    assert out["reply"] == "Free from 1 PM." and out["model_calls"] == 2
    ask, asked = scripted_ask([confirmation("read_day", [{"call": "get_day", "arguments": {"day": "tomorrow"}}], narrow=False)])
    assert carry_out("what is on tomorrow", Candidates([READ_DAY]), ask, run_step)["model_calls"] == 1 and len(asked) == 1


def test_a_reply_carrying_an_identifier_is_worded_again_and_never_shown_as_it_was():
    unfit = lambda text: "quest_abc12345" in text      # noqa: E731
    ask, _ = scripted_ask([confirmation("read_day", [{"call": "get_day", "arguments": {"day": "today"}}]), "Standup at nine."])
    run_step, _ = scripted_run_step(text="Standup quest_abc12345")
    out = carry_out("what is on today", Candidates([READ_DAY]), ask, run_step, unfit=unfit, plain=lambda t: t.replace("quest_abc12345", ""))
    assert out["reply"] == "Standup at nine." and out["model_calls"] == 2
    ask, _ = scripted_ask([confirmation("read_day", [{"call": "get_day", "arguments": {"day": "today"}}]), "Standup quest_abc12345"])
    assert carry_out("what is on today", Candidates([READ_DAY]), ask, run_step, unfit=unfit)["reply"] == "Done."


def test_a_request_naming_more_items_than_a_one_item_operation_carries_is_left_to_the_normal_path_and_runs_nothing():
    ask, _ = scripted_ask(['{"operation": "add_item", "confidence": 0.95, "whole_request": true, "calls": ['
                           '{"call": "create_item", "arguments": {"title": "plumbing visit"}}, '
                           '{"call": "create_item", "arguments": {"title": "tile the walls"}}]}'])
    run_step, done = scripted_run_step()
    out = carry_out("add two items: the plumbing visit and tiling the walls", Candidates([ADD_ITEM]), ask, run_step)
    assert out["direct"] is False and len(out["calls"]) == 2
    assert done == []


def test_a_message_that_is_only_the_value_asked_for_is_used_as_that_value():
    """The person answers "what is it for?" with the aim itself: the argument equals the whole message and is still an argument."""
    from hubofhubs.body.muscle_memory.carried_out import _confirm_and_fill
    said = '{"operation": "start", "confidence": 0.9, "whole_request": true, "orders": %s, "calls": []}'
    assert _confirm_and_fill("walk 10k steps every day", [], lambda prompt: said % "false", "")["orders"] is False
    assert _confirm_and_fill("add a goal to my list", [], lambda prompt: '{"operation": ""}', "")["orders"] is True


def test_the_one_step_filled_under_the_operations_name_is_run():
    ask, _ = scripted_ask(['{"operation": "read_day", "confidence": 0.95, "whole_request": true, "calls": [{"call": "read_day", "arguments": {"day": "2026-01-02"}}]}'])
    run_step, ran = scripted_run_step()
    assert carry_out("what is on tomorrow", Candidates([READ_DAY]), ask, run_step)["direct"] is True
    assert ran == [("get_day", {"day": "2026-01-02"})]


def test_a_filled_operation_that_is_not_surely_the_one_meant_is_handed_back_as_unsure():
    ask, _ = scripted_ask(['{"operation": "read_day", "confidence": 0.6, "whole_request": true, "calls": [{"call": "get_day", "arguments": {"day": "2026-01-02"}}]}'])
    run_step, ran = scripted_run_step()
    out = carry_out("what is on tomorrow", Candidates([READ_DAY]), ask, run_step)
    assert out["direct"] is False and out["unsure"] is True and ran == []


def test_an_order_whose_first_reading_is_unsure_of_none_is_read_once_more():
    from hubofhubs.body.muscle_memory import carried_out
    prompts = []

    def ask(prompt):
        prompts.append(prompt)
        return '{"operation": "", "confidence": 0.6, "whole_request": false, "orders": true, "calls": []}'

    class Finder:
        def candidates(self, request, limit):
            return [{"name": "add_habit", "when": "add a habit", "steps": []}]
    out = carried_out.carry_out("i want a daily habit", Finder(), ask, lambda *a, **k: None)
    assert out["direct"] is False and len(prompts) == 2 and carried_out.UNSURE_OF_NONE in prompts[1]


def test_a_value_that_answers_the_assistants_question_carries_the_ordered_operation_out():
    filled = '{"operation": "read_day", "confidence": 0.5, "whole_request": true, "orders": false, "calls": [{"call": "get_day", "arguments": {"day": "friday"}}]}'
    talk = "Person: show me what is on a day\nAssistant: Which day do you want to see?"
    for answered, direct in (('{"offered": "Which day do you want to see?", "answers": true}', True),
                             ('{"offered": "Shall I delete your calendar?", "answers": true}', False)):
        ask, _ = scripted_ask([filled, answered])
        run_step, done = scripted_run_step()
        out = carry_out("friday", Candidates([READ_DAY]), ask, run_step, conversation=talk)
        assert out["direct"] is direct and bool(done) is direct


def test_a_value_the_first_reading_left_out_is_read_for_once_more_before_it_is_asked_for():
    setting = {"name": "change_setting", "when": "change a setting", "question": "Which setting, and to what?", "fields": [{"name": "setting", "label": "Setting", "required": True}, {"name": "value", "label": "Value", "required": True}],
               "steps": [{"call": "set_it", "arguments": {"setting": "which one", "value": "the new value"}, "from": "request"}]}
    first = '{"operation": "change_setting", "confidence": 0.9, "whole_request": true, "orders": true, "calls": [{"call": "set_it", "arguments": {"setting": "time zone"}}]}'
    second = '{"operation": "change_setting", "confidence": 0.9, "whole_request": true, "orders": true, "inferred": [%s], "calls": [{"call": "set_it", "arguments": {"setting": "time zone", "value": "Asia/Tokyo"}}]}'
    for chosen_by_itself, runs in (("", True), ('"value"', False)):
        ask, _ = scripted_ask([first, second % chosen_by_itself])
        run_step, ran = scripted_run_step()
        carry_out("i moved to tokyo, switch my time zone", Candidates([setting]), ask, run_step)
        assert bool(ran) is runs


def test_a_flag_of_another_operation_in_the_list_is_left_out_and_a_value_under_its_name_is_not():
    goal = {"name": "add_goal", "when": "add a goal", "steps": [{"call": "create_goal", "arguments": {"title": "the title", "due": "the day", "was_asked": "true"}, "from": "request"}]}
    for extra, sent in (({"was_asked": True}, {"title": "milk"}), ({"due": "friday"}, {"title": "milk", "due": "friday"}), ({"unheard_of": True}, {"title": "milk", "unheard_of": True})):
        ask, _ = scripted_ask([confirmation("add_item", [{"call": "create_item", "arguments": {"title": "milk", **extra}}])])
        run_step, calls = scripted_run_step()
        carry_out("add an item for the shop", Candidates([ADD_ITEM, goal]), ask, run_step)
        assert calls[-1] == ("create_item", sent)


def test_a_time_the_person_stated_is_not_replaced_by_another():
    name = PLACE_ITEMS["name"]
    first = next(step for step in PLACE_ITEMS["steps"] if step.get("from") != "results")
    confirm = json.dumps({"operation": name, "confidence": 0.95, "whole_request": True, "calls": [{"call": first["call"], "arguments": {key: "today" for key in first["arguments"]}}]})

    def filling(start, words="2pm"):
        return json.dumps({"stated": [{"argument": "start", "words": words}], "confidence": 0.95, "calls": [{"arguments": {"title": "Call", "start": start}}]})

    for request, fillings, start in (("call today at 2pm", [filling("15:00"), filling("14:00")], "14:00"), ("call today at 2pm", [filling("14:00")], "14:00"),
                                     ("call today at 2pm", [filling("15:00"), filling("15:00")], None),
                                     ("call today after my 1 to 2pm class", [filling("14:30", "after my 1 to 2pm class")], "14:30")):
        ask, prompts = scripted_ask([confirm, *fillings, "Added."])
        run_step, done = scripted_run_step()
        out = carry_out(request, Candidates([PLACE_ITEMS]), ask, run_step)
        assert len([prompt for prompt in prompts if '"stated"' in prompt]) == len(fillings)
        assert out["direct"] is (start is not None)
        if start:
            assert done[-1][1]["start"] == start
        else:
            assert out["unsure"] is True and all(call != "create_item_at" for call, _ in done)
