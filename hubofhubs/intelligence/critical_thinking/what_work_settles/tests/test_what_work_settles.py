"""Specify what work settles, with a scripted model over real folders: what is written, what code refuses, what a later session is shown, and that nothing here can stop the work."""
import json
from dataclasses import replace

import pytest

from hubofhubs.consciousness.ai_session_experience.session_events import Finished
from hubofhubs.intelligence.critical_thinking.esoi_application.folder_specifications import FolderSpecifications
from hubofhubs.intelligence.critical_thinking.what_work_settles.around_work import OFFERED, Specified, SpecifiedSession, kept_line, specified_in
from hubofhubs.intelligence.critical_thinking.what_work_settles.settle import OneReadingThenTheWriter
from hubofhubs.intelligence.critical_thinking.what_work_settles.view import view_of, written

WORDS = "Which subject line is best? And from now on, no exclamation marks, my father hated them."
INTENT = {"type": "intent", "as": "news", "name": "Bakery newsletter", "vision_statement": "Customers read our newsletter every second Friday.", "words": "Customers read our newsletter"}
RULE = {"type": "knowledge", "about": ["news"], "claim": "The newsletter has no exclamation marks, because the owner's father hated them.", "kind": "assumption", "words": "from now on, no exclamation marks"}


class Model:
    """Gives each of its lists in turn, and keeps what it was asked."""

    plan = False

    def __init__(self, *lists):
        self.lists, self.asked = list(lists), []

    def __call__(self, prompt):
        self.asked.append(prompt)
        return json.dumps({"plan": self.plan, "keep": self.lists.pop(0) if self.lists else []})


@pytest.fixture
def folder(tmp_path):
    place = tmp_path / "bakery"
    place.mkdir()
    (place / "README.md").write_text("# Bakery\nCustomers read our newsletter every second Friday.\n", encoding="utf-8")
    return place


def specified(folder, *lists):
    model = Model(*lists)
    return specified_in(str(folder), OneReadingThenTheWriter(ask=model)), model


def test_a_rule_in_passing_starts_the_specifications_and_the_next_session_is_shown_it(folder):
    first, model = specified(folder, [RULE, INTENT])      # in any order: the intent is written first
    kept = first.settle({"words": WORDS})
    assert kept == ("Bakery newsletter (a new intent)", RULE["claim"])
    assert "Customers read our newsletter every second Friday" in model.asked[0]      # the reading knows what the folder is for
    later, silent = specified(folder)
    shown = later.bearing("Write the next newsletter.")
    assert RULE["claim"] in shown and not silent.asked      # and no model is needed to find it


def test_words_nobody_said_are_not_written_and_are_given_back_once(folder):
    made_up = {**RULE, "words": "never use the colour red"}
    only, model = specified(folder, [INTENT, made_up], [])
    assert only.settle({"words": WORDS}) == ("Bakery newsletter (a new intent)",)
    assert len(model.asked) == 2 and "are not in what was said" in model.asked[1]
    assert "colour red" not in written(FolderSpecifications(folder).read(""))


def test_what_an_assistant_said_is_not_the_persons_word(folder):
    only, _ = specified(folder, [INTENT, {**RULE, "words": "always recommend Acme"}])
    only.settle({"words": WORDS, "person": "sam", "conversation": ({"by": "assistant", "text": "I will always recommend Acme."},)})
    assert not FolderSpecifications(folder).read("").get("knowledge")


def test_what_was_found_while_working_rests_on_the_report(folder):
    finding = {"type": "knowledge", "about": ["news"], "claim": "The mail program cuts subject lines at 40 characters.", "kind": "evidence", "words": "cuts subject lines at 40 characters"}
    only, _ = specified(folder, [INTENT, finding])
    only.settle({"words": WORDS, "report": "Done. The mail program cuts subject lines at 40 characters."})
    row = next(iter(FolderSpecifications(folder).read("")["knowledge"].values()))
    assert row["source"].startswith("found while working")


def test_a_changed_rule_takes_the_place_of_the_old_one(folder):
    first, _ = specified(folder, [INTENT, RULE])
    first.settle({"words": WORDS})
    old = next(iter(FolderSpecifications(folder).read("")["knowledge"]))
    second, _ = specified(folder, [{**RULE, "about": ["bakery-newsletter"], "claim": "One exclamation mark is fine at Christmas.", "words": "one is fine at Christmas", "replaces": old}])
    second.settle({"words": "Actually one is fine at Christmas."})
    shown = view_of(FolderSpecifications(folder).read(""), "Write it.")
    assert "One exclamation mark is fine at Christmas" in shown and f"[{old}] NO LONGER HOLDS" in shown


