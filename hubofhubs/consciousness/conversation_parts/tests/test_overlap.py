"""Coordinate requests that run at the same time: every presence of humans and AIs through the one rule, with judgements scripted (no model)."""
import asyncio
import json
from pathlib import Path

import pytest

from hubofhubs.consciousness.conversation_parts.judging import MAX_JUDGED, relation_judge
from hubofhubs.consciousness.conversation_parts.overlap import (RELATIONS, OneRelationPerRequest, how_it_relates, how_it_relates_awaited)

CASES = json.loads(Path(__file__).with_name("overlap_cases.json").read_text(encoding="utf-8"))


def running(ident="r1", asker="ann", ai="nova", text="Draft the plan", **more):
    return {"id": ident, "asker": asker, "ai": ai, "text": text, **more}


def request(asker="ann", ai="nova", text="Keep it short", **more):
    return {"asker": asker, "ai": ai, "text": text, **more}


class Judge:
    def __init__(self, **said):
        self.said, self.asked = said, []

    def __call__(self, question):
        self.asked.append(question)
        return self.said


def relation(running_, request_, judge=None, owner="ann", **more):
    got = how_it_relates(running_, request_, owner, judge=judge, **more)
    return got.relation, list(got.with_requests)


def test_nothing_running_is_apart_with_no_judgement():
    judge = Judge()
    assert relation([], request(), judge) == ("apart", []) and judge.asked == []


@pytest.mark.parametrize("asker, ai", [("ann", "nova"), ("ann", "sol"), ("ben", "nova"), ("ben", "sol")])
@pytest.mark.parametrize("given", RELATIONS)
def test_every_presence_gets_what_it_may(asker, ai, given):
    """One person with one AI or several, several people with one AI or several: the asker is Ann or Ben, the AI the running one or another; Ann's request runs, Cy owns the intent."""
    got = how_it_relates([running()], request(asker, ai), "cy", judge=Judge(r1=given))
    expected = given
    if (asker != "ann" and given in ("joins", "replaces")) or (ai != "nova" and given == "joins"):
        expected = "waits"
    if ai != "nova" and given == "same":      # what a second AI is asked is its own ask
        expected = "apart"
    assert got.relation == expected and got.with_request == ("" if expected == "apart" else "r1") and got.reason


@pytest.mark.parametrize("setting, expected", [("intent-owner", "replaces"), ("nobody", "waits"), ("odd", "waits")])
def test_the_intent_owner_may_change_anothers_request_only_when_allowed(setting, expected):
    assert relation([running(asker="ben")], request("ann"), Judge(r1="replaces"), may_change_running=setting)[0] == expected


def test_a_reply_to_running_work_joins_it_with_no_judgement():
    judge = Judge()
    for replied in ("r1", "m7"):
        assert relation([running(message_ids=["m7"]), running("r2")], request(replied_to_message=replied), judge) == ("joins", ["r1"])
    assert judge.asked == []


def test_a_reply_from_another_person_is_judged_and_cannot_join():
    judge = Judge(r1="joins")
    assert relation([running()], request("ben", replied_to_message="r1"), judge) == ("waits", ["r1"])
    assert judge.asked[0].allowed == {"r1": ("apart", "waits", "same")}


def test_a_reply_addressed_to_another_ai_is_judged():
    assert relation([running()], request(ai="sol", replied_to_message="r1"), Judge(r1="waits")) == ("waits", ["r1"])


def test_the_same_request_delivered_again_is_the_same():
    judge = Judge()
    assert relation([running(message_ids=["m1"])], request(id="m1"), judge) == ("same", ["r1"]) and judge.asked == []


def test_different_ais_on_different_things_run_apart_with_no_judgement():
    judge = Judge()
    assert relation([running(changing=["plan"])], request(ai="sol", changing=["budget"]), judge) == ("apart", []) and judge.asked == []
    assert relation([running(changing=["plan"])], request(ai="sol", changing=["plan"]), Judge(r1="waits")) == ("waits", ["r1"])
    assert relation([running(changing=["plan"])], request(changing=["budget"]), Judge(r1="joins")) == ("joins", ["r1"])


def test_only_what_facts_leave_open_is_asked_in_one_question():
    judge = Judge(r2="waits")
    both = [running(changing=["plan"]), running("r2", ai="sol", changing=["venues"])]
    assert relation(both, request(ai="sol", changing=["venues"]), judge) == ("waits", ["r2"])
    assert len(judge.asked) == 1 and [one.id for one in judge.asked[0].running] == ["r2"]


