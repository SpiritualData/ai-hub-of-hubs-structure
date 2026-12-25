"""The one prompt path: forming from a solution's record, the standard reply, the knowledge threshold and the rating checks. No model is called."""
import json
from pathlib import Path

import pytest

from hubofhubs.world.model_plumbing.solution_prompts import knowledge as kn
from hubofhubs.world.model_plumbing.solution_prompts.rating import deterministic_checks
from hubofhubs.world.model_plumbing.solution_prompts.records import (CORE, VALUES_CONTEXT, PromptSolutionError, is_prompt_solution, prompt_solution,
                                                                      prompt_solutions, repo_records)
from hubofhubs.world.model_plumbing.solution_prompts.render import EXISTING, FULL_FIELDS, INTEGRATING, LEAN_FIELDS, parse, render, run_prompt
from hubofhubs.world.model_plumbing.solution_prompts.tests.support import item, records, reply

SID = "pick-a-trip-length"


def test_only_a_solution_whose_prompt_the_core_forms_is_a_prompt_solution():
    r = records()
    assert is_prompt_solution(r, SID) and SID in prompt_solutions(r) and not is_prompt_solution(r, "count-things") and not is_prompt_solution(r, "nothing")
    with pytest.raises(PromptSolutionError):
        render(r, "count-things")


def test_a_solution_marked_as_using_the_core_is_a_prompt_solution_and_keeps_what_the_core_holds():
    mark = {"knowledge_id": "k-values-t", "claim": "items", "kind": "override", "context": VALUES_CONTEXT, "solution_ids": "count-things", "status": "active"}
    r = records([mark])
    assert is_prompt_solution(r, "count-things") and "count-things" in prompt_solutions(r) and prompt_solution(r, "count-things").chain == ("count-things", CORE)
    assert render(r, "count-things").text.startswith("Question: What do you count?") and "k-values-t" not in str(render(r, "count-things").knowledge)


def test_every_marked_solution_uses_the_core_and_names_slots_it_declares():
    hub = repo_records(Path(__file__).resolve().parents[4])
    marked = {row["solution_ids"]: row["claim"] for row in hub.tables["knowledge"].values() if row.get("context") == VALUES_CONTEXT}
    assert marked
    for sid, claim in marked.items():
        spec = prompt_solution(hub, sid)
        assert {name.strip() for name in claim.split(",")} <= {s.name for s in (*spec.parameters, *spec.inputs)}, sid
        chosen = hub.tables["implementations"][f"{sid}:{spec.row['selected']}"]
        assert CORE in chosen["uses_solution_ids"].split(";"), sid


def test_the_application_question_is_first_and_every_slot_carries_its_phrase():
    text = render(records(), SID, {"budget": "500"}, fields=FULL_FIELDS).text
    assert text.startswith("Question: How many days should the trip last?")
    for phrase in ("the time of year the trip happens", "what the person can spend, as a number", "the number of days to stay", "the trip as a day count and a reason", "Choose how many days"):
        assert phrase in text
    assert "Measures of success: A day count that fits the budget." in text and "- Trips too short: People pick a length" in text
    assert "- Length fits the budget: A trip lasts as long as the money allows." in text
    assert "<budget>500</budget>" in text and "Limitations" not in text and "Metric formula" not in text and "assumed-prices" in text
    assert "duplication" not in text and "a dependency that changes without notice" in text      # the tag's risk class is named in words


def test_the_fields_the_prompt_includes_are_a_parameter():
    r = records()
    lean = render(r, SID, fields=("application_question", "inputs")).text
    assert "Purpose:" not in lean and "Outputs" not in lean and "- days:" in lean
    full = render(r, SID, fields=("purpose", "inputs", "usage_notes", "metric_formula"), limitations=True, tags=False).text
    assert "Metric formula: [(scripted-check, 1)]" in full and "Limitations: Knows no prices." in full and "assumed-prices" not in full
    with pytest.raises(PromptSolutionError):
        render(r, SID, fields=("purpose", "mystery"))


