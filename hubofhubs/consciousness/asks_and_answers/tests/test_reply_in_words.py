"""Asks and Answers, the acts answered in words: the screen as text and data, and a reply taken apart by a scripted model and written by a real esoi."""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

import esoi
from hubofhubs.consciousness.asks_and_answers.take_reply import apply
from hubofhubs.api import EsoiQueue, lines_an_ai_can_do, screen_text, to_ask
from hubofhubs.consciousness.asks_and_answers import open_words
from hubofhubs.consciousness.asks_and_answers.as_text import AsText

ESOI_PATH = str(Path(esoi.__file__).resolve().parent.parent)


def row(text, field, label="", number="", **more):
    return {"is": "row", "text": text, "field": field, "label": label, "column": 24, "indent": 2, **({"number": number} if number else {}), **more}


def asked(number, question, field):
    return {"is": "question", "text": question, "field": field, "number": number, "indent": 2, "group": True}


def beneath(label, text, kind="answer"):
    return {"is": kind, "text": text, "label": label, "column": 8, "indent": 5}


def test_the_screen_as_text_is_the_approved_layout():
    certainty = lambda text: {"is": "suggestion", "text": text, "field": "[Solution: Certainty]", "column": 24, "number": " ", "indent": 2}      # noqa: E731
    pieces = [{"is": "heading", "text": "WHAT YOU TOLD ME"},
              row("I'm on my phone till 1, so I'm wiped after work", "[Problem: Description]", "What gets in the way?"),
              row("Asleep by 11 on work nights", "[Solution: Application Answer]", "What will you do?", "A."), certainty('Certainty: Leaning ("I\'d love to")'),
              row("Walk a bit before I get home", "[Solution: Application Answer]", "", "B."), certainty('Certainty: Just an idea so far ("maybe")'),
              {"is": "heading", "text": "PLEASE CHECK THESE 7 ANSWERS"}, {"is": "group", "text": "About your goal overall"},
              asked("1", "What should we call this?", "[Intent: Name]"), beneath("Answer:", "Energy after work"),
              asked("2", "What is it like once this goes well?", "[Intent: Vision Statement]"), beneath("Answer:", "I come home with energy left for the evening"), beneath("From:", '"I\'m wiped after work"', "words"),
              asked("3", "What would you notice on an evening when it goes right?", "[Ideal: State Description]"),
              {"is": "group", "text": "About A: Asleep by 11 on work nights"},
              asked("4", "How will you wind down?", "[Solution: Parameters, wind down]"), beneath("Answer:", "Phone out of the bedroom at 10:30 pm"), beneath("From:", '"I\'m on my phone till 1"', "words"),
              {"is": "note", "text": 'Reply in your own words, for example: "All good", or "7: your own answer, drop B".', "group": True}]
    assert screen_text(pieces) == '''WHAT YOU TOLD ME

  What gets in the way?   I'm on my phone till 1, so I'm wiped after work   [Problem: Description]
  What will you do?       A. Asleep by 11 on work nights                    [Solution: Application Answer]
                             Certainty: Leaning ("I'd love to")             [Solution: Certainty]
                          B. Walk a bit before I get home                   [Solution: Application Answer]
                             Certainty: Just an idea so far ("maybe")       [Solution: Certainty]

PLEASE CHECK THESE 7 ANSWERS

About your goal overall

  1  What should we call this?                                 [Intent: Name]
     Answer: Energy after work

  2  What is it like once this goes well?                      [Intent: Vision Statement]
     Answer: I come home with energy left for the evening
     From:   "I'm wiped after work"

  3  What would you notice on an evening when it goes right?   [Ideal: State Description]

About A: Asleep by 11 on work nights

  4  How will you wind down?                                   [Solution: Parameters, wind down]
     Answer: Phone out of the bedroom at 10:30 pm
     From:   "I'm on my phone till 1"

Reply in your own words, for example: "All good", or "7: your own answer, drop B".'''


