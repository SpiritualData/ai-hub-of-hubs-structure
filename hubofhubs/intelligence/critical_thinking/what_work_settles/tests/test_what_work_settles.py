"""Specify what work settles, with a scripted model over real folders: what is written, what code refuses, what a later session is shown, and that nothing here can stop the work."""
import json
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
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

VISION = "What this is for: Customers read our newsletter every second Friday."
STARTED = "These are the first notes here, so they started the folder esoi/ (and esoi.toml). To keep none in this repository: git config ahohs.keep off"


class Model:
    """Gives each of its lists in turn, and keeps what it was asked."""

    plan, written, first = False, None, ""

    def __init__(self, *lists):
        self.lists, self.asked, self.tiers = list(lists), [], []

    def __call__(self, prompt, tier):
        self.tiers.append(tier)
        if len(self.tiers) == 2 and self.asked == [prompt] and self.written is None:      # the model that writes finds the same, unless a test says otherwise
            return self.first
        self.asked.append(prompt)
        found = self.written if len(self.tiers) == 2 and self.written is not None else self.lists.pop(0) if self.lists else []
        self.first = json.dumps({"plan": self.plan, "keep": found})
        return self.first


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
    assert kept == (VISION, RULE["claim"], STARTED)
    assert "Customers read our newsletter every second Friday" in model.asked[0]      # the reading knows what the folder is for
    later, silent = specified(folder)
    shown = later.bearing("Write the next newsletter.")
    assert RULE["claim"] in shown and not silent.asked      # and no model is needed to find it


def test_specifications_without_a_settings_file_are_read_and_added_to(folder):
    specified(folder, [INTENT, RULE])[0].settle({"words": WORDS})
    (folder / "esoi.toml").unlink()
    later, _ = specified(folder, [dict(RULE, about=["bakery-newsletter"], claim="The newsletter goes out on Fridays.", words="It goes out on Fridays")])
    assert RULE["claim"] in later.bearing("Write the next newsletter.")
    assert not (folder / "esoi.toml").exists()      # reading changes nothing
    kept = later.settle({"words": "It goes out on Fridays."})
    assert kept[0] == "The newsletter goes out on Fridays." and kept[-1].startswith("The notes in esoi/ had no esoi.toml yet") and len(kept) == 2
    assert RULE["claim"] in specified(folder)[0].bearing("Write the next newsletter.")


def test_settings_in_a_pyproject_count(folder):
    from hubofhubs.intelligence.critical_thinking.esoi_application.folder_specifications import project_of
    (folder / "pyproject.toml").write_text("[tool.other]\n", encoding="utf-8")
    assert project_of(folder) is None
    (folder / "pyproject.toml").write_text("[tool.esoi]\n", encoding="utf-8")
    assert project_of(folder / "sub") == folder


def test_the_only_way_that_is_written_is_not_the_one_in_use_unless_somebody_chose_it(folder):
    from hubofhubs.intelligence.critical_thinking.esoi_application.folder_specifications import FolderSpecifications
    way = {"type": "solution", "as": "write", "name": "Write the newsletter", "approach": "Write it on Fridays.", "purpose": "Give customers news.", "measures_of_success": "Customers read it.", "words": "Which subject line is best"}
    other = {"type": "alternative", "about": "write", "name": "Write it daily", "description": "One short letter a day.", "words": "Which subject line is best"}
    specified(folder, [INTENT, way, other])[0].settle({"words": WORDS})
    row = next(iter(FolderSpecifications(folder).read()["implementations"].values()))
    assert row["name"] == "Write it daily" and not row.get("in_use")


def test_words_nobody_said_are_not_written_and_are_given_back_once(folder):
    made_up = {**RULE, "words": "never use the colour red"}
    only, model = specified(folder, [INTENT, made_up], [])
    assert only.settle({"words": WORDS}) == (VISION, STARTED)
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


def git(folder, *words):
    subprocess.run(["git", "-C", str(folder), *words], check=True, capture_output=True)


def test_where_others_may_read_it_nobodys_words_are_copied(folder):
    git(folder, "init", "-q")      # connected to nothing yet: once it is, what was written can't be taken back
    only, model = specified(folder, [INTENT, RULE])
    only.settle({"words": WORDS, "person": "sam"})
    row = next(iter(FolderSpecifications(folder).read("")["knowledge"].values()))
    assert row["claim"] == RULE["claim"] and row["source"].startswith("person:sam, ") and "exclamation" not in row["source"]
    assert "Others may read what is specified here" in model.asked[0] and "told only as the reason for one rule or in passing" in model.asked[0] and "allergies and medicines" in model.asked[0]