def test_parameters_are_asked_when_integrating_and_inputs_when_the_structure_exists():
    r = records()
    assert render(r, SID, fills=INTEGRATING).slots == ("season",)
    existing = render(r, SID, {"budget": "500"}, fills=EXISTING)
    assert existing.slots == ("days", "place") and existing.optional_slots == ("place",) and existing.given == ("budget",)
    schema = existing.schema
    assert sorted(schema["properties"]) == ["days", "place", "sureness"] and schema["required"] == ["days", "sureness"]
    assert schema["properties"]["sureness"]["properties"]["days"]["enum"] == ["Open", "Guessing", "Between a few", "Leaning", "Decided"]
    with pytest.raises(PromptSolutionError):
        render(r, SID, {"budget": "1", "days": "2", "place": "x"})
    with pytest.raises(PromptSolutionError):
        render(r, SID, {"nonsense": "1"})


def test_the_reply_is_read_into_values_and_certainty_per_slot():
    shown = render(records(), SID, {"budget": "500"})
    ok = parse(shown, "```json\n" + reply(days="5") + "\n```")
    assert ok.ok and ok.values == {"days": "5"} and ok.certainty == {"days": 0.75} and ok.phrases == {"days": "Leaning"}
    bad = parse(shown, json.dumps({"days": "5—ish", "color": 1, "sureness": {"days": "Maybe"}}))
    assert not bad.ok and bad.values["days"] == "5,ish" and bad.extra == ["color"] and any("Maybe" in p for p in bad.problems)
    assert parse(shown, "no json here").missing == ["days"] and parse(shown, json.dumps({"sureness": {}})).missing == ["days"]


def test_one_call_forms_asks_and_reads():
    asked, seen = [], []
    done = run_prompt(records(), SID, {"budget": "500"}, lambda p: asked.append(p) or reply(days="4"), on_render=seen.append)
    assert done.ok and done.values == {"days": "4"} and asked == [done.rendered.text] and seen == [SID]


def test_few_items_go_in_directly_and_no_retriever_is_touched():
    class Forbidden:
        def retrieve(self, *a, **k):
            raise AssertionError("a place at the threshold must not be ranked")
    for n in range(0, kn.DEFAULT_THRESHOLD + 1):
        r = records([item(i, "days") for i in range(n)])
        shown = render(r, SID, {"budget": "5"}, fields=LEAN_FIELDS + ("solution_knowledge",), knowledge=kn.DirectThenRanked(retriever=Forbidden()))
        places = {k["slot"]: k for k in shown.knowledge}
        assert places[""]["mode"] == "direct" and places[""]["total"] == 2          # the core's two lessons reach every prompt solution
        assert (places["days"]["mode"], places["days"]["total"]) == ("direct", n) if n else "days" not in places
        assert shown.text.count("Lesson number") == n


def test_the_direct_path_does_not_build_a_retriever(monkeypatch):
    monkeypatch.setattr(kn, "default_retriever", lambda: (_ for _ in ()).throw(AssertionError("built")))
    items = [kn.Item(f"k{i}", f"claim {i}", "x") for i in range(kn.DEFAULT_THRESHOLD)]
    chosen = kn.select(items, "anything")
    assert chosen.mode == "direct" and len(chosen.picked) == kn.DEFAULT_THRESHOLD and kn.select([], "q").picked == ()


def test_thousands_of_items_are_ranked_and_cut_and_a_person_comes_first():
    rows = [item(i, "days") for i in range(1500)]
    rows[900]["claim"] = "A weekend trip of three days suits a small budget."
    rows[7]["source"] = "person:the owner, 2026-12-01: \"keep trips short\""
    seen = {}

    class Spy:
        def retrieve(self, query, files, budget_tokens):
            seen["files"] = len(files)
            from hubofhubs.intelligence.subconscious.context_retriever.lexical import Bm25Body
            return Bm25Body().retrieve(query, files, budget_tokens)
    r = records(rows)
    arm = kn.DirectThenRanked(retriever=Spy())
    shown = render(r, SID, {"budget": "5"}, request="weekend trip small budget", knowledge=arm)
    days = next(k for k in shown.knowledge if k["slot"] == "days")
    assert days["mode"] == "ranked" and days["total"] == 1500 and len(days["picked"]) <= kn.DEFAULT_LIMIT and seen["files"] == 1500
    assert days["picked"][0] == "k-t-7" and "k-t-900" in days["picked"] and shown.tokens < 1500