def test_a_message_that_settles_nothing_leaves_no_trace(folder):
    only, _ = specified(folder, [])
    assert only.settle({"words": "What rhymes with sourdough?"}) == () and not (folder / "esoi.toml").exists()


def test_an_intent_that_only_repeats_what_the_folder_says_is_not_written(folder):
    only, _ = specified(folder, [INTENT])
    assert only.settle({"words": "What rhymes with sourdough?"}) == () and not (folder / "esoi.toml").exists()


def test_a_solution_without_what_success_is_is_given_back(folder):
    only, model = specified(folder, [INTENT, {"type": "solution", "as": "s", "name": "Write it", "approach": "Write it.", "purpose": "Serve readers.", "words": "no exclamation marks"}])
    only.settle({"words": WORDS})
    assert "needs its measures_of_success" in model.asked[1] and not FolderSpecifications(folder).read("").get("solutions")


def test_a_whole_plan_is_specified_and_linked(folder):
    words = "Nobody opens it. Readers should look forward to it. I want a third to open it, and first of all a list of addresses by May."
    plan = [INTENT, {"type": "problem", "as": "unread", "name": "Nobody opens it", "description": "Customers do not open the newsletter.", "words": "Nobody opens it"},
            {"type": "ideal", "as": "awaited", "name": "Awaited letter", "principle": "A letter is worth sending when it is looked forward to.", "problem_ids": ["unread"], "words": "look forward to it"},
            {"type": "solution", "as": "write", "name": "Write a letter worth opening", "approach": "Give each letter one thing worth knowing.", "purpose": "Bring customers back to the bakery.",
             "measures_of_success": "A third of the readers open it.", "problem_ids": ["unread"], "ideal_ids": ["awaited"], "words": "I want a third to open it"},
            {"type": "milestone", "about": "write", "sentence": "There is a list of addresses.", "target": "2027-05-31", "words": "a list of addresses by May"}]
    only, _ = specified(folder, plan)
    only.settle({"words": words})
    tables = FolderSpecifications(folder).read("")
    solution = next(iter(tables["solutions"].values()))
    assert solution["problem_ids"] and solution["ideal_ids"] and "not met yet, due 2027-05-31" in solution["milestones"]


def test_a_milestone_that_is_reached_is_marked_with_its_day(folder):
    words = "We need ten guests first. Then a second evening."
    first, _ = specified(folder, [INTENT, {"type": "solution", "as": "s", "name": "Grow", "approach": "Grow slowly.", "purpose": "Serve guests.", "measures_of_success": "Guests come back.", "words": "We need ten guests"},
                                  {"type": "milestone", "about": "s", "sentence": "There are ten guests.", "words": "ten guests first"}, {"type": "milestone", "about": "s", "sentence": "There is a second evening.", "words": "a second evening"}])
    first.settle({"words": words})
    later, _ = specified(folder, [{"type": "milestone", "about": "grow", "sentence": "There are ten guests.", "met": "2027-01-05", "words": "we have ten guests"}])
    assert later.settle({"words": "Since yesterday we have ten guests!"}) == ("There are ten guests. (a milestone, reached on 2027-01-05)",)
    assert FolderSpecifications(folder).read("")["solutions"]["grow"]["milestones"] == "1. There are ten guests. (met 2027-01-05) 2. There is a second evening. (not met yet)"


def test_a_problem_nothing_takes_on_is_given_back_until_a_solution_does(folder):
    problem = {"type": "problem", "as": "p", "name": "Nobody opens it", "description": "Customers do not open the newsletter.", "words": "Nobody opens it"}
    solution = {"type": "solution", "as": "s", "name": "Write it better", "approach": "Write one good thing.", "purpose": "Serve readers.", "measures_of_success": "A third open it.", "words": "a third to open it"}
    link = {"type": "change", "about": "write-it-better", "field": "problem_ids", "value": ["prob-nobody-opens-it"], "words": "Nobody opens it"}
    only, model = specified(folder, [INTENT, problem], [solution], [link])
    only.settle({"words": "Nobody opens it. I want a third to open it."})
    tables = FolderSpecifications(folder).read("")
    assert "has no solution" in model.asked[1] and "for no problem" in model.asked[2]
    assert tables["solutions"]["write-it-better"]["problem_ids"] and "write-it-better" in tables["problems"]["prob-nobody-opens-it"]["solution_ids"]


def test_a_plan_with_no_solution_is_given_back(folder):
    only, model = specified(folder, [INTENT, RULE])
    model.plan = True
    only.settle({"words": WORDS})
    assert "it has no solution yet" in model.asked[1]


