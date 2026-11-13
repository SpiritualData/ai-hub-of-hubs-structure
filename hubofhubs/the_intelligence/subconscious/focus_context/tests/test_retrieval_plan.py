"""Ranked, bounded reading: a window and a status filter before any ranking, rare words beat common ones, a large relevant set is shown by TF-DF-IDF representatives plus a
digest (never everything, never a truncation), a plan is made from source descriptions only, and an unread source is never an empty one."""
import json
from datetime import date

from hubofhubs.the_intelligence.subconscious.focus_context.notes import Note, note_of
from hubofhubs.the_intelligence.subconscious.focus_context.retrieval_plan import Slice, ReadSource, plan_retrieval, read_planned, shortlist

TODAY = date(2026, 11, 13)


def goal(i, title, due, status="open", text=""):
    return Note(id=f"g{i}", title=title, text=text, due=due, status=status)


def test_a_window_and_a_status_filter_before_any_ranking():
    notes = [goal(1, "Send the offer", "2026-09-30"), goal(2, "Book the venue", "2026-11-18"), goal(3, "Send the offer", "2026-09-30", "done"), goal(4, "Plan launch", "")]
    got = shortlist(notes, Slice(window_end="2026-11-12", statuses=("open",)), today=TODAY)
    assert [n.id for n in got.notes] == ["g1"] and got.filtered_out == 3


def test_a_rare_term_outweighs_a_common_one():
    notes = [Note(id=f"n{i}", title="Webinar offer follow up", text="the webinar offer") for i in range(8)] + [Note(id="rare", title="Zapier export", text="the webinar offer")]
    got = shortlist(notes, Slice(terms=("webinar", "zapier")), budget_tokens=10 ** 6)
    assert got.notes[0].id == "rare"


def test_a_large_relevant_set_is_shown_by_representatives_and_a_digest_not_everything():
    notes = [goal(i, f"Facebook never-opener offer {i}", f"2026-09-{1 + i % 28:02d}", text="email the never-openers their offer " * 4) for i in range(120)]
    notes += [goal(900 + i, f"Mentorship page {i}", f"2026-10-{1 + i:02d}", text="landing page for mentors " * 4) for i in range(6)]
    got = shortlist(notes, Slice(statuses=("open",), order="soonest"), request="what is overdue", budget_tokens=300, today=TODAY)
    assert got.method == "representatives" and len(got.notes) < 20 and got.tokens <= 300
    assert got.left_out == got.relevant - len(got.notes) > 100 and "more not shown" in got.digest
    assert {n.title.split()[0] for n in got.notes} >= {"Facebook", "Mentorship"}      # both topic clusters are represented


def test_an_unrelated_item_is_absent():
    notes = [Note(id="a", title="Tomato bed", text="stake the tomato plants"), Note(id="b", title="Build pipeline", text="cache the build")]
    assert [n.id for n in shortlist(notes, request="what about my tomato plants?").notes] == ["a"]


def test_plan_is_made_from_source_descriptions_only_and_validated():
    seen = {}

    def ask(prompt):
        seen["prompt"] = prompt
        return json.dumps({"steps": [{"source": "goals", "window_end": "2026-11-12", "statuses": ["open"], "order": "soonest", "why": "overdue"}, {"source": "nope"}]})
    plan = plan_retrieval(ask, "what is overdue?", [ReadSource("goals", "the quest's goals with due days"), ReadSource("notes", "saved notes")], TODAY)
    assert plan.planned_by == "model" and [s.source for s in plan.steps] == ["goals"] and plan.steps[0].slice.window_end == "2026-11-12"
    assert "the quest's goals with due days" in seen["prompt"] and "Stake" not in seen["prompt"]


def test_a_failed_plan_falls_back_to_the_requests_own_words_and_a_failed_read_is_unread_not_empty():
    plan = plan_retrieval(lambda p: "not json", "tomato plants", [ReadSource("notes", "saved notes")], TODAY)
    assert plan.planned_by == "code" and plan.steps[0].slice.terms and plan.problem
    read = read_planned(plan, {"notes": lambda s: None})
    assert read.unread == ["notes"] and read.found == {}
    assert read_planned(plan, {"notes": lambda s: []}).found == {"notes": []}


def test_a_goal_row_becomes_a_note_with_due_and_status():
    n = note_of({"id": "g", "title": "Do it", "deadline": "2026-11-20T00:00", "completed": False})
    assert n.due == "2026-11-20" and n.status == "open"
