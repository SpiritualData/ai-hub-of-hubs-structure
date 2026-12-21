"""Writes cases.json for the Read how sure a person is from their words component. Run: python3 evaluation/read_certainty/build_cases.py"""
import json
from pathlib import Path


def said(level, certainty="Leaning"):
    return {"values": {"level": {"value": level, "certainty": certainty}}}


def case(cid, kind, args, expect):
    return {"id": cid, "kind": kind, "args": args, "expect": expect}


cases = [
    case("a-level-phrase-is-read", "reads", {"words": "probably Lisbon", "reply": said("Leaning")}, {"level": "Leaning", "calls": 1, "prompt_ok": True}),
    case("the-phrase-is-matched-in-any-case-and-fence", "reads", {"words": "no idea", "reply": "```json\n" + json.dumps(said("open")) + "\n```"}, {"level": "Open", "calls": 1, "prompt_ok": True}),
    case("null-means-the-words-say-nothing", "none", {"words": "Lisbon", "reply": said(None)}, {"level": None, "calls": 1, "prompt_ok": True}),
    case("an-unknown-phrase-is-no-level", "none", {"words": "Lisbon", "reply": said("Maybe")}, {"level": None, "calls": 1, "prompt_ok": True}),
    case("a-reply-that-is-not-the-standard-shape-is-no-level", "none", {"words": "x", "reply": "garbage"}, {"level": None, "calls": 1, "prompt_ok": True}),
    case("empty-words-ask-nothing", "none", {"words": "", "reply": said("Decided")}, {"level": None, "calls": 0}),
    case("a-failing-call-is-no-level", "none", {"words": "sure", "reply": "", "raises": True}, {"level": None, "calls": 1, "prompt_ok": True}),
]
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n")
print(len(cases), "cases")