def carry_out(kind, how):
    return {"kind": "carry-out", "act_id": "a-1", "choice_ids": ["done"], "intent": "i", "applied_id": "l", "holder": {"type": kind, "name": "it"}, "uses": [{"operator": {"how": how}}],
            "screen": [{"is": "heading", "text": "TO DO NOW"}], "question": "x" * 900}


def test_an_act_answered_in_words_is_never_cut_and_has_no_button_that_applies():
    ask = to_ask({"kind": "keep-applied", "act_id": "a-2", "choice_ids": ["keep", "cut"], "choices": [{"id": "keep", "command": "esoi answer --keep all --apply"}], "question": "y" * 2000})
    assert ask["takes"] == "words" and len(ask["text"]) == 2000 and [b["choice_id"] for b in ask["buttons"]] == ["different-topic"]
    queue = EsoiQueue(runner=lambda argv, env, timeout: type("R", (), {"returncode": 0, "stderr": "", "stdout": json.dumps(
        [{"id": "a-2", "status": "open", "act": {"kind": "keep-applied", "act_id": "a-2", "choice_ids": ["keep"], "choices": [{"id": "keep", "command": "esoi answer --keep all --apply"}]}}])})())
    refused = queue.answer("alice", "a-2", "keep")
    assert refused["ok"] is False and "your own words" in refused["message"]


@pytest.mark.parametrize("kind,how,handed", [("ai", "anyone", True), ("automation", "run", True), ("", "anyone", False), ("human", "wait", False)])
def test_a_line_that_is_a_machines_is_never_put_to_a_person(kind, how, handed):
    act = carry_out(kind, how)
    queue = EsoiQueue(runner=lambda argv, env, timeout: type("R", (), {"returncode": 0, "stderr": "", "stdout": json.dumps({"kind": "intent", "act": act})})())
    offered = queue.offer("alice")
    assert (bool(offered.get("handed")), bool(offered["asks"])) == (handed, not handed)
    ask = (offered.get("handed") or offered["asks"])[0]
    assert ask["how"] == how and ask["holder"] == {"type": kind, "name": "it"} and ask["takes"] == "words"


# ---- a reply taken apart, written by a real esoi --------------------------------------------------------------------------------------------------------------------------------------

SAID = "I'm wiped after work because I'm on my phone till 1. I'd love to be asleep by 11 on work nights, and maybe walk home."
BED = {"name": "Keep a set bedtime", "purpose": "Ensures a person sleeps enough.", "application_question": "When do you want to be asleep?", "parameters": ["asleep_by (When will you sleep?)"]}
LINE = "Asleep by 11 on work nights"
def action(line, **more):
    return {"action": line, **more}


FOUND = {"problems": ["I'm on my phone till 1", "I never said this"], "actions": [action("asleep by 11 on work nights", sure="would like to", sure_words="I'd love to")]}
FORM = {"name": "Energy after work", "vision": "I have energy after work",
        "lines": [{"n": 1, "use": "", "name": BED["name"], "purpose": BED["purpose"], "values": [{"name": "asleep_by", "question": "When will you sleep?", "value": "11"}, {"name": "place", "value": "a hotel"}]}]}


