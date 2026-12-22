"""Writes cases.json for the reply-reading check of Judge a claim against evidence: scripted replies, so it says whether a verdict is read right, never whether a model
judges right (evaluation/judge_real_claims does that). Run: python3 evaluation/judge_a_claim/build_cases.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import standard_reply  # noqa: E402


def said(verdicts, certainty="Decided"):
    return standard_reply(certainty, verdicts=verdicts)


def case(cid, args, expect):
    return {"id": cid, "kind": "judge", "args": args, "expect": expect}


# (claim, evidence, quote, whether the claim fails on that evidence)
TOPICS = [("The order ships Monday.", "The order ships Tuesday.", "ships Tuesday", True), ("Apprentices pay 40 credits.", "Apprentices pay 40 credits.", "pay 40 credits", False),
          ("The ferry leaves at 07:15.", "The ferry leaves the north pier at 07:15.", "07:15", False), ("Dues are due in May.", "Dues are due each January.", "each January", True),
          ("The lift carries 12 tonnes.", "The boat lift carries up to 12 tonnes.", "12 tonnes", False), ("The shed is blue.", "The shed is green.", "The shed is green", True)]
cases = []
for n, (claim, evidence, quote, fails) in enumerate(TOPICS):
    task = "Check every figure, date and name in the reply."
    verdict = {"n": 1, "fails": fails, "quote": quote}
    cases += [
        case(f"t{n}-one-verdict-is-read", {"task": task, "claims": [claim], "evidence": evidence, "reply": said([verdict])}, {"value": {"0": {"fails": fails, "quote": quote}}, "calls": 1, "prompt_ok": True}),
        case(f"t{n}-a-number-outside-the-claims-is-dropped", {"task": task, "claims": [claim], "evidence": evidence, "reply": said([verdict, {"n": 4, "fails": True, "quote": ""}])},
             {"value": {"0": {"fails": fails, "quote": quote}}, "calls": 1, "prompt_ok": True}),
        case(f"t{n}-a-verdict-without-true-or-false-is-missing", {"task": task, "claims": [claim], "evidence": evidence, "reply": said([{"n": 1, "fails": "maybe"}])},
             {"value": {}, "calls": 1, "prompt_ok": True}),
        case(f"t{n}-a-reply-not-in-the-standard-shape-is-no-verdict", {"task": task, "claims": [claim], "evidence": evidence, "reply": json.dumps([verdict])},
             {"value": {}, "calls": 1, "prompt_ok": True}),
        case(f"t{n}-two-claims-are-judged-each-on-its-own", {"task": task, "claims": [claim, "The weather was fine."], "evidence": evidence,
                                                          "reply": said([verdict, {"n": 2, "fails": False, "quote": ""}])},
             {"value": {"0": {"fails": fails, "quote": quote}, "1": {"fails": False, "quote": ""}}, "calls": 1, "prompt_ok": True}),
    ]
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n")
print(len(cases), "cases")