def test_a_request_waits_behind_more_than_one():
    got = how_it_relates([running(), running("r2"), running("r3")], request(), "ann", judge=Judge(r1="waits", r2="apart", r3="waits"))
    assert got.as_data() == {"relation": "waits", "with_request": "r3", "with_requests": ["r1", "r3"], "after": ["r1", "r3"], "reason": got.reason}


@pytest.mark.parametrize("said, expected", [
    ({"r1": "waits", "r2": "joins"}, ("joins", ["r2"], ["r1"])), ({"r1": "joins", "r2": "joins"}, ("joins", ["r2"], [])),
    ({"r1": "replaces", "r2": "replaces"}, ("replaces", ["r1", "r2"], [])), ({"r1": "replaces", "r2": "waits"}, ("replaces", ["r1"], ["r2"])),
    ({"r1": "same", "r2": "waits"}, ("same", ["r1"], []))])
def test_one_relation_comes_of_several(said, expected):
    got = how_it_relates([running(), running("r2")], request(), "ann", judge=Judge(**said))
    assert (got.relation, list(got.with_requests), list(got.after)) == expected


def broken(question):
    raise RuntimeError("no model")


@pytest.mark.parametrize("judge", [None, broken, lambda q: None, lambda q: "waits", lambda q: {"r1": "nonsense"}, relation_judge(lambda prompt: "no idea")])
def test_a_judge_that_fails_means_apart(judge):
    assert relation([running()], request(), judge) == ("apart", [])


def test_the_hubs_judge_reads_the_reply_over_an_ask_function_and_over_plumbing():
    prompts = []

    def ask(prompt):
        prompts.append(prompt)
        return 'Here: {"1": {"relation": "joins", "why": "It narrows the draft."}}'

    class Plumbing:
        def ask(self, prompt, tier):
            assert tier == "fast"
            return ask(prompt)

    for over in (ask, Plumbing()):
        got = how_it_relates([running()], request(), judge=relation_judge(over))
        assert (got.relation, got.reason) == ("joins", "It narrows the draft.")
    assert "Draft the plan" in prompts[0] and "Keep it short" in prompts[0] and "\u2014" not in prompts[0]


def test_the_hubs_judge_reads_only_the_latest_running_requests():
    many = [running(f"r{n}") for n in range(MAX_JUDGED + 3)]
    got = how_it_relates(many, request(), judge=relation_judge(lambda prompt: '{"1": "waits"}'))
    assert list(got.with_requests) == ["r3"]


def test_an_awaited_judge_runs_the_same_rule():
    async def ask(prompt):
        return '{"1": "replaces"}'

    async def scripted(question):
        return {"r1": "waits"}

    async def failing(question):
        raise RuntimeError("no model")

    def got(judge):
        return asyncio.run(how_it_relates_awaited([running()], request(), judge=judge)).relation

    assert (got(relation_judge(ask)), got(scripted), got(failing), got(None)) == ("replaces", "waits", "apart", "apart")


def test_the_front_door_gives_plain_data():
    import hubofhubs
    data = {"running": [running()], "request": request(), "intent_owner": "ann", "judge": Judge(r1="joins")}
    assert hubofhubs.run("coordinate-requests-that-run-at-the-same-time", data)["relation"] == "joins"
    assert OneRelationPerRequest().coordinate([running()], request())["relation"] == "apart"


def test_the_thirty_judged_cases_are_possible_under_the_rule():
    assert len(CASES) == 30 == len({case["name"] for case in CASES}) and {case["expected"] for case in CASES} == set(RELATIONS)
    for case in CASES:
        wanted = {ident: case["expected"] for ident in case["with_requests"]}
        got = how_it_relates(case["running"], case["request"], case["intent_owner"], judge=Judge(**wanted))
        assert (got.relation, list(got.with_requests)) == (case["expected"], case["with_requests"]), case["name"]


def test_the_same_words_to_a_second_ai_are_its_own_ask():
    from hubofhubs.consciousness.conversation_parts.overlap import how_it_relates

    running = [{"id": "r1", "asker": "u", "ai": "gardener", "text": "how do I keep basil alive"}]
    request = {"id": "r2", "asker": "u", "ai": "cook", "text": "how do I keep basil alive"}
    seen = []

    def judge(question):
        seen.append(question.allowed["r1"])
        return {"r1": "same"}
    assert how_it_relates(running, request, judge=judge).relation == "apart" and "same" not in seen[0]