class Model:
    """Stands in for the caller's model. ``found`` and ``form`` answer the two questions of open words; the readings of later replies are given in order; the reading of how sure somebody is
    answers from the words."""

    def __init__(self, *replies, changed=(), found=FOUND, form=FORM, agrees=False, picked=None, within="yes", now=()):
        self.picked, self.within, self.now, self.judged = picked, within, list(now), []
        self.replies, self.prompts, self.changed = list(replies), [], list(changed)
        self.found, self.form, self.agrees = found, form, agrees

    def judging(self, prompt):
        """The small questions of comparing, of a choice within limits and of running at once."""
        if "Name ONE" in prompt:
            return '{"option": ""}'
        if "are the same action" in prompt:
            return '{"same": []}'
        if "can_do_now" in prompt:
            return json.dumps({"can_do_now": True, "helps": 4 if "dog" in prompt.split("could do next:")[1].split("\n")[0] else 1})
        if "A suggestion:" in prompt:
            return '{"needs": ""}'
        if 'Reply with JSON only, in this order' in prompt:
            one = re.search(r"^1\. (.*)$", prompt, re.M).group(1)
            return json.dumps({"better": 1 if "dog" in one else 2})
        if "Recommended to do next" in prompt:
            return '{"why": "It cannot wait.", "first_if": "it rains"}'
        if "stay within that limit" in prompt:
            return json.dumps({"within": self.within})
        if "has the time the line itself names come" in prompt:
            return json.dumps({"now": self.now})
        return ""

    def __call__(self, prompt):
        if "Do they say that they agree" in prompt:
            return json.dumps({"agrees": self.agrees})
        if "SETTLED ANSWERS" in prompt:
            return json.dumps({"changed": self.changed})
        if "Task: Decide how sure the person sounds" in prompt:
            return json.dumps({"level": "Leaning", "sureness": {"level": "Decided"}})
        if judged := self.judging(prompt):
            self.judged.append(prompt)
            return judged
        self.prompts.append(prompt)
        if "Copy out of their words" in prompt:
            return self.found if isinstance(self.found, str) else json.dumps(self.found)
        if "THE NUMBERED THINGS" in prompt:
            return json.dumps(self.form)
        reply = self.replies.pop(0)
        return reply if isinstance(reply, str) else json.dumps(reply)


@pytest.fixture
def queue(tmp_path):
    root = tmp_path / "proj"
    made = subprocess.run(["env", f"PYTHONPATH={ESOI_PATH}", sys.executable, "-m", "esoi", "init", str(root), "--no-example"], capture_output=True, text=True, timeout=120)
    assert made.returncode == 0, made.stderr
    return EsoiQueue(command=(sys.executable, "-m", "esoi"), pythonpath=ESOI_PATH, folder=str(root), answers_path=str(tmp_path / "answers.json"))


def specs(queue):
    return {str(p.relative_to(queue.folder)): p.read_text() for p in Path(queue.folder, "esoi").rglob("*.csv")}


def first(queue):
    done = queue.reply_in_words("pat", SAID, Model())
    assert done["ok"], done
    return done


def test_open_words_are_written_and_code_holds_the_model_to_them(queue):
    model = Model()
    done = queue.reply_in_words("pat", SAID, model)
    assert done["ok"] and len(model.prompts) == 2, done
    assert "not in what was said" in " | ".join(d["why"] for d in done["dropped"])
    ask = done["asks"][0]
    assert ask["kind"] == "keep-applied" and ask["takes"] == "words" and ask["intent"] == done["intent"] == "energy-after-work"
    shown = {e["question"]: e for e in ask["screen"] if e["question"]}
    name = shown["What should we call this?"]
    assert name["field"] == {"type": "Intent", "id": "energy-after-work", "field": "Name", "part": ""} and name["number"] == "1" and name["origin"] == "implied"
    line = shown["What will you do?"]      # in their words, so it is theirs and not to be checked
    assert line["answer"] == LINE and line["origin"] == "stated" and not line["number"] and line["certainty"] and line["applied_id"] == "asleep-by-11-on-work-nights"
    assert shown["What gets in the way?"]["origin"] == "stated" and len({e["number"] for e in ask["screen"] if e["number"]}) == 2      # the name and the vision
    assert "hotel" not in "".join(specs(queue).values())


def test_a_reply_that_names_nothing_that_is_here_is_dropped(queue):
    done = first(queue)
    reply = {"answers": [{"about": "weather", "answer": "sunny"}, {"about": "way", "for": "the line about being asleep on work nights", "answer": "Lamp off", "origin": "stated", "words": "lamp off"}]}
    later = queue.reply_in_words("pat", "lamp off", Model(reply), intent=done["intent"])
    assert later["ok"] and any("nothing that is open" in d["why"] for d in later["dropped"]) and any(w.startswith("a way") for w in later["written"]), later


