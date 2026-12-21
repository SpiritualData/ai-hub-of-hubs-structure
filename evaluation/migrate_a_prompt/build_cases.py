"""Writes cases.json for the Migrate a prompt to a solution component. Run: python3 evaluation/migrate_a_prompt/build_cases.py"""
import json
from pathlib import Path

GOOD = [{"unit": 0, "home": "spec_field", "target": "application_question"}, {"unit": 1, "home": "knowledge", "target": "k-t-1"}, {"unit": 2, "home": "response_format", "target": "json_only"},
        {"unit": 3, "home": "drop", "target": "", "reason": "the scaffold already states this rule"}]


def case(cid, kind, args, expect):
    return {"id": cid, "kind": kind, "args": args, "expect": expect}


def without(i):
    return [h for h in GOOD if h["unit"] != i]


def change(i, **fields):
    return [dict(h, **fields) if h["unit"] == i else h for h in GOOD]


full = GOOD
cases = [
    case("every-unit-has-one-real-home", "account", {"homes": full}, {"ok": True, "problems": [], "units": 4}),
    case("a-unit-without-a-home-fails", "account", {"homes": [h for h in full if h["unit"] != 2]}, {"ok": False, "problems": ["unit 2 has no home"], "units": 4}),
    case("a-unit-with-two-homes-fails", "account", {"homes": full + [{"unit": 1, "home": "spec_field", "target": "purpose"}]}, {"ok": False, "problems": ["unit 1 has 2 homes, it needs exactly one"], "units": 4}),
]


def swap(i, **f):
    return [dict(h, **f) if h["unit"] == i else h for h in full]


cases += [
    case("a-spec-place-the-spec-lacks-fails", "account", {"homes": swap(0, target="metric_formula")}, {"ok": False, "problems": ["unit 0"], "units": 4}),
    case("an-unknown-knowledge-id-fails", "account", {"homes": swap(1, target="k-nothing")}, {"ok": False, "problems": ["unit 1"], "units": 4}),
    case("a-rule-outside-the-standard-reply-fails", "account", {"homes": swap(2, target="be_polite")}, {"ok": False, "problems": ["unit 2"], "units": 4}),
    case("a-drop-needs-a-reason", "account", {"homes": swap(3, reason="")}, {"ok": False, "problems": ["unit 3"], "units": 4}),
    case("a-row-for-a-unit-the-prompt-lacks-fails", "account", {"homes": full + [{"unit": 9, "home": "drop", "target": "", "reason": "there is no such unit at all"}]}, {"ok": False, "problems": ["a row names unit 9, which the old prompt does not have"[:30]], "units": 4}),
    case("the-new-prompt-must-score-at-least-the-old", "gate", {"gold": ["a", "b", "c"], "scores": {"old": [1, 1, 0], "new": [1, 1, 1]}}, {"ok": True, "difference": 0.3333}),
    case("equal-scores-pass", "gate", {"gold": ["a", "b"], "scores": {"old": [1, 0], "new": [0, 1]}}, {"ok": True, "difference": 0.0}),
    case("a-worse-new-prompt-is-refused", "gate", {"gold": ["a", "b", "c", "d"], "scores": {"old": [1, 1, 1, 1], "new": [1, 1, 1, 0]}}, {"ok": False, "difference": -0.25}),
]
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n")
print(len(cases), "cases")