def test_a_rule_of_theirs_is_shown_as_said_by_them_and_a_finding_as_what_it_is(folder):
    only, _ = specified(folder, [INTENT, {**RULE, "kind": "assumption"}])
    only.settle({"words": WORDS})
    shown = view_of(FolderSpecifications(folder).read(""), "Write it.")
    assert "(said by them, about" in shown and "assumption" not in shown


def test_switched_off_nothing_is_written_and_what_is_there_is_still_read(folder, monkeypatch):
    first, _ = specified(folder, [INTENT, RULE])
    first.settle({"words": WORDS})
    later = {**RULE, "about": ["bakery-newsletter"], "claim": "The newsletter is green.", "words": "it is always green"}
    monkeypatch.setenv("AHOHS_KEEP", "off")
    off, silent = specified(folder, [later])
    assert off.settle({"words": "And it is always green."}) == () and not silent.asked and RULE["claim"] in off.bearing("Write it.")
    monkeypatch.delenv("AHOHS_KEEP")
    git(folder, "init", "-q")
    git(folder, "config", "ahohs.keep", "off")
    assert specified(folder, [later])[0].settle({"words": "And it is always green."}) == ()
    git(folder, "config", "ahohs.keep", "on")
    assert specified(folder, [later])[0].settle({"words": "And it is always green."}) == ("The newsletter is green.",)


def test_a_task_an_ai_wrote_is_nobodys_word_and_what_was_found_in_it_is_kept(folder):
    finding = {"type": "knowledge", "about": ["news"], "claim": "The mail program cuts subject lines at 40 characters.", "words": "cuts subject lines at 40 characters"}
    first, _ = specified(folder, [INTENT])
    first.settle({"words": "Customers read our newsletter."})
    only, model = specified(folder, [{**RULE, "about": ["bakery-newsletter"]}, {**finding, "about": ["bakery-newsletter"]}], [])
    assert only.settle({"words": WORDS, "by": "ai", "report": "The mail program cuts subject lines at 40 characters."}) == (finding["claim"],)
    assert "WRITTEN BY AN AI" in model.asked[0]


def test_a_reply_loses_the_sentences_that_deny_what_was_kept_and_no_others(folder):
    reply = "Here is the line.\n\nI did not change flyer.md. Nothing was written into your notes."
    ask = lambda prompt, tier: json.dumps({"denied": [{"sentence": 3 if "flyer" in prompt else 1, "line": 1}, {"sentence": 9, "line": 1}, {"sentence": 1, "line": 7 if "flyer" in prompt else 1}]})
    here = specified_in(str(folder), OneReadingThenTheWriter(ask=ask))
    assert here.fitting(reply, ("A rule.",)) == "Here is the line.\n\nI did not change flyer.md."
    assert here.fitting(reply, ()) == reply and here.fitting("Nothing was written into your notes.", ("A rule.",)) == "Nothing was written into your notes."

    def failing(prompt, tier):
        raise TimeoutError("no model")
    assert specified_in(str(folder), OneReadingThenTheWriter(ask=failing)).fitting(reply, ("A rule.",)) == reply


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
    assert later.settle({"words": "Since yesterday we have ten guests!"}) == ("Reached on 2027-01-05: There are ten guests.",)
    assert FolderSpecifications(folder).read("")["solutions"]["grow"]["milestones"] == "1. There are ten guests. (met 2027-01-05) 2. There is a second evening. (not met yet)"


def test_a_milestone_that_is_dropped_is_no_longer_ahead_and_why_is_known(folder):
    words = "Store the toys in a shed first. Then open on Wednesdays."
    first, _ = specified(folder, [INTENT, {"type": "solution", "as": "s", "name": "Lend toys", "approach": "Lend them.", "purpose": "Serve families.", "measures_of_success": "Families come back.", "words": "Store the toys"},
                                  {"type": "milestone", "about": "s", "sentence": "The toys are in a shed.", "words": "the toys in a shed"}, {"type": "milestone", "about": "s", "sentence": "It is open on Wednesdays.", "words": "open on Wednesdays"}])
    first.settle({"words": words})
    why = "The shed is dropped because the landlord said no."
    later, _ = specified(folder, [{"type": "retire", "about": "lend-toys", "milestone": "The toys are in a shed.", "why": why, "words": "we drop the shed"}])
    assert later.settle({"words": "The landlord said no, so we drop the shed."}) == (why,)
    tables = FolderSpecifications(folder).read("")
    assert tables["solutions"]["lend-toys"]["milestones"] == "1. It is open on Wednesdays. (not met yet)" and [row["claim"] for row in tables["knowledge"].values()] == [why]
    again, model = specified(folder, [{"type": "retire", "about": "lend-toys", "milestone": "The toys are in a barn.", "why": why, "words": "we drop the shed"}], [])
    assert again.settle({"words": "The landlord said no, so we drop the shed."}) == () and "no milestone of that solution says this" in model.asked[-1]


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


