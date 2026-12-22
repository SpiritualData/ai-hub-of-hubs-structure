"""Writes cases.json for the Form a prompt from its solution component. Run: python3 evaluation/form_a_prompt/build_cases.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import standard_reply  # noqa: E402

SID = "pick-a-trip-length"
Q = "Question: How many days should the trip last?"
LOOK = ["the time of year the trip happens", "what the person can spend, as a number", "the number of days to stay", "the trip as a day count and a reason", "Choose how many days",
        "Measures of success: A day count that fits the budget.", "- Trips too short: People pick a length", "- Length fits the budget: A trip lasts as long as the money allows."]
REPLY = json.dumps(standard_reply(days="5"))


def case(cid, kind, args, expect):
    return {"id": cid, "kind": kind, "args": args, "expect": expect}


cases = [
    case("question-first-and-every-slot-explained", "render", {"solution": SID, "values": {"budget": "500"}, "options": {"fields": ["purpose", "approach", "measures_of_success", "problems", "ideals", "parameters", "inputs", "outputs", "application_question"]}, "look": LOOK, "never": ["Limitations", "Metric formula"]},
         {"first": Q, "slots": ["days", "place"], "given": ["budget"], "present": True, "absent": True}),
    case("parameters-asked-when-integrating", "render", {"solution": SID, "options": {"fills": "parameters"}, "look": ["the time of year"]},
         {"first": Q, "slots": ["season"], "given": [], "present": True, "absent": True}),
    case("fields-chosen-leave-the-rest-out", "render", {"solution": SID, "options": {"fields": ["application_question", "inputs"]}, "look": ["- days:"], "never": ["Purpose:", "Outputs", "Measures of success"]},
         {"first": Q, "slots": ["budget", "days", "place"], "given": [], "present": True, "absent": True}),
    case("limitations-and-metric-formula-only-when-chosen", "render", {"solution": SID, "options": {"limitations": True, "fields": ["purpose", "inputs", "metric_formula"]}, "look": ["Limitations: Knows no prices.", "Metric formula: [(scripted-check, 1)]"]},
         {"first": Q, "slots": ["budget", "days", "place"], "given": [], "present": True, "absent": True}),
    case("tags-name-their-risks-and-can-be-left-out", "render", {"solution": SID, "options": {"tags": False}, "never": ["assumed-prices"]},
         {"first": Q, "slots": ["budget", "days", "place"], "given": [], "present": True, "absent": True}),
    case("a-solution-that-does-not-specialize-the-core-is-refused", "refuse", {"solution": "count-things"}, {"refused": "PromptSolutionError"}),
    case("nothing-to-ask-is-refused", "refuse", {"solution": SID, "values": {"budget": "1", "days": "2", "place": "x"}}, {"refused": "PromptSolutionError"}),
    case("a-slot-the-spec-lacks-is-refused", "refuse", {"solution": SID, "values": {"nonsense": "1"}}, {"refused": "PromptSolutionError"}),
    case("reply-filled-with-certainty-per-slot", "parse", {"solution": SID, "values": {"budget": "5"}, "reply": REPLY}, {"ok": True, "values": {"days": "5"}, "certainty": {"days": 0.75}, "missing": [], "extra": []}),
    case("reply-with-a-slot-missing-is-not-ok", "parse", {"solution": SID, "values": {"budget": "5"}, "reply": json.dumps({"sureness": {}})}, {"ok": False, "values": {}, "certainty": {}, "missing": ["days"], "extra": []}),
    case("reply-that-is-not-json-is-not-ok", "parse", {"solution": SID, "values": {"budget": "5"}, "reply": "sure, five days"}, {"ok": False, "values": {}, "certainty": {}, "missing": ["days"], "extra": []}),
    case("a-supplied-slot-is-named-with-its-provenance-and-not-asked", "supply", {"solution": SID, "values": {"days": "3"}, "suppliers": {"daily-prices": {"budget": "40"}}, "look": ['<budget source="daily-prices">40</budget>']},
         {"first": Q, "slots": ["place"], "given": ["days", "budget"], "present": True, "absent": True, "provenance": {"days": "given", "budget": "daily-prices"}}),
    case("only-a-recorded-override-replaces-a-section", "override", {"solution": SID, "options": {"fields": ["purpose", "approach", "measures_of_success", "problems", "ideals", "parameters", "inputs", "outputs", "application_question"]}, "rows": [{"knowledge_id": "k-over", "claim": "Approach: budget first.", "kind": "override", "source": "chosen", "solution_ids": SID, "status": "active", "context": "section:approach"}],
                                                                  "look": ["Approach: budget first."], "never": ["Weigh the budget against"]},
         {"first": Q, "slots": ["budget", "days", "place"], "given": [], "present": True, "absent": True, "overrides": ["k-over"]}),
]
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n")
print(len(cases), "cases")
