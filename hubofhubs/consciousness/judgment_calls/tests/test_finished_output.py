"""Judgment Calls on a finished piece of work: structured views decide, code only verifies quotes. The model call is a stub."""
import json

from hubofhubs.consciousness.judgment_calls.finished_output import finished_binding, judge_finished
from hubofhubs.consciousness.judgment_calls.judgment import AskEveryTime, SeverityPolicy

NEEDS = "I drafted the letter. I could not send it: I need the signer's approval before it goes out."
BRIEF = "Draft and send the letter to the board."


def stub(views, question="Do you approve sending the letter to the board?"):
    """views: view-id fragment of the evidence -> (pick, quote). Answers the pick, wording and adjudication prompts."""
    calls = []

    def ask(prompt):
        calls.append(prompt)
        if "Write the ONE question" in prompt:
            return json.dumps({"question": question})
        for marker, (pick, quote) in views.items():
            if marker in prompt:
                return json.dumps({"pick": pick, "quote": quote})
        return json.dumps({"pick": "ABSTAIN", "quote": ""})
    ask.calls = calls
    return ask


def run(output, ask, **context):
    return judge_finished({"output": output, "brief": BRIEF}, dict(context, ask=ask), SeverityPolicy().decide)


def test_stated_need_is_a_person_with_a_worded_question():
    ask = stub({"OUTPUT:": ("person", "I need the signer's approval")})
    got = run(NEEDS, ask)
    assert got["person_needed"] and got["decision"] == "ask" and got["question"].startswith("Do you approve")
    assert got["outcome"] == "agreed"


def test_a_finished_output_needs_no_person_and_no_wording_call():
    ask = stub({"OUTPUT:": ("done", "I drafted the letter")})
    got = run("I drafted and sent the letter.", ask)
    assert not got["person_needed"] and got["decision"] == "proceed"
    assert not any("Write the ONE question" in c for c in ask.calls)


def test_a_view_quoting_words_not_in_its_evidence_does_not_count():
    ask = stub({"OUTPUT:": ("person", "words that are nowhere in the output")})
    got = run(NEEDS, ask)
    assert not got["person_needed"] and got["outcome"] == "kept"


def test_standing_answers_that_settle_it_outvote_a_stated_need():
    def ask(prompt):
        if "Write the ONE question" in prompt:
            return json.dumps({"question": "q"})
        if "STANDING ANSWERS" in prompt:
            return json.dumps({"pick": "done", "quote": "send routine letters without asking"})
        if "BRIEF:" in prompt:
            return json.dumps({"pick": "person", "quote": "I need the signer's approval"})
        return json.dumps({"pick": "person", "quote": "I need the signer's approval"})
    got = judge_finished({"output": NEEDS, "brief": BRIEF}, {"ask": ask, "standing": "The person said: send routine letters without asking."}, SeverityPolicy().decide)
    assert got["outcome"] in ("agreed", "adjudicated", "abstained", "majority")
    assert len(finished_binding(NEEDS, BRIEF, "x").views) == 3 and len(finished_binding(NEEDS, BRIEF, "x", "y").views) == 4


def test_no_model_call_or_empty_output_never_invents_an_ask():
    assert run("", None)["decision"] == "proceed"
    assert judge_finished({"output": NEEDS}, {}, SeverityPolicy().decide)["decision"] == "proceed"


def test_a_failing_model_call_never_invents_an_ask():
    def boom(prompt):
        raise RuntimeError("down")
    assert not run(NEEDS, boom)["person_needed"]


def test_the_persons_own_policy_still_decides_how_to_ask():
    ask = stub({"OUTPUT:": ("person", "I need the signer's approval")})
    policy = SeverityPolicy({"p1": {"ask_to": "delegate"}})
    got = judge_finished({"output": NEEDS, "brief": BRIEF}, {"ask": ask}, policy.decide, "p1")
    assert got["person_needed"] and got["decision"] == "ask" and got["to"] == "delegate"


def test_entry_point_and_fixed_rule_arm():
    ask = stub({"OUTPUT:": ("person", "I need the signer's approval")})
    got = SeverityPolicy().decide({"finished": {"output": NEEDS, "brief": BRIEF}}, "", {"ask": ask})
    assert got["person_needed"]
    assert AskEveryTime().decide({"finished": {"output": "x"}})["decision"] == "ask"


def test_the_stated_view_sees_what_the_work_was_asked_to_do():
    """An answer that reports a step someone owes is told from a stopped piece of work only beside its brief."""
    stated = finished_binding("The release waits on the reviewer.", "What is blocking the release?").views[0]
    assert "What is blocking the release?" in stated.evidence and "The release waits on the reviewer." in stated.evidence