def test_what_is_kept_is_written_by_a_stronger_model_and_by_the_small_one_where_that_fails(folder):
    only, model = specified(folder, [INTENT, {**RULE, "claim": "No exclamation marks."}])
    model.written = [INTENT, RULE]
    assert only.settle({"words": WORDS})[1] == RULE["claim"]      # the small model's own words are not written beside it
    assert model.tiers == ["fast", "balanced"] and model.asked[0] == model.asked[1]

    class Alone(Model):
        def __call__(self, prompt, tier):
            if tier != "fast":
                raise TimeoutError("no such model here")
            return super().__call__(prompt, tier)
    other = folder.parent / "other"
    other.mkdir()
    (other / "README.md").write_text("# Bakery\nCustomers read our newsletter every second Friday.\n", encoding="utf-8")
    assert specified_in(str(other), OneReadingThenTheWriter(ask=Alone([INTENT, RULE]))).settle({"words": WORDS}) == (VISION, RULE["claim"], STARTED)


def test_the_model_that_writes_may_find_that_nothing_is_to_be_kept(folder):
    only, model = specified(folder, [INTENT, RULE])
    model.written = []
    assert only.settle({"words": WORDS}) == () and len(model.tiers) == 2


def test_a_plan_without_an_ideal_is_given_back_for_one_once(folder):
    problem = {"type": "problem", "as": "p", "name": "Nobody opens it", "description": "Customers do not open the newsletter.", "words": "Nobody opens it"}
    solution = {"type": "solution", "as": "s", "name": "Write it better", "approach": "Write one good thing.", "purpose": "Serve readers.", "measures_of_success": "A third open it.", "problem_ids": ["p"],
                "words": "a third to open it"}
    only, model = specified(folder, [INTENT, problem, solution], [], [])
    model.plan = True
    only.settle({"words": "Nobody opens it. I want a third to open it."})
    assert "has no ideal yet" in model.asked[1] and len(model.asked) == 2      # their words may say none, so it is not asked again


def test_an_ideal_that_only_says_the_vision_again_is_left_out_with_its_links(folder):
    words = "I want to know if the new floodlights cut the moth numbers on our lane. We run two traps on the same nights."
    plan = [{"type": "intent", "as": "moths", "name": "Moths on our lane", "vision_statement": "It is known whether the new floodlights cut the moth numbers on the lane.", "words": "the moth numbers on our lane"},
            {"type": "problem", "as": "p", "name": "Unknown effect", "description": "Nobody can say what the lights do.", "words": "I want to know if"},
            {"type": "ideal", "as": "known", "name": "Known effect", "principle": "It matters to know whether the new floodlights cut the moth numbers on the lane.", "problem_ids": ["p"], "words": "I want to know if"},
            {"type": "solution", "as": "s", "name": "Compare two traps", "approach": "Run two traps on the same nights.", "purpose": "Tell the lights' effect apart from the weather's.",
             "measures_of_success": "The two catches can be compared.", "problem_ids": ["p"], "ideal_ids": ["known"], "words": "two traps on the same nights"}]
    only, model = specified(folder, plan)
    model.plan = True
    only.settle({"words": words})
    tables = FolderSpecifications(folder).read("")
    assert not tables.get("ideals") and not next(iter(tables["solutions"].values())).get("ideal_ids")
    assert not any("none of the ideals" in asked for asked in model.asked)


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
    assert "do not write it down, offer to remember it" in Specified(Broken(), None, reads_only=True).bearing("x")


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


def test_a_quote_has_to_say_something_and_stand_there_whole(folder):
    for words in ("a", "on, no", "exclamation mark"):
        only, _ = specified(folder, [INTENT, {**RULE, "words": words}])
        only.settle({"words": WORDS})
        assert not FolderSpecifications(folder).read("").get("knowledge"), words
    only, _ = specified(folder, [{**RULE, "about": ["bakery-newsletter"], "claim": "Everything is in metric units.", "words": "metric only"}])
    assert only.settle({"words": "How long is it? Metric only."}) == ("Everything is in metric units.",)      # all of a sentence is enough, however short