def test_stated_follows_from_their_words_and_not_from_the_label(queue):
    done = first(queue)
    reply = {"answers": [{"about": "problem", "answer": "Too many late meetings", "origin": "stated", "words": "it is the evenings"}]}
    later = queue.reply_in_words("pat", "it is the evenings", Model(reply), intent=done["intent"])
    assert later["ok"], later
    shown = {e["answer"]: e for e in later["asks"][0]["screen"]}
    assert shown["Too many late meetings"]["origin"] == "implied"


def test_a_question_alone_writes_nothing(queue):
    before = specs(queue)
    model = Model(found={"problems": [], "actions": [action("stay focused")]})
    done = queue.reply_in_words("pat", "How do I stay focused?", model)
    assert done["status"] == "nothing_said" and not done["ok"] and specs(queue) == before and len(model.prompts) == 1


@pytest.mark.parametrize("words,reason,kept", [
    ("I will be asleep by 11 because I get up at 7.", "I get up at 7", "I get up at 7"),
    ("I will be asleep by 11. Since I moved I have a new lamp.", "I have a new lamp", ""),
    ("I will be asleep by 11 and I get up at 7.", "I get up at 7", ""),
    ("I will be asleep by 11.", "it helps me rest", ""),
])
def test_a_reason_is_kept_only_when_their_words_give_one(queue, words, reason, kept):
    found = {"actions": [action("asleep by 11", reason=reason)]}
    done = queue.reply_in_words("pat", words, Model(found=found, form={"name": "Sleep", "vision": "Rested", "lines": []}))
    assert done["ok"] or "which solution" in done["message"], done
    assert [r["reason"] for r in done.get("reasons", [])] == ([kept] if kept else [])


@pytest.mark.parametrize("words,line,level", [
    ("I could walk home.", "walk home", "Guessing"),
    ("Maybe walk home, not sure.", "walk home", "Guessing"),
    ("I'd love to walk home.", "walk home", "Leaning"),
    ("I'll walk home.", "walk home", "Decided"),
    ("I walk home on Fridays.", "walk home", ""),
    ("We've decided: dinner at 6, and phones in a basket.", "phones in a basket", "Decided"),
    ("I will read, and maybe walk home.", "walk home", "Guessing"),
])
def test_how_sure_they_are_is_read_from_their_own_words(words, line, level):
    others = ["dinner at 6", "read"]
    assert open_words.actions_of({"action": line}, words, [o for o in others if o in words])[0].certainty == level


def test_keep_and_cut_need_their_own_words_and_what_is_not_mentioned_stays_a_draft(queue):
    done = first(queue)
    model = Model({"answers": [], "keep": "all"}, {"answers": [], "keep": "all", "keep_words": "yes to everything"})
    second = queue.reply_in_words("pat", "hmm let me think", model, intent=done["intent"])
    assert second["ok"] and len(model.prompts) == 2 and "keep_words" in model.prompts[1]
    weak = Model({"answers": [], "keep": "all", "keep_words": "that helps"}, {"answers": [], "keep": "all", "keep_words": "that helps"})
    third = queue.reply_in_words("pat", "that helps", weak, intent=done["intent"])
    assert third["ok"] and not any(w.startswith("kept") for w in third["written"]), third
    assert not any(w.startswith(("kept", "cut")) for w in second["written"]) and any("their own words" in d["why"] for d in second["dropped"])
    third = queue.reply_in_words("pat", "all good", Model(), intent=done["intent"])      # a plain yes is read by code
    assert any(w.startswith("kept") for w in third["written"]), third
    again = queue.reply_in_words("pat", "all good", Model(), intent=done["intent"])
    assert again["repeat"] is True      # the same words delivered twice run nothing


