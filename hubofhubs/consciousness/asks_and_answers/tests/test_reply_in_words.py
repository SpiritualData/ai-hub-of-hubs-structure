"""Asks and Answers, the acts answered in words: the screen as text and data, and a reply taken apart by a scripted model and written by a real esoi."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

import esoi
from hubofhubs.api import EsoiQueue, screen_text, to_ask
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
FIRST = {"answers": [
    {"about": "intent", "field": "name", "answer": "Energy after work", "origin": "implied", "words": "I'm wiped after work"},
    {"about": "intent", "field": "vision_statement", "answer": "I have energy after work", "origin": "implied", "words": "I'm wiped after work", "certainty": "Decided"},
    {"about": "problem", "answer": "I'm on my phone till 1", "origin": "stated", "words": "I'm on my phone till 1"},
    {"about": "solution", "answer": LINE, "origin": "stated", "words": "I'd love to be asleep by 11 on work nights", "certainty": "Decided", "certainty_words": "I'd love to", "new": BED,
     "values": {"asleep_by": "11 pm"}, "problems": ["something never said"]},
    {"about": "measure", "for": LINE, "answer": "Nights asleep by 11 pm"},
    {"about": "way", "for": LINE, "answer": "Charge the phone in the kitchen", "origin": "stated", "words": "I will charge it elsewhere"},
    {"about": "weather", "answer": "sunny"}]}


class Model:
    """Stands in for the caller's model: the readings of replies are given in order; the reading of how sure somebody is answers from the words."""

    def __init__(self, *replies, changed=()):
        self.replies, self.prompts, self.changed = list(replies), [], list(changed)
        self.reuse, self.asked_for_reuse = "", ""

    def __call__(self, prompt):
        if "SOLUTIONS HERE:" in prompt:
            self.asked_for_reuse = prompt
            return json.dumps({"same": [{"n": 1, "solution": self.reuse, "values": {"asleep_by": "10 pm", "invented": "x"}}]} if self.reuse else {"same": []})
        if "SETTLED ANSWERS" in prompt:
            return json.dumps({"changed": self.changed})
        if "WHAT THEY SAY NOW" not in prompt:
            return json.dumps({"level": "Leaning", "sureness": {"level": "Decided"}})
        self.prompts.append(prompt)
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
    done = queue.reply_in_words("pat", SAID, Model(FIRST))
    assert done["ok"], done
    return done


def test_open_words_are_written_and_code_holds_the_model_to_them(queue):
    done = first(queue)
    why = " | ".join(d["why"] for d in done["dropped"])
    assert "not in what was said" in why and "nothing that is open" in why
    ask = done["asks"][0]
    assert ask["kind"] == "keep-applied" and ask["takes"] == "words" and ask["intent"] == done["intent"] == "energy-after-work"
    shown = {e["question"]: e for e in ask["screen"] if e["question"]}
    name = shown["What should we call this?"]
    assert name["field"] == {"type": "Intent", "id": "energy-after-work", "field": "Name", "part": ""} and name["number"] == "1" and name["origin"] == "implied" and name["words"] == "I'm wiped after work"
    assert shown["What is it like once this goes well?"]["certainty"] == ""      # they have not seen it
    way = shown["What is one way to do it?"]
    assert way["origin"] == "suggested" and way["words"] == "" and way["field"]["type"] == "Implementation"
    assert any(e["field"] and e["field"]["field"] == "Certainty" for e in ask["screen"]) and "Leaning" in ask["text"] and "TO REPLY, TYPE" not in ask["text"]
    assert all(e["field"] for e in ask["screen"] if e["question"])
    assert "{" not in next(e["group"] for e in ask["screen"] if e["group"].startswith("About A"))


def test_keep_and_cut_need_their_own_words_and_what_is_not_mentioned_stays_a_draft(queue):
    done = first(queue)
    model = Model({"answers": [], "keep": "all"}, {"answers": [], "keep": "all", "keep_words": "yes to everything"})
    second = queue.reply_in_words("pat", "hmm let me think", model, intent=done["intent"])
    assert second["ok"] and len(model.prompts) == 2 and "keep_words" in model.prompts[1]
    assert not any(w.startswith(("kept", "cut")) for w in second["written"]) and any("their own words" in d["why"] for d in second["dropped"])
    third = queue.reply_in_words("pat", "all good", Model({"answers": [], "keep": "all", "keep_words": "all good"}), intent=done["intent"])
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
    assert [(c["field"], c["before"], c["now"]) for c in two["contradictions"]] == [("asleep_by", "11 pm", "midnight")]


def test_a_line_described_as_new_uses_the_solution_that_is_here(queue):
    done = first(queue)
    assert queue.reply_in_words("pat", "yes, all good", Model({"answers": [], "keep": "all", "keep_words": "all good"}), intent=done["intent"])["ok"]
    other = {"answers": [{"about": "intent", "field": "name", "answer": "Clear mornings"}, {"about": "intent", "field": "vision_statement", "answer": "My head is clear"},
                         {"about": "solution", "answer": "Asleep by 10 pm before an exam", "origin": "stated", "words": "asleep by 10 pm before an exam",
                          "new": {"name": "Exam bedtime", "purpose": "Rest before an exam.", "parameters": ["asleep_by (When?)"]}, "values": {"asleep_by": "10 pm"}}]}
    model = Model(other)
    model.reuse = "@intent:energy-after-work/keep-a-set-bedtime"
    second = queue.reply_in_words("pat", "I want to be asleep by 10 pm before an exam", model, new=True)
    assert second["ok"] and second["intent"] == "clear-mornings" and model.reuse in model.asked_for_reuse, second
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
    assert after["ok"] and "Lend the phone" in rows and '""asleep_by"": ""11 pm""' in rows, after


def test_a_new_intent_whose_suggested_name_is_taken_gets_a_number(queue):
    first(queue)
    again = {"answers": [{"about": "intent", "field": "name", "answer": "Energy after work"}, {"about": "intent", "field": "vision_statement", "answer": "Something else"}]}
    done = queue.reply_in_words("pat", "something else entirely", Model(again), new=True)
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
    model = Model("I would say yes", "{\"answers\": 3}")
    failed = queue.reply_in_words("pat", SAID, model)
    assert failed["ok"] is False and failed["status"] == "not_understood" and len(model.prompts) == 2 and specs(queue) == before and "nothing was changed" in failed["message"]
    model = Model("no", FIRST)
    assert queue.reply_in_words("pat", SAID, model)["ok"] and len(model.prompts) == 2


def test_a_person_key_and_words_are_needed_and_the_text_arm_applies_nothing(queue):
    assert queue.reply_in_words("", "hello", Model())["ok"] is False and queue.reply_in_words("pat", " ", Model())["ok"] is False
    assert AsText().reply_in_words("pat", "hello", Model())["ok"] is False
