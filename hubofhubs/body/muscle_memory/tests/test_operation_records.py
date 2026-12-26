"""A quick operation can be seen, approved beforehand, corrected in place, undone, asked about: all through scripted ``ask`` and ``run_step``."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.api import (carry_out, correct_operation, elicit, follow_up_operations, operation_record, practiced_view, run_proposed,  # noqa: E402
                           undo_operation)

ADD = {
    "name": "add_item", "title": "Add an item", "when": "add a new item to the list", "examples": ["add an item called stamps"],
    "read_only": False, "reply": "template", "template": "Added '{title}' for {when}[ at {start}].", "will": "I will add '{title}' for {when}[ at {start}].",
    "question": "What should the item be called, and when?",
    "fields": [{"name": "title", "label": "Title", "type": "text", "required": True}, {"name": "when", "label": "Day", "type": "date", "required": True},
               {"name": "start", "label": "Start time", "type": "time", "required": False}],
    "steps": [{"call": "list_items", "arguments": {}, "from": "request"},
              {"call": "create_item", "arguments": {"title": "the title", "when": "the day", "start": "the start time"}, "from": "request", "writes": True}],
    "correct": {"changes": ["title", "when", "start"], "template": "Changed '{title}' to {when}[ at {start}].",
                "steps": [{"call": "update_item", "arguments": {"item_id": "{id}", "title": "{title}", "when": "{when}", "start": "{start}"}}]},
    "undo": {"template": "Removed '{title}'.", "steps": [{"call": "delete_item", "arguments": {"item_id": "{id}"}}]},
}
SHOW = {"read_only": True, "name": "show_day", "title": "Show a day", "when": "show a day", "examples": ["what is on tomorrow"], "reply": "result",
        "fields": [{"name": "day", "label": "Day", "type": "text"}], "steps": [{"call": "get_day", "arguments": {"day": "the day"}, "from": "request"}]}
SWAP = {**ADD, "name": "swap_item", "correct": None, "title": "Swap an item"}
del SWAP["correct"]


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


def runner(fail=None):
    log = []

    def run_step(call, arguments):
        log.append((call, dict(arguments)))
        if call == fail:
            return {"ok": False, "text": "refused"}
        data = {"id": "item-1", "name": arguments.get("title", "")} if call in ("create_item", "update_item") else None
        return {"ok": True, "text": f"{call} ok", "data": data}
    return run_step, log


CONFIRM_ADD = ('{"operation": "add_item", "confidence": 0.95, "whole_request": true, "inferred": ["start"], '
               '"calls": [{"call": "create_item", "arguments": {"title": "Buy stamps", "when": "2026-12-14", "start": "13:00"}}]}')


def made(approve="never", replies=None):
    ask, calls = scripted_ask(replies or [CONFIRM_ADD])
    run_step, log = runner()
    out = carry_out("add buy stamps today", Candidates([ADD, SHOW]), ask, run_step, approve=approve)
    return out, log, calls


def test_a_finished_write_has_a_json_safe_record_with_sources():
    out, log, calls = made()
    assert out["state"] == "done" and out["reply"] == "Added 'Buy stamps' for Mon, Dec 14 at 1:00 PM."
    assert out["model_calls"] == 1 and len(calls) == 1
    record = out["record"]
    json.dumps(record)
    assert record["arguments"]["start"] == {"value": "13:00", "source": "inferred"}
    assert record["arguments"]["title"]["source"] == "stated"
    assert record["steps"][-1]["data"]["id"] == "item-1"


def test_approval_runs_nothing_that_changes_anything_and_run_proposed_uses_the_edit():
    out, log, _ = made("writes")
    assert out["state"] == "awaiting_approval" and out["direct"] is True
    assert [call for call, _ in log] == ["list_items"]        # the read ran, the write did not
    assert out["proposed_steps"][0]["call"] == "create_item"
    assert out["arguments"]["title"]["value"] == "Buy stamps"
    assert "Nothing has been changed yet" in out["reply"]
    run_step, log2 = runner()
    ran = run_proposed(out["record"], {"title": "Buy envelopes"}, run_step)
    assert ran["state"] == "done" and ran["reply"].startswith("Added 'Buy envelopes'")
    assert ("create_item", {"title": "Buy envelopes", "when": "2026-12-14", "start": "13:00"}) in log2
    assert ran["record"]["arguments"]["title"]["source"] == "stated"


def test_a_read_never_waits_for_approval_under_writes_but_does_under_always():
    ask, _ = scripted_ask(['{"operation": "show_day", "confidence": 0.9, "whole_request": true, "calls": [{"call": "get_day", "arguments": {"day": "tomorrow"}}]}'])
    run_step, log = runner()
    out = carry_out("what is on tomorrow", Candidates([SHOW]), ask, run_step, approve="writes")
    assert out["state"] == "done" and [c for c, _ in log] == ["get_day"]
    ask, _ = scripted_ask(['{"operation": "show_day", "confidence": 0.9, "whole_request": true, "calls": [{"call": "get_day", "arguments": {"day": "tomorrow"}}]}'])
    run_step, log = runner()
    out = carry_out("what is on tomorrow", Candidates([SHOW]), ask, run_step, approve="always")
    assert out["state"] == "awaiting_approval" and log == []


def test_a_missing_argument_asks_the_trimmed_question_and_runs_when_answered():
    confirm = ('{"operation": "add_item", "confidence": 0.95, "whole_request": true, "calls": [{"call": "create_item", "arguments": {"when": "2026-12-14"}}]}')
    nothing_more = '{"values": {}, "asked_by": {}, "unplaced": []}'
    ask, calls = scripted_ask([confirm, nothing_more])
    run_step, log = runner()
    out = carry_out("add an item today", Candidates([ADD]), ask, run_step, elicit=elicit)
    assert out["state"] == "asking" and out["missing"] == ["title", "start"] or out["missing"] == ["title"]
    assert "title" in out["missing"] and log == []
    assert out["question"] and out["reply"] == out["question"]
    view = practiced_view(out["record"])
    assert view["state"] == "asking" and view["missing"] == out["missing"] and not view["correctable"]
    run_step2, log2 = runner()
    ran = run_proposed(out["record"], {"title": "Buy stamps", "start": "09:00"}, run_step2)
    assert ran["state"] == "done" and ("create_item", {"title": "Buy stamps", "when": "2026-12-14", "start": "09:00"}) in log2


def test_an_operation_with_nothing_to_ask_still_falls_back():
    plain_op = {"name": "read_day", "when": "show a day", "examples": ["x"], "steps": [{"call": "get_day", "arguments": {"day": "the day"}, "from": "request"}],
                "reply": "result", "read_only": True}
    ask, _ = scripted_ask(['{"operation": "read_day", "confidence": 0.95, "whole_request": true, "calls": [{"call": "get_day", "arguments": {}}]}'])
    run_step, log = runner()
    out = carry_out("what is on", Candidates([plain_op]), ask, run_step)
    assert out["direct"] is False and log == []


def test_a_correction_changes_the_same_item_in_place():
    out, _, _ = made()
    run_step, log = runner()
    fixed = correct_operation(out["record"], {"start": "15:00"}, run_step)
    assert fixed["ok"] and fixed["record"]["state"] == "corrected"
    assert log == [("update_item", {"item_id": "item-1", "title": "Buy stamps", "when": "2026-12-14", "start": "15:00"})]
    assert fixed["reply"] == "Changed 'Buy stamps' to Mon, Dec 14 at 3:00 PM."
    assert fixed["record"]["arguments"]["start"] == {"value": "15:00", "source": "stated"}
    assert not any(call in ("create_item", "delete_item") for call, _ in log)
    again = correct_operation(fixed["record"], {"title": "Draft intro"}, run_step)
    assert again["ok"] and log[-1][1]["title"] == "Draft intro" and log[-1][1]["start"] == "15:00"


def test_a_correction_without_a_declared_correct_is_undo_then_run_again():
    ask, _ = scripted_ask([CONFIRM_ADD.replace("add_item", "swap_item")])
    run_step, log = runner()
    out = carry_out("add buy stamps", Candidates([SWAP]), ask, run_step)
    run_step2, log2 = runner()
    fixed = correct_operation(out["record"], {"title": "Buy envelopes"}, run_step2)
    assert fixed["ok"] and [c for c, _ in log2] == ["delete_item", "create_item"]
    assert log2[1][1]["title"] == "Buy envelopes"


def test_an_operation_with_neither_is_not_correctable_or_undoable():
    bare = {"name": "just_do", "when": "do", "examples": ["x"], "read_only": False, "reply": "template", "template": "Did '{title}'.",
            "steps": [{"call": "do_it", "arguments": {"title": "the title"}, "from": "request"}]}
    ask, _ = scripted_ask(['{"operation": "just_do", "confidence": 0.95, "whole_request": true, "calls": [{"call": "do_it", "arguments": {"title": "a"}}]}'])
    run_step, _ = runner()
    out = carry_out("do a", Candidates([bare]), ask, run_step)
    view = practiced_view(out["record"])
    assert view["correctable"] is False and view["undoable"] is False
    assert correct_operation(out["record"], {"title": "b"}, run_step)["ok"] is False
    assert undo_operation(out["record"], run_step)["ok"] is False


def test_undo_reverses_and_an_undone_item_cannot_be_corrected_and_undo_is_idempotent():
    out, _, _ = made()
    run_step, log = runner()
    undone = undo_operation(out["record"], run_step)
    assert undone["ok"] and undone["record"]["state"] == "undone" and undone["reply"] == "Removed 'Buy stamps'."
    assert log == [("delete_item", {"item_id": "item-1"})]
    assert correct_operation(undone["record"], {"title": "x"}, run_step)["ok"] is False
    assert undo_operation(undone["record"], run_step)["unchanged"] is True and len(log) == 1
    view = practiced_view(undone["record"])
    assert view["state"] == "undone" and view["undoable"] is False and view["correctable"] is False


def test_the_view_labels_displays_and_bounds_options():
    out, _, _ = made()
    many = [{"value": str(n), "label": f"Quest {n}"} for n in range(40)]
    rec = json.loads(json.dumps(out["record"]))
    rec["declared"]["fields"].append({"name": "quest", "label": "Quest", "type": "quest"})
    rec["arguments"]["quest"] = {"value": "7", "source": "stated"}
    view = practiced_view(rec, show=lambda name, value: f"Quest {value}" if name == "quest" else None, choices=lambda name, field: many)
    by = {p["name"]: p for p in view["parameters"]}
    assert by["start"]["display"] == "1:00 PM" and by["start"]["type"] == "time" and by["start"]["source"] == "inferred"
    assert by["when"]["display"] == "Mon, Dec 14" and by["title"]["required"] is True and by["start"]["required"] is False
    assert len(by["quest"]["options"]) == 25 and by["quest"]["display"] == "Quest 7"
    assert view["kind"] == "write" and view["correctable"] and view["undoable"] and view["missing"] == [] and view["question"] == ""


def test_follow_up_entries_have_at_least_ten_labeled_examples_each():
    entries = {e["name"]: e for e in follow_up_operations()}
    assert len(entries["correct_last_operation"]["examples"]) >= 10 and len(entries["undo_last_operation"]["examples"]) >= 10
    assert all("—" not in text for e in entries.values() for text in e["examples"])


def test_a_correcting_follow_up_changes_the_last_item_with_two_model_calls():
    out, _, _ = made()
    confirm = '{"operation": "correct_last_operation", "confidence": 0.95, "whole_request": true, "calls": []}'
    changes = '{"action": "correct", "confidence": 0.95, "changes": {"start": "15:00"}}'
    ask, calls = scripted_ask([confirm, changes])
    run_step, log = runner()
    done = carry_out("no, make it 3pm", Candidates(follow_up_operations()), ask, run_step, last_operation=out["record"])
    assert done["direct"] and done["state"] == "corrected" and done["model_calls"] == 2 and len(calls) == 2
    assert done["target"]["arguments"]["start"]["value"] == "15:00" and [c for c, _ in log] == ["update_item"]
    assert "Draft" not in calls[1] and "Buy stamps" in calls[1] and "1:00 PM" in calls[1]


def test_an_undoing_follow_up_and_the_cases_where_it_does_nothing():
    out, _, _ = made()
    confirm = '{"operation": "undo_last_operation", "confidence": 0.95, "whole_request": true, "calls": []}'
    ask, _ = scripted_ask([confirm, '{"action": "undo", "confidence": 0.9, "changes": {}}'])
    run_step, log = runner()
    done = carry_out("undo that", Candidates(follow_up_operations()), ask, run_step, last_operation=out["record"])
    assert done["state"] == "undone" and done["target"]["state"] == "undone" and [c for c, _ in log] == ["delete_item"]
    ask, _ = scripted_ask([confirm])
    assert carry_out("undo that", Candidates(follow_up_operations()), ask, run_step)["direct"] is False        # no last operation
    ask, _ = scripted_ask([confirm, '{"action": "none", "confidence": 0.9, "changes": {}}'])
    run_step, log = runner()
    unrelated = carry_out("undo that", Candidates(follow_up_operations()), ask, run_step, last_operation=out["record"])
    assert unrelated["direct"] is False and log == []


def test_a_chat_answer_completes_a_waiting_operation_and_a_no_cancels_it():
    ask1, _ = scripted_ask([('{"operation": "add_item", "confidence": 0.95, "whole_request": true, "calls": [{"call": "create_item", "arguments": {"when": "2026-12-14"}}]}'),
                            '{"values": {}, "asked_by": {}, "unplaced": []}'])
    run_step, log = runner()
    asked = carry_out("add an item today", Candidates([ADD]), ask1, run_step, elicit=elicit)
    ask2, calls = scripted_ask(['{"action": "answer", "confidence": 0.9, "arguments": {"title": "Buy stamps", "start": "10:00"}}'])
    run_step2, log2 = runner()
    done = carry_out("Buy stamps", Candidates([ADD]), ask2, run_step2, pending=asked["record"])
    assert done["state"] == "done" and done["target"]["state"] == "cancelled" and done["reply"].startswith("Added 'Buy stamps'")
    ask3, _ = scripted_ask(['{"action": "cancel", "confidence": 0.9, "arguments": {}}'])
    run_step3, log3 = runner()
    stopped = carry_out("no", Candidates([ADD]), ask3, run_step3, pending=asked["record"])
    assert stopped["state"] == "cancelled" and log3 == []


def test_a_field_default_is_filled_not_asked_and_marked_default():
    op = {**ADD, "fields": [{"name": "title", "label": "Title", "type": "text", "required": True}, {"name": "when", "label": "Day", "type": "date", "required": False}]}
    confirm = '{"operation": "add_item", "confidence": 0.95, "whole_request": true, "calls": [{"call": "create_item", "arguments": {"title": "Buy stamps", "start": "09:00"}}]}'
    ask, _ = scripted_ask([confirm])
    run_step, log = runner()
    out = carry_out("add buy stamps", Candidates([op]), ask, run_step, defaults=lambda name, field: "2026-12-14" if name == "when" else None)
    assert out["state"] == "done" and out["arguments"]["when"] == {"value": "2026-12-14", "source": "default"}
    assert log[-1][1]["when"] == "2026-12-14"


def test_the_nth_use_of_one_call_takes_the_nth_filled_call():
    twice = {"name": "move", "when": "move an item", "examples": ["x"], "read_only": False, "reply": "template", "template": "Moved.",
             "steps": [{"call": "get_day", "arguments": {"day": "the day it is on"}, "from": "request"}, {"call": "get_day", "arguments": {"day": "the day it moves to"}, "from": "request"},
                       {"call": "move_item", "arguments": {"item": "which"}, "from": "request"}]}
    confirm = ('{"operation": "move", "confidence": 0.95, "whole_request": true, "calls": [{"call": "get_day", "arguments": {"day": "2026-12-15"}}, '
               '{"call": "get_day", "arguments": {"day": "2026-12-16"}}, {"call": "move_item", "arguments": {"item": "a"}}]}')
    ask, _ = scripted_ask([confirm])
    run_step, log = runner()
    out = carry_out("move a", Candidates([twice]), ask, run_step)
    assert out["state"] == "done" and [a for c, a in log if c == "get_day"] == [{"day": "2026-12-15"}, {"day": "2026-12-16"}]


def test_a_confirmation_short_of_sure_asks_what_is_missing_but_never_runs():
    unsure_missing = '{"operation": "add_item", "confidence": 0.7, "whole_request": true, "calls": [{"call": "create_item", "arguments": {"when": "2026-12-14"}}]}'
    ask, _ = scripted_ask([unsure_missing, '{"values": {}, "asked_by": {}, "unplaced": []}'])
    run_step, log = runner()
    out = carry_out("add an item today", Candidates([ADD]), ask, run_step, elicit=elicit)
    assert out["state"] == "asking" and log == []
    unsure_complete = unsure_missing.replace('"when": "2026-12-14"', '"title": "a", "when": "2026-12-14", "start": "09:00"')
    ask, _ = scripted_ask([unsure_complete])
    run_step, log = runner()
    out = carry_out("add an item today", Candidates([ADD]), ask, run_step)
    assert out["direct"] is False and log == []
    ask, _ = scripted_ask([unsure_missing.replace("0.7", "0.3")])
    assert carry_out("add an item today", Candidates([ADD]), ask, run_step)["direct"] is False


def test_an_argument_that_only_repeats_the_request_is_asked_for_not_used():
    confirm = ('{"operation": "add_item", "confidence": 0.95, "whole_request": true, "calls": [{"call": "create_item", "arguments": '
               '{"title": "add an item to the list today", "when": "2026-12-14", "start": "09:00"}}]}')
    ask, _ = scripted_ask([confirm, '{"values": {}, "asked_by": {}, "unplaced": []}'])
    run_step, log = runner()
    out = carry_out("add an item to the list today", Candidates([ADD]), ask, run_step, elicit=elicit)
    assert out["state"] == "asking" and out["missing"] == ["title"] and log == []


def test_a_request_marked_as_asking_for_more_is_looked_at_once_more_and_runs_only_when_nothing_is_beyond_it():
    marked = ('{"operation": "show_day", "confidence": 0.95, "whole_request": false, "calls": [{"call": "get_day", "arguments": {"day": "tomorrow"}}]}')
    ask, calls = scripted_ask([marked, '{"beyond": ""}'])
    run_step, log = runner()
    out = carry_out("what is on tomorrow", Candidates([SHOW]), ask, run_step)
    assert out["state"] == "done" and out["model_calls"] == 2 and len(calls) == 2 and [c for c, _ in log] == ["get_day"]
    ask, _ = scripted_ask([marked, '{"beyond": "email it to my coach"}'])
    run_step, log = runner()
    out = carry_out("what is on tomorrow and email it to my coach", Candidates([SHOW]), ask, run_step)
    assert out["direct"] is False and log == []


def test_a_long_value_waiting_for_a_yes_is_kept_whole():
    long = "word " * 300
    record = operation_record({"declared": {"name": "n"}, "state": "awaiting_approval", "arguments": {"value": {"value": long, "source": "stated"}},
                               "proposed_steps": [{"call": "write", "arguments": {"value": long}}]})
    assert record["arguments"]["value"]["value"] == long and record["proposed_steps"][0]["arguments"]["value"] == long


def test_two_steps_of_the_same_call_each_take_their_own_values_and_a_value_for_one_never_goes_to_the_other():
    field = lambda name, required=True: {"name": name, "label": name, "type": "text", "required": required}      # noqa: E731
    steps = [{"call": "create_item", "from": "request", "writes": True, "arguments": {"1.title": "stamps", "1.start": "07:00"}, "fields": ["1.title", "1.start", "1.note"]},
             {"call": "create_item", "from": "request", "writes": True, "arguments": {"2.title": "ink"}, "fields": ["2.title", "2.start"]}]
    declared = {"name": "several", "title": "Several", "reply": "result", "steps": steps, "fields": [field("1.title"), field("1.start"), field("1.note", False), field("2.title"), field("2.start", False)]}
    waiting = {"operation": "several", "state": "awaiting_approval", "request": "add stamps and ink", "arguments": {}, "steps": [],
               "proposed_steps": [{key: step[key] for key in ("call", "from", "arguments")} for step in steps], "declared": declared}
    ran = []

    def run_step(call, arguments):
        ran.append(arguments)
        return {"ok": True, "text": "added"}

    assert run_proposed(waiting, {}, run_step)["state"] == "done" and ran == [{"1.title": "stamps", "1.start": "07:00"}, {"2.title": "ink"}]
    ran.clear()
    run_proposed(waiting, {"1.start": "08:00", "1.note": "blue", "2.start": "09:00"}, run_step)
    assert ran == [{"1.title": "stamps", "1.start": "08:00", "1.note": "blue"}, {"2.title": "ink", "2.start": "09:00"}]


def test_several_values_read_as_a_list_and_not_as_code():
    from hubofhubs.body.muscle_memory.operation_records import display_of
    assert display_of("text", ["Mon", "Thu"]) == "Mon, Thu" and display_of("time", ["07:00"]) == "7:00 AM"