def test_two_sayings_are_both_returned_and_nothing_is_written(queue):
    done = first(queue)
    intent = done["intent"]
    assert queue.reply_in_words("pat", "yes, all good", Model({"answers": [], "keep": "all", "keep_words": "all good"}), intent=intent)["ok"]
    before = specs(queue)
    later = {"answers": [{"about": "problem", "answer": "x", "origin": "suggested"}, {"about": "intent", "field": "name", "answer": "Calm evenings", "origin": "stated", "words": "call it calm evenings"}]}
    two = queue.reply_in_words("pat", "call it calm evenings", Model(later), intent=intent)
    assert two["status"] == "contradiction" and two["ok"] is False and specs(queue) == before
    assert [(c["before"], c["now"], c["words"]) for c in two["contradictions"]] == [("Energy after work", "Calm evenings", "call it calm evenings")]
    resolved = {"about": "intent", "field": "name", "answer": "Calm evenings", "words": "call it calm evenings", "change": True, "change_words": "the new one"}
    settled = queue.reply_in_words("pat", "the new one, call it calm evenings", Model({"answers": [resolved]}), intent=intent)
    assert settled["ok"] and "Calm evenings" in Path(queue.folder, "esoi").joinpath("intent.csv").read_text() + json.dumps(settled), settled


def test_a_second_reading_catches_a_new_value_that_was_taken_for_a_report(queue):
    done = first(queue)
    intent = done["intent"]
    assert queue.reply_in_words("pat", "yes, all good", Model({"answers": [], "keep": "all", "keep_words": "all good"}), intent=intent)["ok"]
    before = specs(queue)
    report = {"answers": [{"about": "knowledge", "for": LINE, "answer": "Midnight is the earliest", "origin": "stated", "words": "not before midnight"}]}
    two = queue.reply_in_words("pat", "I can't be asleep, not before midnight", Model(report, changed=[{"n": 3, "now": "midnight", "words": "not before midnight"}]), intent=intent)
    assert two["status"] == "contradiction" and specs(queue) == before, two
    assert [(c["field"], c["before"], c["now"]) for c in two["contradictions"]] == [("asleep_by", "11", "midnight")]


def test_a_line_described_as_new_uses_the_solution_that_is_here(queue):
    done = first(queue)
    assert queue.reply_in_words("pat", "yes, all good", Model({"answers": [], "keep": "all", "keep_words": "all good"}), intent=done["intent"])["ok"]
    use = "@intent:energy-after-work/keep-a-set-bedtime"
    model = Model(found={"actions": [action("asleep by 10 pm before an exam")]},
                  form={"name": "Clear mornings", "vision": "My head is clear", "lines": [{"n": 1, "use": use, "values": [{"name": "asleep_by", "value": "10 pm"}, {"name": "invented", "value": "x"}]}]})
    second = queue.reply_in_words("pat", "I want to be asleep by 10 pm before an exam", model, new=True)
    assert second["ok"] and second["intent"] == "clear-mornings" and use in model.prompts[1], second
    rows = "".join(specs(queue).values())
    assert "exam-bedtime" not in rows and "@intent:energy-after-work/keep-a-set-bedtime" in rows and "invented" not in rows


def test_after_a_failure_what_they_chose_stays_unless_both_readings_say_it_changed(queue):
    done = first(queue)
    intent, line = done["intent"], "asleep-by-11-on-work-nights"
    assert queue.reply_in_words("pat", "yes, all good", Model({"answers": [], "keep": "all", "keep_words": "all good"}), intent=intent)["ok"]
    fail = {"answers": [{"about": "outcome", "for": line, "answer": "fail", "origin": "stated", "words": "it did not work"}]}
    went = queue.reply_in_words("pat", "it did not work", Model(fail), intent=intent)
    assert [a["kind"] for a in went["asks"]] == ["look-back"], went
    misread = {"answers": [{"about": line, "field": "asleep_by", "answer": "lend the phone", "origin": "stated", "words": "lend the phone"}]}
    after = queue.reply_in_words("pat", "next time lend the phone", Model(misread), intent=intent)
    rows = "".join(specs(queue).values())
    assert after["ok"] and "Lend the phone" in rows and '""asleep_by"": ""11""' in rows, after


def test_a_new_intent_whose_suggested_name_is_taken_gets_a_number(queue):
    first(queue)
    model = Model(found={"wishes": ["something else entirely"], "actions": []}, form={"name": "Energy after work", "lines": []})
    done = queue.reply_in_words("pat", "something else entirely", model, new=True)
    assert done["ok"] and done["intent"] == "energy-after-work-2", done


