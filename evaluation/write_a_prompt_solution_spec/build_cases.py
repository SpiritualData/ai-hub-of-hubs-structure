"""Writes cases.json for the Write a prompt solution spec component. Run: python3 evaluation/write_a_prompt_solution_spec/build_cases.py"""
import json
from pathlib import Path

CORE = "form-a-prompt-from-its-solution"


def case(cid, kind, args, expect):
    return {"id": cid, "kind": kind, "args": args, "expect": expect}


good = {"ok": True, "specializes": CORE, "inputs": "request (the request in words)", "parameters": "None.", "problems": 0, "asks_spec_standards": True}
cases = [
    case("a-draft-specializes-the-core", "draft", {}, good),
    case("a-slot-without-a-phrase-is-a-problem", "draft", {"change": {"spec_inputs": [{"name": "request", "what": ""}]}}, dict(good, ok=False, inputs="request ()", problems=1)),
    case("an-application-question-must-be-one-question", "draft", {"change": {"spec_application_question": "Say it."}}, dict(good, ok=False, problems=1)),
    case("a-revision-keeps-what-it-has-and-asks-the-rest", "revise", {"existing": {"name": "Classify", "purpose": "Say whether urgent.", "approach": "Read.", "application_question": "How urgent?", "parameters": "None.", "inputs": "request (words)"}, "fields": ["spec_outputs"]},
         {"ok": True, "specializes": CORE, "inputs": "request (words)", "parameters": "None.", "problems": 0, "asks_spec_standards": True}),
]
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n")
print(len(cases), "cases")
