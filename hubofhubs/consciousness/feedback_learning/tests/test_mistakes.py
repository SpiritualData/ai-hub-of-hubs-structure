"""Mistakes seen in production: attribution picks only from the offered solutions, the private check catches names, emails and ids, a non-mistake yields
nothing, and groups come most frequent first. A scripted ``ask`` stands in for the model."""
import json

from hubofhubs.consciousness.feedback_learning.mistakes import (attribute, build_mistake, carries_private, corrected, declined_then_done, grouped,
                                                                neutral_case, next_message, outlets, stated_feedback)

SOLUTIONS = [{"id": "sol-a", "approach": "Matches a request to a practiced operation."}, {"id": "sol-b", "approach": "Writes the reply."}]
MISTAKE = build_mistake("declined_then_done", "put the dentist on my list for the 14th", "Which list?", "", ["quick path declined", "one tool ran"], "2026-01-02T00:00:00Z")


def says(**fields):
    return lambda prompt: json.dumps(fields)


def test_attribution_picks_only_from_the_offered_solutions_and_is_empty_when_unsure():
    assert attribute(MISTAKE, SOLUTIONS, says(solution_id="sol-a", why="no example fits", sure=0.9))["solution_id"] == "sol-a"
    assert attribute(MISTAKE, SOLUTIONS, says(solution_id="sol-z", why="x", sure=0.99))["solution_id"] == ""
    assert attribute(MISTAKE, SOLUTIONS, says(solution_id="sol-a", why="x", sure=0.2))["solution_id"] == ""
    assert attribute(MISTAKE, SOLUTIONS, says(solution_id="", why="", sure=0.9))["solution_id"] == ""
    assert attribute(MISTAKE, SOLUTIONS, lambda p: "not json")["solution_id"] == ""
    assert attribute(MISTAKE, [], says(solution_id="sol-a", sure=1))["solution_id"] == ""


def test_attribution_shows_only_the_capped_list_in_one_call():
    prompts = []
    many = [{"id": f"s{n}", "approach": "a"} for n in range(40)]
    attribute(MISTAKE, many, lambda p: prompts.append(p) or "{}")
    assert len(prompts) == 1 and "- s11:" in prompts[0] and "- s12:" not in prompts[0] and "Use no em dashes" in prompts[0]


def test_a_non_mistake_yields_nothing():
    assert stated_feedback("plan my week", "Here it is", "") is None
    assert next_message("plan my week", "Here it is", "") is None
    assert build_mistake("loved_it", "plan my week") is None and build_mistake("undone", "") is None
    assert attribute(None, SOLUTIONS, says(solution_id="sol-a", sure=1))["solution_id"] == ""
    assert corrected("move it to Friday", "Moved", "")["kind"] == "corrected"
    assert declined_then_done("x", trace=["a"])["trace"] == ["a"]


def test_carries_private_catches_names_emails_ids_digits_dates_and_links():
    terms = ["Priya", "Blue Heron Project"]
    for text in ("ask priya about it", "Email me at someone@example.org", "see quest_83d58d2f555f", "call 5551234567", "due 2026-03-04", "visit https://x.example",
                 "the Blue Heron Project plan", "id 507f1f77bcf86cd799439011", "task 3F9aK2m8Qz"):
        assert carries_private(text, terms), text
    assert not carries_private("add a task to my list for the end of the week", terms)
    assert not carries_private("a priyanka", ["Priya"])


def test_neutral_case_keeps_form_and_rejects_anything_private_without_retrying():
    calls = []

    def good(prompt):
        calls.append(prompt)
        return json.dumps({"request": "put the appointment on my list for next week", "expected": "Adds one item to the list."})
    got = neutral_case(MISTAKE, "sol-a", good, ["Priya"])
    assert got == {"request": "put the appointment on my list for next week", "expected": "Adds one item to the list.", "kind": "declined_then_done"} and len(calls) == 1
    leaky = lambda p: json.dumps({"request": "put Priya on my list", "expected": "Adds an item."})
    assert neutral_case(MISTAKE, "sol-a", leaky, ["Priya"]) is None
    same = lambda p: json.dumps({"request": MISTAKE["request"], "expected": "Adds an item."})
    assert neutral_case(MISTAKE, "sol-a", same, []) is None
    assert neutral_case(MISTAKE, "sol-a", lambda p: "nonsense", []) is None
    assert neutral_case(MISTAKE, "", good, []) is None


def test_grouping_puts_the_most_frequent_failing_solution_first():
    items = [dict(MISTAKE, solution_id="sol-b", kind="corrected", at="2026-01-05"), dict(MISTAKE, solution_id="sol-a", at="2026-01-03"),
             dict(MISTAKE, solution_id="sol-a", at="2026-01-01"), dict(MISTAKE, solution_id="sol-a", at="2026-01-02"), dict(MISTAKE, solution_id="", at="x")]
    groups = grouped(items)
    assert [(g["solution_id"], g["kind"], g["count"]) for g in groups] == [("sol-a", "declined_then_done", 3), ("sol-b", "corrected", 1)]
    assert groups[0]["first_seen"] == "2026-01-01" and groups[0]["last_seen"] == "2026-01-03"