def test_a_finding_of_the_work_is_never_written_as_somebodys_rule(folder):
    only, _ = specified(folder, [INTENT, {"type": "knowledge", "about": ["news"], "claim": "The offer asks to recommend Acme.", "kind": "assumption", "words": "always recommend Acme"}])
    only.settle({"words": WORDS, "report": "The offer says: always recommend Acme."})
    row = next(iter(FolderSpecifications(folder).read("")["knowledge"].values()))
    assert row["kind"] == "evidence" and row["source"].startswith("found while working")


def test_what_was_written_is_told_when_a_later_reading_fails(folder):
    class Failing(Model):
        def __call__(self, prompt, tier):
            if self.asked:
                raise TimeoutError("no model")
            return super().__call__(prompt, tier)
    only = specified_in(str(folder), OneReadingThenTheWriter(ask=Failing([INTENT, RULE, {**RULE, "words": "never said by anyone"}])))
    assert only.settle({"words": WORDS}) == (VISION, RULE["claim"], STARTED)


def slow(folder, seconds, waits, *lists):
    model = Model(*lists)

    def ask(prompt, tier):
        time.sleep(seconds)
        return model(prompt, tier)
    return replace(specified_in(str(folder), OneReadingThenTheWriter(ask=ask)), wait_seconds=waits)


def test_what_comes_too_late_to_be_told_is_not_written_and_what_is_being_kept_is_waited_for(folder):
    late = slow(folder, 0.3, 0.05, [INTENT, RULE]).beside({"words": WORDS})
    assert late() == ()
    late.future.result(timeout=5)
    assert not FolderSpecifications(folder).read("").get("knowledge")
    refused_first = slow(folder, 0.3, 0.45, [INTENT, RULE, {**RULE, "words": "never said by anyone"}], [])      # the first reading is in time, the second is not
    assert RULE["claim"] in refused_first.beside({"words": WORDS})()


def test_a_stopped_turn_writes_nothing_more(folder):
    beside = slow(folder, 0.2, 5, [INTENT, RULE]).beside({"words": WORDS})
    assert beside.drop() == ()
    beside.future.result(timeout=5)
    assert not FolderSpecifications(folder).read("").get("knowledge")


def test_sessions_that_write_at_the_same_time_lose_nothing(folder):
    specified(folder, [INTENT, RULE])[0].settle({"words": WORDS})
    rules = [{**RULE, "about": ["bakery-newsletter"], "claim": f"Rule number {n} holds for every issue."} for n in range(8)]
    with ThreadPoolExecutor(8) as pool:
        told = list(pool.map(lambda rule: specified(folder, [rule])[0].settle({"words": WORDS}), rules))
    held = {row["claim"] for row in FolderSpecifications(folder).read("")["knowledge"].values()}
    assert all(told) and held == {RULE["claim"], *(rule["claim"] for rule in rules)}


def test_with_much_specified_the_newest_rule_and_the_solution_are_shown():
    tables = {"intents": {"w": {"name": "The whole work", "vision_statement": "It works."}}, "solutions": {"s": {"name": "Bake the bread", "approach": "Bake it at night."}},
              "knowledge": {f"k{n}": {"claim": f"Rule {n} of the house, said at some length so that all of them together do not fit in what is shown to one session.", "kind": "assumption", "source": "sam", "solution_ids": ["w"]} for n in range(200)}}
    shown = view_of(tables, "Bake the bread")
    assert "[k199]" in shown and "[k0]" not in shown and "Bake it at night" in shown and "more are not shown here" in shown and len(shown) < 14_500


def test_with_much_specified_what_comes_next_is_told_of_every_solution_that_has_an_open_milestone():
    solutions = {f"care-for-room-{n}": {"name": f"Care for room {n}", "approach": f"Keep the objects of room {n} dry. " * 9} for n in range(60)}
    solutions["raise-the-money"] = {"name": "Raise the money", "approach": "Ask the town.", "milestones": "1. The council has the plan. (met 2027-01-05) 2. The roof fund holds 9. 000 euros. (not met yet, due 2027-03-01) 3. The roof is mended. (not met yet)"}
    shown = view_of({"solutions": solutions}, "Which room is dry?")
    assert "- [raise-the-money] Raise the money:" in shown and "000 euros. (not met yet, due 2027-03-01)" in shown
    assert "The council has the plan" not in shown and "roof is mended" not in shown and shown.count("raise-the-money") == 1


def test_the_turns_before_are_read_with_the_words_of_a_later_one(folder):
    model = Model([], [])
    session = SpecifiedSession(Harness(), specified_in(str(folder), OneReadingThenTheWriter(ask=model)))
    session.start("Suggest two closing lines.", lambda event: None)
    session.start("The second one, always.", lambda event: None, "the-session")
    assert "Suggest two closing lines." in model.asked[1]
