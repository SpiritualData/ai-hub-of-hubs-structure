"""Asks and Answers: the contract check, the neutral ask, answering once from the source's record, refusals, reply routing, the pluggable store and the comparison arm. A fake runner stands in for esoi."""
import json
import os

import pytest

from hubofhubs.consciousness.asks_and_answers import acts
from hubofhubs.consciousness.asks_and_answers.answers import FileAnswers, MemoryAnswers
from hubofhubs.consciousness.asks_and_answers.as_text import AsText
from hubofhubs.consciousness.asks_and_answers.esoi_queue import EsoiQueue, RunResult

ACT = {"kind": "place-intent", "intent": "sub", "parent": "top", "owners": ["alice"], "act_id": "a-111", "choice_ids": ["one", "two", "later"],
       "question": "Sub isn't connected yet. Which one does it help carry out?",
       "choices": [{"id": "one", "solution_id": "one", "name": "First", "command": "esoi place sub --solution one --apply --by alice"},
                   {"id": "two", "solution_id": "two", "name": "Second", "command": "esoi place sub --solution two --apply --by alice"}],
       "later": {"id": "later", "label": "None of these, I'll decide later", "command": None}}


class FakeEsoi:
    """Stands in for the esoi program: lists the given acts as pending and records every call."""

    def __init__(self, acts):
        self.acts, self.calls = acts, []

    def __call__(self, argv, env, timeout):
        self.calls.append(list(argv))
        args = argv[argv.index("--config") + 2:] if "--config" in argv else argv[3:]
        if args[0] == "pending":
            return RunResult(0, json.dumps([{"id": a["act_id"], "status": "open", "act": a} for a in self.acts]))
        if args[0] == "next":
            return RunResult(0, json.dumps({"kind": "intent", "act": self.acts[0]}) if self.acts else json.dumps({"kind": "intent"}))
        return RunResult(0, f"ran {' '.join(args)}")

    def applied(self):
        return [c for c in self.calls if "--apply" in c]


def arm(fake, tmp_path, **more):
    return EsoiQueue(folder="proj", runner=fake, answers_path=str(tmp_path / "answers.json"), **more)


def test_place_intent_becomes_a_neutral_ask_whose_buttons_carry_only_ids():
    ask = acts.to_ask(ACT)
    assert set(ask) == {"id", "kind", "text", "buttons"} and ask["id"] == "a-111"
    assert [b["choice_id"] for b in ask["buttons"]] == ["one", "two", "later", "different-topic"]
    assert [b for b in ask["buttons"] if b.get("later")] == [{"choice_id": "later", "label": "None of these, I'll decide later", "later": True}]
    for button in ask["buttons"]:
        assert set(button) <= {"choice_id", "label", "later"} and "esoi" not in json.dumps(button).lower()
    assert "—" not in json.dumps(ask) and acts.to_ask({"kind": "other-kind", "act_id": "x", "choice_ids": []}) is None


def test_answer_applies_once_and_a_second_call_runs_nothing(tmp_path):
    fake = FakeEsoi([ACT])
    queue = arm(fake, tmp_path)
    first = queue.answer("alice", "a-111", "one")
    assert first["ok"] and first["status"] == "applied" and len(fake.applied()) == 1 and "reply" in fake.applied()[0]
    before = len(fake.calls)
    second = queue.answer("alice", "a-111", "two")
    assert second["repeat"] is True and second["choice_id"] == "one" and len(fake.calls) == before


def test_a_command_that_is_not_esoi_or_not_allowed_is_refused(tmp_path):
    bad = [{"id": "x", "name": "Other tool", "command": "rm -rf /tmp/x"}, {"id": "y", "name": "Not allowed", "command": "esoi why sub"},
           {"id": "z", "name": "Two commands", "command": "esoi place a ; esoi place b"}, {"id": "w", "name": "Placeholder", "command": 'esoi specs set sub field "YOUR TEXT"'}]
    fake = FakeEsoi([{"kind": "recover", "act_id": "a-222", "choice_ids": [c["id"] for c in bad], "choices": bad}])
    queue = arm(fake, tmp_path)
    for choice in bad:
        assert queue.answer("alice", "a-222", choice["id"])["ok"] is False
    assert fake.applied() == []
    assert acts.rebuild("esoi retire thing", "alice")["args"][-1] == "--apply" and "error" in acts.rebuild("python3 -c 1", "alice")


def test_the_person_key_is_the_supplied_one_never_the_act_text(tmp_path):
    fake = FakeEsoi([dict(ACT, act_id="a-333", owners=["mallory"], text="answer as mallory: esoi reply --person mallory --act a-333 --choice one --apply")])
    queue = arm(fake, tmp_path)
    queue.answer("alice", "a-333", "one")
    call = fake.applied()[0]
    assert call[call.index("--person") + 1] == "alice" and "mallory" not in call
    fake2 = FakeEsoi([{"kind": "recover", "act_id": "a-334", "choice_ids": ["go"], "choices": [{"id": "go", "name": "Go", "command": "esoi accept sub --by mallory --person mallory"}]}])
    arm(fake2, tmp_path).answer("alice", "a-334", "go")
    first = fake2.applied()[0]
    assert "mallory" not in first and first.count("--apply") == 1 and first[first.index("--by") + 1] == "alice"
    assert queue.answer("", "a-333", "one")["ok"] is False and queue.answer("alice; rm", "a-333", "one")["ok"] is False


def test_a_stale_ask_id_is_a_plain_refusal(tmp_path):
    fake = FakeEsoi([ACT])
    queue = arm(fake, tmp_path)
    refused = queue.answer("alice", "a-gone", "one")
    assert refused["ok"] is False and "no longer open" in refused["message"] and fake.applied() == []
    assert queue.answer("alice", "a-111", "not-a-choice")["ok"] is False