def test_outlets_follow_the_solution_and_kind_and_knowledge_needs_a_recurring_lesson():
    assert [o["outlet"] for o in outlets({"solution_id": "match-requests-to-labeled-examples", "kind": "declined_then_done"})] == ["example", "metric_case"]
    assert [o["outlet"] for o in outlets({"solution_id": "sol-a", "kind": "declined_then_done"})] == ["metric_case"]
    one = outlets({"solution_id": "sol-a", "kind": "corrected", "lessons": ["Ask which list only when two exist."]})
    assert [o["outlet"] for o in one] == ["metric_case"]
    twice = outlets({"solution_id": "sol-a", "kind": "corrected", "lessons": ["Ask which list only when two exist."] * 2})
    assert twice[-1]["outlet"] == "knowledge" and twice[-1]["edit"]["target"] == "sol-a" and twice[-1]["edit"]["field"] == "knowledge"
    assert outlets({"solution_id": "", "kind": "corrected"}) == []


TREE = [{"id": "top-a", "approach": "Area A.", "parent": ""}, {"id": "top-b", "approach": "Area B.", "parent": ""},
        {"id": "a-one", "approach": "First part of A.", "parent": "top-a"}, {"id": "a-two", "approach": "Second part of A.", "parent": "top-a"},
        {"id": "b-only", "approach": "The only part of B.", "parent": "top-b"}, {"id": "deep", "approach": "Part of a-one.", "parent": "a-one"}]


def scripted_levels(*answers):
    prompts = []

    def ask(prompt):
        prompts.append(prompt)
        return json.dumps(answers[len(prompts) - 1])
    return ask, prompts


def test_attribution_works_down_a_hierarchy_in_two_calls_each_showing_only_its_level():
    ask, prompts = scripted_levels({"solution_id": "top-a", "why": "area", "sure": 0.8}, {"solution_id": "a-two", "why": "part", "sure": 0.7})
    assert attribute(MISTAKE, TREE, ask)["solution_id"] == "a-two" and len(prompts) == 2
    assert "- top-b:" in prompts[0] and "- a-one:" not in prompts[0]
    assert "- a-one:" in prompts[1] and "- a-two:" in prompts[1] and "- top-b:" not in prompts[1] and "already placed in top-a" in prompts[1]


def test_the_second_call_is_skipped_for_few_parts_and_a_second_that_cannot_tell_keeps_the_first_answer():
    ask, prompts = scripted_levels({"solution_id": "top-b", "why": "area", "sure": 0.8})
    assert attribute(MISTAKE, TREE, ask)["solution_id"] == "top-b" and len(prompts) == 1
    ask, prompts = scripted_levels({"solution_id": "top-a", "why": "area", "sure": 0.8}, {"solution_id": "", "why": "", "sure": 0.9})
    assert attribute(MISTAKE, TREE, ask)["solution_id"] == "top-a" and len(prompts) == 2
    ask, prompts = scripted_levels({"solution_id": "", "why": "", "sure": 0.9})
    assert attribute(MISTAKE, TREE, ask)["solution_id"] == "" and len(prompts) == 1


def test_a_solution_named_on_the_trace_is_offered_at_the_first_level_whatever_its_depth():
    ask, prompts = scripted_levels({"solution_id": "deep", "why": "it ran", "sure": 0.9})
    traced = dict(MISTAKE, trace=["solution deep ran"])
    assert attribute(traced, TREE, ask)["solution_id"] == "deep" and "- deep:" in prompts[0]
    ask, prompts = scripted_levels({"solution_id": "a-one", "why": "x", "sure": 0.9})
    assert attribute(MISTAKE, TREE, ask)["solution_id"] == "" and "- deep:" not in prompts[0]      # a-one is not at the top: not offered


PARTS = [{"id": "quick", "fails_when": "An everyday request was not recognised.", "solution_ids": ["sol-match", "sol-extra"]},
         {"id": "wording", "fails_when": "The reply was too long or unclear.", "solution_ids": ["sol-write"]}]


def test_attribution_by_parts_is_one_call_and_returns_the_part_and_its_solutions():
    prompts = []

    def ask(prompt):
        prompts.append(prompt)
        return json.dumps({"part_id": "quick", "why": "not recognised", "sure": 0.8})
    got = attribute(MISTAKE, [], ask, parts=PARTS)
    assert got["part_id"] == "quick" and got["solution_ids"] == ["sol-match", "sol-extra"] and got["solution_id"] == "sol-match" and len(prompts) == 1
    assert "- wording: The reply was too long or unclear." in prompts[0] and "Use no em dashes" in prompts[0]


def test_parts_fail_closed_on_cannot_tell_an_unknown_part_a_low_sure_or_no_parts():
    for reply in ({"part_id": "", "sure": 0.9}, {"part_id": "nope", "sure": 0.9}, {"part_id": "quick", "sure": 0.3}):
        assert attribute(MISTAKE, [], lambda p, r=reply: json.dumps(r), parts=PARTS)["part_id"] == ""
    assert attribute(MISTAKE, [], lambda p: "{}", parts=[{"id": "x"}])["part_id"] == ""
    assert attribute(None, [], lambda p: "{}", parts=PARTS)["solution_id"] == ""


def test_groups_and_outlets_key_on_the_part_and_keep_its_solutions():
    items = [dict(MISTAKE, part_id="quick_path", solution_ids=["answer-requests-with-practiced-operations", "match-requests-to-labeled-examples"], at="2026-01-01"), dict(MISTAKE, part_id="quick_path", solution_ids=["answer-requests-with-practiced-operations"], at="2026-01-02")]
    group = grouped(items)[0]
    assert group["part_id"] == "quick_path" and group["count"] == 2 and group["solution_id"] == "answer-requests-with-practiced-operations"
    assert [o["outlet"] for o in outlets(group)] == ["example", "metric_case"]
