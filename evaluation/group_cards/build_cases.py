"""Writes cases.json for the Group overlapping topic cards component. Run: python3 evaluation/group_cards/build_cases.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import standard_reply  # noqa: E402

CARDS = 'Card 1: "a" — keywords: [x] — 2 files\nCard 2: "b" — keywords: [x] — 1 files\nCard 3: "c" — keywords: [y] — 1 files'


def said(groups, certainty="Decided"):
    return standard_reply(certainty, groups=groups)


def case(cid, kind, args, expect):
    return {"id": cid, "kind": kind, "args": args, "expect": expect}


cases = [
    case("two-cards-of-one-concept-are-grouped", "groups", {"cards": CARDS, "n": 3, "reply": said([[1, 2], [3]])}, {"groups": [[0, 1], [2]], "calls": 1, "prompt_ok": True}),
    case("every-card-alone-is-a-grouping", "groups", {"cards": CARDS, "n": 3, "reply": said([[1], [2], [3]])}, {"groups": [[0], [1], [2]], "calls": 1, "prompt_ok": True}),
    case("a-card-left-out-is-no-grouping", "none", {"cards": CARDS, "n": 3, "reply": said([[1, 2]])}, {"groups": None, "calls": 1, "prompt_ok": True}),
    case("a-card-named-twice-is-no-grouping", "none", {"cards": CARDS, "n": 3, "reply": said([[1, 2], [2, 3]])}, {"groups": None, "calls": 1, "prompt_ok": True}),
    case("a-number-outside-the-cards-is-no-grouping", "none", {"cards": CARDS, "n": 3, "reply": said([[1, 2], [3, 4]])}, {"groups": None, "calls": 1, "prompt_ok": True}),
    case("a-reply-that-is-not-the-standard-shape-is-no-grouping", "none", {"cards": CARDS, "n": 3, "reply": "[[1,2],[3]]"}, {"groups": None, "calls": 1, "prompt_ok": True}),
    case("a-failing-call-is-no-grouping", "none", {"cards": CARDS, "n": 3, "reply": "", "raises": True}, {"groups": None, "calls": 1, "prompt_ok": True}),
]
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n")
print(len(cases), "cases")