def test_an_offered_item_is_kept_and_inactive_or_foreign_items_are_left_out():
    rows = [item(i, "days") for i in range(30)] + [item(99, "days", status="superseded"), item(98, "days", solution="other")]
    grouped = kn.items_for(records(rows), SID)
    assert len(grouped["days"]) == 30 and [i.id for i in grouped[""]][:1] == ["k-form-a-prompt-1"]
    class Path:
        def pathway(self, request):
            return [{"kind": "read", "name": "knowledge", "args": {"id": "k-t-21"}}, {"kind": "read", "name": "other", "args": {"id": "k-t-3"}}]
    assert kn.offers_from("x", [i.id for i in grouped["days"]], pathing=Path()) == ["k-t-21"]
    class Practice:
        def recall(self, request):
            return [{"knowledge": ["k-t-5", "unknown"]}]
    assert kn.offers_from("x", ["k-t-5"], practicing=Practice()) == ["k-t-5"]
    assert kn.offers_from("x", ["k-t-5"], practicing=object()) == []


def test_the_checks_pass_for_a_formed_prompt_and_fail_closed_otherwise():
    r = records()
    good = deterministic_checks(r, SID, [{"values": {"budget": "5"}, "reply": reply(days="3")}, {"values": {"budget": "5"}, "reply": "garbage", "expect_ok": False}])
    assert good.gate and good.share == 1.0 and any(c.name == "case_2_reply_fills_every_slot" for c in good.checks)
    assert not deterministic_checks(r, "count-things").gate and not deterministic_checks(r, "nothing").gate
    over = deterministic_checks(r, SID, token_budget=50)
    assert not over.gate and any("within_token_budget" in c.name and not c.ok for c in over.checks)
    unfilled = deterministic_checks(r, SID, [{"values": {"budget": "5"}, "reply": json.dumps({"sureness": {}})}])
    assert not unfilled.gate and unfilled.checks[-1].name == "case_1_reply_fills_every_slot"
    mute = deterministic_checks(records(trip={"parameters": "season", "application_question": ""}), SID)
    assert not mute.gate and "slot_phrases" in {c.name for c in mute.checks if not c.ok}


def test_a_prompt_that_asks_a_person_nothing_starts_with_its_task():
    """An application question leads to a parameter's value. A solution with nothing to choose has none, and its prompt says what to do instead."""
    r = records(trip={"application_question": ""})
    purpose = render(r, SID, form="compact").text.split("\n")[0]
    assert purpose.startswith("Task: ") and len(purpose) > len("Task: ")
    assert any(c.name.endswith("task_first") and c.ok for c in deterministic_checks(r, SID).checks)


def test_a_slot_a_used_solution_declares_is_supplied_once_by_name_and_never_asked():
    import threading, time
    calls, starts = [], []

    def prices(names, given):
        calls.append(tuple(names))
        return {"budget": ["a", "b"], "place_notes": "x"}
    shown = render(records(), SID, {"days": "3"}, suppliers={"daily-prices": prices})
    assert calls == [("budget",)] and "budget" not in shown.slots and shown.slots == ("place",)
    assert '<budget source="daily-prices">' in shown.text and {d.name: d.provenance for d in shown.data}["days"] == "given"
    assert {d.name: d.provenance for d in shown.data}["budget"] == "daily-prices"

    def failing(names, given):
        raise RuntimeError("down")
    down = render(records(), SID, suppliers={"daily-prices": failing})
    assert "budget" in down.slots and down.problems and "daily-prices failed" in down.problems[0]