def test_where_the_host_says_who_may_decide_the_owner_is_only_whose_perspective_it_is(queue):
    done = first(queue)
    owned = subprocess.run(["env", f"PYTHONPATH={ESOI_PATH}", sys.executable, "-m", "esoi", "--config", queue.folder, "specs", "set", done["intent"], "owner", "Our family", "--by", "person", "--apply"],
                           capture_output=True, text=True, timeout=120)
    assert owned.returncode == 0, owned.stderr
    yes = {"answers": [], "keep": "all", "keep_words": "all good"}
    refused = queue.reply_in_words("pat", "all good", Model(yes, yes), intent=done["intent"])
    assert refused["status"] == "refused" and "Our family" in refused["reason"], refused
    allowed = EsoiQueue(command=queue.command, pythonpath=ESOI_PATH, folder=queue.folder, may_decide=True)
    assert allowed.offer("pat", done["intent"])["asks"][0]["holder"]["name"] == "whoever may decide"
    kept = allowed.reply_in_words("pat", "all good", Model(yes), intent=done["intent"])
    assert kept["ok"] and any(w.startswith("kept") for w in kept["written"]), kept


def test_an_unusable_reply_is_asked_for_once_more_and_then_nothing_is_written(queue):
    before = specs(queue)
    model = Model(found="I would say yes")
    failed = queue.reply_in_words("pat", SAID, model)
    assert failed["ok"] is False and failed["status"] == "not_understood" and len(model.prompts) == 2 and specs(queue) == before and "nothing was changed" in failed["message"]


def test_every_ready_line_is_offered_and_a_reply_can_name_its_line(queue):
    found = {"actions": [action("walk the dog at 7"), action("water the plants")]}
    form = {"name": "Home", "vision": "A calm home", "lines": [{"n": 1, "name": "Walk a pet", "purpose": "A pet gets out."}, {"n": 2, "name": "Water plants", "purpose": "Plants live."}]}
    done = queue.reply_in_words("pat", "I will walk the dog at 7. I will water the plants.", Model(found=found, form=form))
    kept = queue.reply_in_words("pat", "all good", Model(), intent=done["intent"])
    lines = [a for a in [*kept["asks"], *kept["handed"]] if a["kind"] == "carry-out"]
    assert [a["applied_id"] for a in lines] == ["walk-the-dog-at-7", "water-the-plants"] and all(a["holder"]["name"] and a["how"] for a in lines), kept
    assert all(e["applied_id"] == "water-the-plants" for e in lines[1]["screen"])
    went = queue.reply_in_words("pat", "done it", Model({"answers": [{"about": "outcome", "answer": "pass", "origin": "stated", "words": "done it"}]}), intent=done["intent"], reply_to=lines[1]["id"])
    assert went["ok"] and any(w.startswith("how ") for w in went["written"]), went
    assert [a["applied_id"] for a in went["asks"] if a["kind"] == "carry-out"][0] == "walk-the-dog-at-7"


@pytest.mark.parametrize("reply,found", [('{"ai": [2, 9, true]}', (1,)), ("no", ()), ('{"ai": 1}', ())])
def test_which_lines_an_ai_can_do(reply, found):
    assert lines_an_ai_can_do(["Call the bank", "Find three recipes"], lambda prompt: reply) == found


def test_a_person_key_and_words_are_needed_and_the_text_arm_applies_nothing(queue):
    assert queue.reply_in_words("", "hello", Model())["ok"] is False and queue.reply_in_words("pat", " ", Model())["ok"] is False
    assert AsText().reply_in_words("pat", "hello", Model())["ok"] is False


# ---- choosing first, held by ESOI ---------------------------------------------------------------------------------------------------------------------------------------------------