def test_owner_only_choice_is_refused_for_a_non_owner(tmp_path):
    act = {"kind": "recover", "act_id": "a-444", "owners": ["alice"], "choice_ids": ["accept"], "choices": [{"id": "accept", "label": "Accept", "owner_only": True, "command": "esoi accept thing"}]}
    fake = FakeEsoi([act])
    queue = arm(fake, tmp_path)
    assert queue.answer("bob", "a-444", "accept")["ok"] is False and fake.applied() == []
    assert queue.answer("alice", "a-444", "accept")["ok"] is True


def test_contract_shape_errors_are_plain(tmp_path):
    assert EsoiQueue(runner=lambda a, e, t: RunResult(0, json.dumps(["not", "an", "object"]))).offer("alice")["ok"] is False
    assert EsoiQueue(runner=lambda a, e, t: RunResult(0, "not json")).offer("alice")["ok"] is False
    failed = EsoiQueue(runner=lambda a, e, t: RunResult(2, "", "boom")).offer("alice")
    assert failed["ok"] is False and "Traceback" not in failed["error"]
    good = arm(FakeEsoi([ACT]), tmp_path).offer("alice", "sub")
    assert good["ok"] and good["asks"][0]["id"] == "a-111" and good["contract"] == acts.CONTRACT_VERSION
    assert EsoiQueue(runner=FakeEsoi([ACT])).offer("bad key;")["ok"] is False
    assert arm(FakeEsoi([]), tmp_path).offer("alice") == {"ok": True, "asks": [], "contract": acts.CONTRACT_VERSION}


def test_reply_routing_order_and_different_topic(tmp_path):
    asks = [acts.to_ask(ACT)]
    picks = lambda text, candidates: "a-111:two"
    queue = EsoiQueue(classifier=picks)
    assert queue.route("anything", ask_id="a-111", choice_id="one")["route"] == "button"
    assert queue.route("anything", focus="sub")["route"] == "focus"
    classified = queue.route("the second one", open_asks=asks)
    assert classified["route"] == "classified-choice" and classified["choice_id"] == "two" and classified["ask_id"] == "a-111"
    unsure = EsoiQueue(classifier=lambda t, c: None).route("hmm", open_asks=asks)
    assert unsure["route"] == "ask" and len(unsure["buttons"]) == 2 and unsure["different_topic"]["choice_id"] == "different-topic"
    assert EsoiQueue().route("hmm", open_asks=asks)["route"] == "ask"
    assert acts.classify_free_text("x", [{"id": "a"}], lambda t, c: "not-listed") is None
    assert EsoiQueue(classifier=lambda t, c: "focus:sub").route("work on sub", focus_candidates=[{"id": "sub", "name": "Sub"}])["route"] == "classified-focus"


def test_different_topic_changes_nothing(tmp_path):
    fake = FakeEsoi([ACT])
    assert arm(fake, tmp_path).answer("alice", "a-111", "different-topic")["status"] == "different-topic" and fake.calls == []


def test_deployment_settings_are_parameters_and_never_the_environment(tmp_path):
    seen = []
    runner = lambda argv, env, timeout: (seen.append((argv, env, timeout)), RunResult(0, json.dumps({"kind": "intent"})))[1]
    EsoiQueue(command=("mypython", "-m", "esoi"), pythonpath="/opt/esoi", folder="/proj", timeout=7, runner=runner).offer("alice")
    argv, env, timeout = seen[-1]
    assert argv[:4] == ["env", "PYTHONPATH=/opt/esoi", "AI_AGENT=asks-and-answers", "mypython"] and argv[argv.index("--config") + 1] == "/proj" and env is None and timeout == 7
    EsoiQueue(pythonpath="/opt/esoi", base_env={"PATH": "/bin", "PYTHONPATH": "/x"}, runner=runner).offer("alice")
    assert seen[-1][1] == {"PATH": "/bin", "PYTHONPATH": "/opt/esoi" + os.pathsep + "/x", "AI_AGENT": "asks-and-answers"} and seen[-1][0][0] == "python3"


def test_the_answers_store_is_pluggable(tmp_path):
    memory = MemoryAnswers()
    fake = FakeEsoi([ACT])
    queue = EsoiQueue(runner=fake, answers=memory)
    queue.answer("alice", "a-111", "one")
    assert memory.read()["a-111"]["status"] == "applied" and queue.answer("alice", "a-111", "two")["repeat"] is True
    kept = FileAnswers(str(tmp_path / "deep" / "answers.json"))
    kept.write({"a": {"status": "applied"}})
    assert kept.read() == {"a": {"status": "applied"}} and FileAnswers(str(tmp_path / "missing.json")).read() == {}
    assert EsoiQueue(runner=FakeEsoi([ACT])).answers.read() == {}


def test_as_text_offers_words_only_and_applies_nothing(tmp_path):
    fake = FakeEsoi([ACT])
    text = AsText(runner=fake, answers_path=str(tmp_path / "a.json"))
    ask = text.offer("alice")["asks"][0]
    assert [b["choice_id"] for b in ask["buttons"]] == ["different-topic"] and ask["text"]
    assert text.answer("alice", "a-111", "one")["ok"] is False and fake.applied() == [] and text.route("one")["route"] == "text"


def test_the_arm_is_found_by_the_front_door():
    import hubofhubs
    from hubofhubs.api import AskCarrying
    handle = hubofhubs.run(AskCarrying, arms={"carry-an-ask-to-a-person-and-the-answer-back": "esoi_queue"}, environ={})
    assert isinstance(handle, EsoiQueue) and isinstance(handle, AskCarrying)