def test_independent_suppliers_overlap_and_a_large_source_is_ranked_and_cut():
    import threading, time
    r = records()
    r.tables["solutions"]["other-prices"] = {"solution_id": "other-prices", "outputs": "place (where)"}
    r.tables["implementations"]["pick-a-trip-length:more"] = {"implementation_id": "pick-a-trip-length:more", "solution_id": "pick-a-trip-length", "uses_solution_ids": "other-prices"}
    gate = threading.Barrier(2, timeout=3)

    def slow(name):
        def run(names, given):
            gate.wait()      # both suppliers must be running at once to pass
            return {n: [f"line {i} about {n}" for i in range(40)] for n in names}
        return run
    shown = render(r, SID, {}, suppliers={"daily-prices": slow("a"), "other-prices": slow("b")}, request="line 7 about budget")
    big = [k for k in shown.knowledge if k.get("supplier")]
    assert {k["slot"] for k in big} == {"budget", "place"} and all(k["mode"] == "ranked" and len(k["picked"]) <= kn.DEFAULT_LIMIT for k in big)
    assert shown.text.count("line ") <= 2 * kn.DEFAULT_LIMIT and shown.slots == ("days",)


def test_the_template_is_derived_and_only_a_recorded_override_replaces_a_section():
    from hubofhubs.world.model_plumbing.solution_prompts.render import template_of
    r = records()
    plain = template_of(r, SID, fills="parameters")
    assert "{budget}" in plain and "{knowledge}" in plain and plain.startswith("Question: How many days") and "500" not in plain
    row = {"knowledge_id": "k-over-1", "claim": "Approach: use the budget first.", "kind": "override", "source": "chosen", "solution_ids": SID, "status": "active", "context": "section:approach"}
    shown = render(records([row]), SID, fields=FULL_FIELDS)
    assert "Approach: use the budget first." in shown.text and "Weigh the budget against the places named." not in shown.text and shown.overrides == ("k-over-1",)
    assert "k-over-1" not in [i for k in shown.knowledge for i in k["picked"]]      # an override is never carried as knowledge
    assert "Approach: Weigh the budget" in render(records(), SID, fields=FULL_FIELDS).text


def test_a_verifier_checks_a_slot_after_the_reply():
    done = run_prompt(records(), SID, {"budget": "1"}, lambda p: reply(days="x"), verify={"days": lambda v: [] if str(v).isdigit() else ["not a day count"]})
    assert not done.ok and done.problems == ["days: not a day count"]


def test_the_spec_writer_drafts_a_row_that_uses_the_core_and_checks_each_field():
    from hubofhubs.world.model_plumbing.solution_prompts.spec_writer import SpecDraft, verifiers
    asked = []
    row = {"spec_name": "Classify an urgency", "spec_purpose": "Say whether a request is urgent.", "spec_approach": "Read the deadline.", "spec_application_question": "How urgent is it?",
           "spec_parameters": [], "spec_inputs": [{"name": "request", "what": "the request in words"}], "spec_outputs": [{"name": "urgent", "what": "yes or no"}]}
    writer = SpecDraft()
    done = writer.draft("Classify a request as urgent or not.", lambda p: asked.append(p) or reply(**row))
    assert done["ok"] and "specializes" not in done["row"] and done["uses"] == CORE and done["mark"]["context"] == VALUES_CONTEXT and done["mark"]["claim"] == "request"
    assert done["row"]["inputs"] == "request (the request in words)" and done["row"]["parameters"] == "None."
    assert "a prompt joined by ', and' or asking two things is two fields" in asked[0]      # a claim of ESOI's specification writing, word for word
    bad = writer.draft("x", lambda p: reply(**dict(row, spec_application_question="Say it.", spec_inputs=[{"name": "request", "what": ""}])))
    assert not bad["ok"] and any("question" in p for p in bad["problems"]) and any("no explanatory phrase" in p for p in bad["problems"])
    assert set(verifiers()) >= {"spec_name", "spec_inputs", "spec_application_question"}