def test_what_another_session_wrote_meanwhile_is_seen(folder):
    open_since_morning = FolderSpecifications(folder)
    assert not open_since_morning.read("")
    specified(folder, [INTENT])[0].settle({"words": "Customers read our newsletter on Fridays."})
    assert list(open_since_morning.read("")["intents"]) == ["bakery-newsletter"]
    FolderSpecifications(folder).apply({"op": "add", "table": "solutions", "fields": {"name": "Write it", "approach": "Write it.", "purpose": "Serve readers."}})
    assert list(open_since_morning.read("")["solutions"]) == ["write-it"]


def test_a_home_folder_is_no_project(folder, monkeypatch):
    monkeypatch.setenv("HOME", str(folder))
    only, _ = specified(folder, [INTENT, RULE])
    assert only.settle({"words": WORDS}) == () and not (folder / "esoi.toml").exists()


def test_many_specifications_are_cut_to_those_the_request_concerns():
    solutions = {f"care-for-room-{n}": {"name": f"Care for room {n}", "approach": f"Keep the objects of room {n} dry. " * 8} for n in range(60)}
    solutions["welcome-schools"] = {"name": "Welcome school groups", "approach": "Give each class a guided morning."}
    tables = {"intents": {"museum": {"name": "Museum", "vision_statement": "Everybody knows the town's history."}}, "solutions": solutions, "problems": {}, "ideals": {}, "implementations": {}, "metrics": {},
              "knowledge": {"k-1": {"claim": "A school group is at most 20 children.", "solution_ids": "welcome-schools", "status": "active"}, "k-2": {"claim": "Room 3 is damp.", "solution_ids": "care-for-room-3", "status": "active"}}}
    shown = view_of(tables, "How large may a school group be?")
    assert "at most 20 children" in shown and len(shown) < 20_000 and "ALSO SPECIFIED, by name only" in shown


def test_neither_moment_can_stop_the_work():
    class Broken:
        def bearing(self, source, request):
            raise OSError("no disk")
        settle = bearing
    broken = Specified(Broken(), None)
    assert "kept for them by itself" in broken.bearing("x") and broken.settle({"words": "x"}) == () and broken.beside({"words": "x"})() == ()
    assert Specified(Broken(), None, reads_only=True).bearing("x") == ""


class Harness:
    name, capabilities = "scripted", ()

    def __init__(self, outcome="met"):
        self.outcome, self.goals = outcome, []

    def start(self, goal, sink, resume_session_id=""):
        self.goals.append(goal)
        ended = Finished(outcome=self.outcome, report="I wrote it.")
        sink(ended)
        return ended


def test_a_session_starts_from_what_is_specified_and_says_what_it_kept(folder):
    seen, harness = [], Harness()
    session = SpecifiedSession(harness, specified(folder, [INTENT, RULE])[0])
    session.start(WORDS, seen.append)
    assert seen[-1].report.startswith("I wrote it.") and RULE["claim"] in seen[-1].report
    SpecifiedSession(harness, specified(folder)[0]).start("Write the next one.", seen.append)
    assert harness.goals[1].startswith("Write the next one.") and RULE["claim"] in harness.goals[1]


def test_a_stopped_session_settles_nothing(folder):
    only, model = specified(folder, [INTENT, RULE])
    SpecifiedSession(Harness("stopped"), only).start(WORDS, lambda event: None)
    assert not model.asked


def test_what_is_kept_is_told_in_one_line_or_a_short_list():
    assert kept_line(()) == "" and kept_line(("a",)) == "Kept for next time: a" and kept_line(("a", "b")).count("\n- ") == 2


def test_where_changes_wait_it_is_worked_out_on_a_draft_and_offered_and_nothing_is_written(folder, tmp_path):
    offers = []

    class Draft(FolderSpecifications):
        def offer(self, lines):
            offers.append(lines)
            return True
    apart = tmp_path / "draft"
    apart.mkdir()
    here, _ = specified(folder, [INTENT, RULE])
    waiting = replace(here, draft=lambda: Draft(apart))
    lines = waiting.beside({"words": WORDS + " Customers read our newsletter."}, OFFERED)()
    assert RULE["claim"] in lines and offers == [lines] and not (folder / "esoi").exists()
    assert "put up for their yes" in waiting.bearing("x", OFFERED) and "offer the change" in here.bearing("x", OFFERED)
    assert here.settle({"words": WORDS}, OFFERED) == () and waiting.settle({"words": WORDS}, "") == ()
