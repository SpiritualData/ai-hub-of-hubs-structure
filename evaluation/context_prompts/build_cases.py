"""Writes cases.json for the Context prompts component. Run: python3 evaluation/context_prompts/build_cases.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import standard_reply  # noqa: E402


def said(slot, value, certainty="Decided"):
    return standard_reply(certainty, **{slot: value})


def case(cid, kind, args, expect):
    return {"id": cid, "kind": kind, "args": args, "expect": expect}


FINDING = {"text": "Knee pain after every 10k run.", "source_ids": ["log:7"], "quote": ""}
cases = [
    case("queries-are-read-and-cut-to-the-count", "queries", {"task": "Who do I phone when the boat breaks down?", "count": 2, "reply": said("queries", ["ferry breakdown", "boat rescue phone", "harbour office"])},
         {"value": ["ferry breakdown", "boat rescue phone"], "calls": 1, "prompt_ok": True}),
    case("an-unreadable-reply-is-no-queries", "queries", {"task": "find it", "count": 3, "reply": "ferry breakdown\nboat rescue"}, {"value": [], "calls": 1, "prompt_ok": True}),
    case("keyword-queries-are-read", "keywords", {"task": "find legacy_mode", "count": 3, "reply": said("queries", ["legacy_mode", "legacy mode flag"])},
         {"value": ["legacy_mode", "legacy mode flag"], "calls": 1, "prompt_ok": True}),
    case("relevant-numbers-are-read-in-range", "choose", {"task": "fix retry", "candidates": ["[0] net.py retry_delay", "[1] ui.py draw"], "reply": said("relevant", [0, 5, "1"])},
         {"value": [0, 1], "calls": 1, "prompt_ok": True}),
    case("none-relevant-is-an-empty-list", "choose", {"task": "fix retry", "candidates": ["[0] ui.py draw"], "reply": said("relevant", [])}, {"value": [], "calls": 1, "prompt_ok": True}),
    case("an-unreadable-choice-is-none", "choose", {"task": "fix retry", "candidates": ["[0] ui.py draw"], "reply": "0"}, {"value": None, "calls": 1, "prompt_ok": True}),
    case("the-description-is-one-line", "describe", {"task": "fix retry", "region": "files: net.py", "reply": said("description", "Caps the retry delay in net.py.")},
         {"value": "Caps the retry delay in net.py.", "calls": 1, "prompt_ok": True}),
    case("an-unreadable-description-is-empty", "describe", {"task": "fix retry", "region": "files: net.py", "reply": "Caps the retry delay."}, {"value": "", "calls": 1, "prompt_ok": True}),
    case("findings-are-read", "find", {"values": {"need": "What hurts?", "background": "(none given)", "group": "Log", "records": "[log:7] knee pain after every 10k run",
                                                   "most_findings": 6, "finding_length": 300}, "reply": said("findings", [FINDING])}, {"value": [FINDING], "calls": 1, "prompt_ok": True}),
    case("a-failing-call-reaches-the-caller", "queries", {"task": "find it", "count": 3, "reply": "", "raises": True}, {"value": "raised", "calls": 1}),
]
TASKS = ["When does the island ferry leave on weekdays?", "Where is the retry delay computed?", "How much does it cost to park a yacht overnight?",
         "Add a CSV export of the monthly report", "Who may vote at the yearly meeting?"]
for n, task in enumerate(TASKS):
    queries = [f"{task.split()[1]} schedule", f"{task.split()[-1].strip('?')} details", "harbor office"]
    cases += [
        case(f"queries-{n}-fenced-reply-is-read", "queries", {"task": task, "count": 3, "reply": "```json\n" + json.dumps(said("queries", queries)) + "\n```"},
             {"value": queries, "calls": 1, "prompt_ok": True}),
        case(f"keywords-{n}-empty-strings-are-dropped", "keywords", {"task": task, "count": 3, "reply": said("queries", ["", queries[0], "  "])},
             {"value": [queries[0]], "calls": 1, "prompt_ok": True}),
        case(f"choose-{n}-numbers-out-of-range-are-ignored", "choose", {"task": task, "candidates": [f"[{i}] card {i}" for i in range(n + 2)], "reply": said("relevant", [n + 1, n + 7, -1])},
             {"value": [n + 1], "calls": 1, "prompt_ok": True}),
        case(f"describe-{n}-spaces-are-collapsed", "describe", {"task": task, "region": f"files: part{n}.py", "reply": said("description", f"Does  part {n}\nwork.")},
             {"value": f"Does part {n} work.", "calls": 1, "prompt_ok": True}),
    ]
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n")
print(len(cases), "cases")