def test_a_revision_keeps_what_it_was_given_and_asks_only_the_rest():
    from hubofhubs.world.model_plumbing.solution_prompts.spec_writer import SpecDraft
    asked = []
    existing = {"name": "Classify", "purpose": "Say whether urgent.", "approach": "Read.", "application_question": "How urgent?", "parameters": "None.", "inputs": "request (words)"}
    done = SpecDraft().draft("x", lambda p: asked.append(p) or reply(spec_outputs=[{"name": "urgent", "what": "yes or no"}]), existing=existing)
    assert "spec_outputs" in asked[0] and done["row"]["outputs"] == "urgent (yes or no)" and done["row"]["name"] == "Classify"


def test_the_default_is_lean_and_a_recorded_fields_parameter_changes_it_for_one_solution():
    lean = render(records(), SID, {"budget": "500"})
    assert lean.fields == LEAN_FIELDS and "Purpose:" not in lean.text and "Measures of success: A day count that fits the budget." in lean.text and "applying the solution" not in lean.text
    assert "- days: the number of days to stay" in lean.text and "Fill:" not in lean.text and "<budget>500</budget>" in lean.text and "Outputs" not in lean.text and "Lesson" not in lean.text
    assert all(level in lean.text for level in ("Open", "Guessing", "Between a few", "Leaning", "Decided")) and "the person does not know" not in lean.text
    row = {"knowledge_id": "k-fields", "claim": "application_question, slots, purpose, certainty_levels", "kind": "override", "source": "chosen", "solution_ids": SID, "status": "active", "context": "parameter:fields"}
    recorded = render(records([row]), SID, {"budget": "500"})
    assert recorded.fields == ("application_question", "slots", "purpose", "certainty_levels") and "Purpose: Choose how many days" in recorded.text and "the person does not know" in recorded.text
    assert render(records([row]), SID, {"budget": "500"}, fields=LEAN_FIELDS).fields == LEAN_FIELDS and lean.tokens < render(records(), SID, {"budget": "500"}, fields=FULL_FIELDS).tokens


def test_there_is_one_reply_shape_and_a_value_that_is_an_object_is_kept_whole():
    shown = render(records(), SID, {"budget": "500"})
    pair = parse(shown, json.dumps({"days": 3, "sureness": {"days": "Leaning"}}))
    assert pair.ok and pair.values == {"days": 3} and pair.certainty == {"days": 0.75}
    earlier = parse(shown, json.dumps({"values": {"days": {"value": 3, "certainty": "Leaning"}}}))
    assert not earlier.ok and earlier.missing == ["days"]
    held = parse(shown, json.dumps({"days": {"value": 3, "certainty": "x"}, "sureness": {"days": "Leaning"}}))
    assert held.ok and held.values == {"days": {"value": 3, "certainty": "x"}}


def test_a_prompt_speaks_of_its_task_and_never_of_why_prompts_are_records():
    from hubofhubs.world.model_plumbing.solution_prompts.records import repo_records
    from pathlib import Path
    core = records().tables["solutions"][CORE]
    linked = render(records(trip={"problem_ids": "p-short;" + core["problem_ids"], "ideal_ids": "i-fit;" + core["ideal_ids"]}), SID, {"budget": "500"}).text
    assert "Trips too short" in linked and "Length fits the budget" in linked
    assert "Prompts written by hand" not in linked and "Every prompt is a solution" not in linked
    told = deterministic_checks(records(trip={"measures_of_success": "As good as the hand-written prompt it replaced, within 1.5 times its tokens."}), SID)
    assert not told.gate and any("speaks_of_the_task" in c.name and not c.ok for c in told.checks)
    hub = repo_records(Path(__file__).resolve().parents[4])
    failed = {sid: deterministic_checks(hub, sid).as_dict()["failed"] for sid in prompt_solutions(hub)}
    assert len(failed) >= 11 and not any(failed.values()), failed