MAYBE = "I'd love to walk the dog, and maybe water the plants."
TWO = {"actions": [action("water the plants", sure="maybe", sure_words="maybe"), action("walk the dog", sure="would like to", sure_words="I'd love to")]}
NAMED = {"name": "Home", "vision": "A calm home", "lines": [{"n": 1, "name": "Water plants", "purpose": "Plants live."}, {"n": 2, "name": "Walk a pet", "purpose": "A pet gets out."}]}


def two_options(queue):
    done = queue.reply_in_words("pat", MAYBE, Model(found=TWO, form=NAMED))
    assert done["ok"], done
    return done


def rows_of(queue):
    return "".join(specs(queue).values())


def test_options_are_compared_by_ai_and_then_shown_to_be_chosen_from(queue):
    done = two_options(queue)
    ask = done["asks"][0]
    assert done["done"] == ["compare-options"] and ask["kind"] == "choose-option" and ask["takes"] == "words" and ask["step"]["name"] == "Choose", done
    assert [o["text"] for o in ask["options"]] == ["Walk the dog", "Water the plants"] and "NEXT, OUT OF 2 OPTIONS" in ask["text"] and "It cannot wait" in ask["text"]
    shown = {(e["question"], e["number"]): e for e in ask["screen"]}
    assert shown[("", "1")]["field"]["type"] == "Application" and any(e["question"] == "Why" and e["field"]["field"] == "Reason" for e in ask["screen"])


@pytest.mark.parametrize("words", ["1", "number 1", "1."])
def test_a_bare_number_is_read_by_code(queue, words):
    done = two_options(queue)
    model = Model()
    chose = queue.reply_in_words("pat", words, model, intent=done["intent"])
    assert chose["ok"] and not model.prompts and any(w.startswith("chosen: Walk the dog") for w in chose["written"]), chose


def test_show_all_writes_nothing_and_asks_no_model(queue):
    done = two_options(queue)
    before, model = specs(queue), Model()
    listed = queue.reply_in_words("pat", "show all", model, intent=done["intent"])
    assert listed["status"] == "all_options" and "ALL 2 OPTIONS" in listed["message"] and not model.prompts and specs(queue) == before


def test_a_choice_in_their_own_words_is_theirs_and_ai_finds_the_solution(queue):
    done = two_options(queue)
    words = "none of these, I'd rather sit in the garden"
    model = Model({"choose": [], "own": "sit in the garden", "rest": "", "reason": ""}, {"number": 0, "name": "Rest outside", "purpose": "A person rests outdoors."})
    chose = queue.reply_in_words("pat", words, model, intent=done["intent"])
    assert chose["ok"] and "apply-option" in chose["done"] and "Sit in the garden" in rows_of(queue).replace("sit in", "Sit in"), chose


def test_a_reason_for_a_choice_is_kept_only_in_their_words(queue):
    done = two_options(queue)
    words = "the first, since the dog is restless"
    model = Model({"choose": [1], "own": "", "rest": "", "reason": "since the dog is restless"})
    chose = queue.reply_in_words("pat", words, model, intent=done["intent"])
    assert chose["ok"] and chose["reasons"][0]["reason"] == "since the dog is restless" and "since the dog is restless" in rows_of(queue), chose


def test_a_choice_handed_over_is_made_within_its_limits_and_outside_them_the_owner_is_asked(queue):
    done = two_options(queue)
    hand = "An assistant chooses, as long as it costs nothing"
    handed = {"answers": [{"about": "solution", "answer": hand, "origin": "stated", "words": hand, "solution": "@esoi/approach-choice", "operator": {"answer": "assistant (ai)", "origin": "stated", "words": hand}}]}
    assert not apply(queue, "pat", {"said": hand, **handed}, done["intent"], False).get("error")
    outside = queue.work("pat", Model(within="unsure"), done["intent"])
    assert outside["ok"] and outside["asks"][0]["kind"] == "choose-option" and "outside what you handed over" in outside["asks"][0]["text"] and not outside["done"], outside
    theirs = queue.reply_in_words("pat", "2", Model(), intent=done["intent"])
    assert theirs["ok"] and any("Water the plants" in w for w in theirs["written"]), theirs


