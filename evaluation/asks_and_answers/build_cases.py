"""Rebuild cases.json for Asks and Answers: written conversations with a fake esoi, each exercising one rule of carrying an ask to a person and the answer back. The expected results are written
by hand from the rule, never produced by an arm.

Families (the ``kind`` of a case, reported separately):
  offer    what a person is shown: the neutral ask with one button per choice and a different-topic button, nothing when no act is open or the kind is not carried, and a plain refusal when the
           source breaks its pinned contract, fails or gives no JSON.
  answer   what a button does: applied once and a repeat runs nothing, a stale or unknown choice refused, a command that is not one plain allowed esoi command refused, an owner-only choice
           refused for another person, the person key the caller's and never the act's, and a different topic or a focus choice changing nothing.
  route    what a reply is about: explicit button first, then focus, then a classification of free text, and one question with two buttons when unsure or when the classifier fails.

    python3 evaluation/asks_and_answers/build_cases.py

Standard library only."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ACT = {"kind": "place-intent", "intent": "sub", "owners": ["alice"], "act_id": "a-1", "choice_ids": ["one", "two", "later"], "question": "Which one does it help carry out?",
       "choices": [{"id": "one", "name": "First", "command": "esoi place sub --solution one --apply --by alice"}, {"id": "two", "name": "Second", "command": "esoi place sub --solution two --apply --by alice"}],
       "later": {"id": "later", "label": "Decide later", "command": None}}
BUTTONS = ["one", "two", "later", "different-topic"]
ASK = {"id": "a-1", "buttons": BUTTONS}


def recover(act_id, choices, **more):
    return dict({"kind": "recover", "act_id": act_id, "choice_ids": [c["id"] for c in choices], "choices": choices}, **more)


def case(name, family, rule, acts, steps, expect, **more):
    return {"id": "asks-" + name, "kind": family, "origin": "rule: " + rule, "args": dict({"acts": acts, "steps": steps}, **more), "expect": expect}


def offer(ok=True, asks=()):
    return {"op": "offer", "ok": ok, "asks": list(asks)}


def answered(ok, status, repeat=False):
    return {"op": "answer", "ok": ok, "status": status, "repeat": repeat}


def cases():
    out = []
    out.append(case("offer-buttons", "offer", "an open act is one ask with a button per choice, the later choice and a different-topic button last", [ACT], [{"op": "offer"}], {"steps": [offer(asks=[ASK])], "applied": 0}))
    out.append(case("offer-nothing-open", "offer", "no open act is an empty list and not an error", [], [{"op": "offer"}], {"steps": [offer()], "applied": 0}))
    out.append(case("offer-kind-not-carried", "offer", "an act of a kind this arm does not carry is not offered", [{"kind": "something-new", "act_id": "a-9", "choice_ids": []}], [{"op": "offer"}],
                    {"steps": [offer()], "applied": 0}))
    out.append(case("offer-bad-person", "offer", "no valid person key means nothing is asked of the source", [ACT], [{"op": "offer", "person": "x; rm"}], {"steps": [offer(False)], "applied": 0}))
    out.append(case("offer-contract-broken", "offer", "a shape outside the pinned contract is a plain refusal", [], [{"op": "offer"}], {"steps": [offer(False)], "applied": 0}, raw=json.dumps(["not", "an", "object"])))
    out.append(case("offer-act-without-id", "offer", "an act with no id is a refusal and not a guess", [], [{"op": "offer"}], {"steps": [offer(False)], "applied": 0}, raw=json.dumps({"kind": "intent", "act": {"kind": "place-intent"}})))
    out.append(case("offer-not-json", "offer", "text that is not JSON is a plain refusal", [], [{"op": "offer"}], {"steps": [offer(False)], "applied": 0}, raw="not json"))
    out.append(case("offer-source-fails", "offer", "a source that exits with an error is a plain refusal", [ACT], [{"op": "offer"}], {"steps": [offer(False)], "applied": 0}, fail=True))
    out.append(case("answer-once", "answer", "a button applies once and a second answer to the same ask returns the first result and runs nothing", [ACT],
                    [{"op": "answer", "ask_id": "a-1", "choice_id": "one"}, {"op": "answer", "ask_id": "a-1", "choice_id": "two"}], {"steps": [answered(True, "applied"), answered(True, "applied", True)], "applied": 1}))
    out.append(case("answer-stale", "answer", "an ask that is no longer open is refused and nothing runs", [ACT], [{"op": "answer", "ask_id": "a-gone", "choice_id": "one"}], {"steps": [answered(False, "refused")], "applied": 0}))
    out.append(case("answer-unknown-choice", "answer", "a choice the ask does not hold is refused", [ACT], [{"op": "answer", "ask_id": "a-1", "choice_id": "nope"}], {"steps": [answered(False, "refused")], "applied": 0}))
    out.append(case("answer-different-topic", "answer", "a different topic changes nothing and calls nothing", [ACT], [{"op": "answer", "ask_id": "a-1", "choice_id": "different-topic"}],
                    {"steps": [answered(True, "different-topic")], "applied": 0}))
    for name, command in (("not-esoi", "rm -rf /tmp/x"), ("subcommand-not-allowed", "esoi why sub"), ("two-commands", "esoi place a ; esoi place b"), ("placeholder", 'esoi specs set sub field "YOUR TEXT"')):
        out.append(case("answer-refuses-" + name, "answer", "a command that is not one plain allowed esoi command without a placeholder is refused", [recover("a-2", [{"id": "x", "name": "X", "command": command}])],
                        [{"op": "answer", "ask_id": "a-2", "choice_id": "x"}], {"steps": [answered(False, "refused")], "applied": 0}))
    owner = recover("a-3", [{"id": "accept", "label": "Accept", "owner_only": True, "command": "esoi accept thing"}], owners=["alice"])
    out.append(case("answer-owner-only", "answer", "an owner-only choice is refused for another person and applied for the owner", [owner],
                    [{"op": "answer", "person": "bob", "ask_id": "a-3", "choice_id": "accept"}, {"op": "answer", "ask_id": "a-3", "choice_id": "accept"}], {"steps": [answered(False, "refused"), answered(True, "applied")], "applied": 2}))
    out.append(case("answer-person-is-the-callers", "answer", "the person key in the run command is the caller's, never one the act names", [recover("a-4", [{"id": "go", "name": "Go", "command": "esoi accept sub --by mallory --person mallory"}], owners=["mallory"])],
                    [{"op": "answer", "ask_id": "a-4", "choice_id": "go"}], {"steps": [answered(True, "applied")], "applied": 2}))
    out.append(case("answer-focus", "answer", "choosing among intents is a focus and runs nothing", [{"kind": "choose-intent", "act_id": "a-5", "choice_ids": ["x"], "candidates": [{"id": "x", "name": "X"}]}],
                    [{"op": "answer", "ask_id": "a-5", "choice_id": "x"}], {"steps": [answered(True, "focus")], "applied": 0}))
    out.append(case("route-button-first", "route", "an explicit button wins over focus and text", [], [{"op": "route", "text": "x", "ask_id": "a-1", "choice_id": "one", "focus": "f"}],
                    {"steps": [{"op": "route", "route": "button", "choice_id": "one", "focus": ""}], "applied": 0}, classifier="pick:a-1:two"))
    out.append(case("route-focus-second", "route", "an explicit focus wins over free text", [], [{"op": "route", "text": "x", "focus": "sub"}],
                    {"steps": [{"op": "route", "route": "focus", "choice_id": "", "focus": "sub"}], "applied": 0}, classifier="pick:a-1:two"))
    asks = [{"id": "a-1", "buttons": [{"choice_id": "one", "label": "First"}, {"choice_id": "two", "label": "Second"}]}]
    out.append(case("route-classified", "route", "free text goes to the one candidate the classifier names", [], [{"op": "route", "text": "the second one", "open_asks": asks}],
                    {"steps": [{"op": "route", "route": "classified-choice", "choice_id": "two", "focus": ""}], "applied": 0}, classifier="pick:a-1:two"))
    out.append(case("route-classified-focus", "route", "free text can name a focus candidate", [], [{"op": "route", "text": "work on sub", "focus_candidates": [{"id": "sub", "name": "Sub"}]}],
                    {"steps": [{"op": "route", "route": "classified-focus", "choice_id": "", "focus": "sub"}], "applied": 0}, classifier="pick:focus:sub"))
    for name, rule, classifier in (("no-classifier", "with no classifier the reply is asked about", "none"), ("not-a-candidate", "an answer that is not a candidate id is not used", "pick:zzz"),
                                   ("classifier-fails", "a classifier that fails means unsure", "broken")):
        out.append(case("route-unsure-" + name, "route", rule, [], [{"op": "route", "text": "hmm", "open_asks": asks}], {"steps": [{"op": "route", "route": "ask", "choice_id": "", "focus": ""}], "applied": 0},
                        classifier=classifier))
    return out


if __name__ == "__main__":
    built = cases()
    (HERE / "cases.json").write_text(json.dumps(built, indent=1) + "\n")
    print(len(built), "cases")