def test_a_handed_choice_within_limits_is_made_without_asking(queue):
    done = two_options(queue)
    hand = "An assistant chooses, as long as it costs nothing"
    handed = {"about": "solution", "answer": hand, "origin": "stated", "words": hand, "solution": "@esoi/approach-choice", "operator": {"answer": "assistant (ai)", "origin": "stated", "words": hand}}
    assert not apply(queue, "pat", {"said": hand, "answers": [handed]}, done["intent"], False).get("error")
    made = queue.work("pat", Model(within="yes"), done["intent"])
    assert made["done"] == ["choose-option"] and all(a["kind"] != "choose-option" for a in made["asks"]), made


@pytest.mark.parametrize("words,now,runs", [("I will water the plants.", [], 0), ("Water the plants now, I will.", [{"n": 1, "words": "now"}], 1)])
def test_a_line_for_ai_runs_at_once_only_when_asked_for_now(queue, words, now, runs):
    found = {"actions": [action("water the plants", by="assistant")]}
    form = {"name": "Home", "vision": "A calm home", "lines": [{"n": 1, "name": "Water plants", "purpose": "Plants live."}]}
    done = queue.reply_in_words("pat", words, Model(found=found, form=form, now=now))
    lines = [a for a in [*done["handed"], *done["later"]]]
    assert done["ok"] and len(done["handed"]) <= len(lines) and (not lines or len(done["handed"]) == runs), done


def test_another_way_said_in_a_reply_becomes_an_option_and_one_not_said_is_dropped():
    from hubofhubs.consciousness.asks_and_answers import reply_checks
    from hubofhubs.consciousness.asks_and_answers.held import state_of
    turn = reply_checks.Turn(state_of({}), "Another option is a swim at the pool.", lambda prompt: "", (), frozenset(), "", False, {})
    kept, lost = reply_checks.brought([{"answer": "Swim at the pool", "words": "a swim at the pool"}, {"answer": "Lift weights"}], turn)
    assert kept == [{"answer": "Swim at the pool", "origin": "stated", "words": "a swim at the pool"}] and len(lost) == 1


def test_a_wish_with_no_idea_of_how_is_answered_with_options_to_choose_from(queue):
    class Thinking(Model):
        def judging(self, prompt):
            if "Name ONE" in prompt:
                lens = prompt.split("works by ")[1].split(".")[0] if "works by " in prompt else "way"
                return json.dumps({"option": "Try " + lens})
            return super().judging(prompt)

    model = Thinking(found={"wishes": ["sleep better"], "actions": []}, form={"name": "Better sleep", "vision": "I sleep well", "lines": []})
    done = queue.reply_in_words("pat", "I want to sleep better.", model)
    assert done["ok"] and [a["kind"] for a in done["asks"]] == ["choose-option"] and len(done["asks"][0]["options"]) >= 2, done


def test_several_ways_in_one_sentence_are_several_things():
    words = "Tonight I might swim or run."
    found = open_words.found_in({"actions": [{"action": "swim or run", "options": ["swim", "run"], "sure": "might", "sure_words": "might"}]}, words)
    assert [(a.line, a.certainty) for a in found.actions] == [("Swim", "Between a few"), ("Run", "Between a few")]


def test_a_line_kept_for_a_named_day_carries_it():
    import datetime
    from hubofhubs.consciousness.asks_and_answers.ai_work import asked_for_now
    day = (datetime.date.today() + datetime.timedelta(days=3)).isoformat()
    lines = [{"kind": "carry-out", "applied_id": "a", "text": "Water the plants"}, {"kind": "carry-out", "applied_id": "b", "text": "Walk the dog"}]
    reply = json.dumps({"now": [], "later": [{"n": 1, "date": day, "time": "", "words": "on Saturday"}, {"n": 2, "date": "2000-01-01", "words": "not now"}]})
    now, later = asked_for_now(lines, "Not now, on Saturday.", lambda prompt: reply)
    assert not now and later[0]["when"] == {"date": day, "time": ""} and "when" not in later[1]
