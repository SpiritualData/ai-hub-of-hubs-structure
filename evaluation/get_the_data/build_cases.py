"""Writes cases.json for the Get the data for named slots component. Run: python3 evaluation/get_the_data/build_cases.py"""
import json
from pathlib import Path


def case(cid, kind, args, expect):
    return {"id": cid, "kind": kind, "args": args, "expect": expect}


cases = [
    case("a-declared-slot-is-supplied-with-its-provenance", "supply", {"slots": ["budget", "days"]}, {"supplied": {"budget": "daily-prices"}, "calls": 1, "problems": 0, "largest": 0}),
    case("a-given-slot-is-never-supplied", "supply", {"slots": ["budget"], "given": {"budget": "5"}}, {"supplied": {}, "calls": 0, "problems": 0, "largest": 0}),
    case("a-failing-supplier-leaves-the-slot-and-says-so", "supply", {"slots": ["budget"], "raises": True}, {"supplied": {}, "calls": 1, "problems": 1, "largest": 0}),
    case("an-omitted-slot-is-said", "supply", {"slots": ["budget"], "omit": ["budget"]}, {"supplied": {}, "calls": 1, "problems": 1, "largest": 0}),
    case("a-long-list-is-cut-to-the-limit", "supply", {"slots": ["budget"], "long": 500}, {"supplied": {"budget": "daily-prices"}, "calls": 1, "problems": 0, "largest": 8}),
    case("a-short-list-goes-in-whole", "supply", {"slots": ["budget"], "long": 3}, {"supplied": {"budget": "daily-prices"}, "calls": 1, "problems": 0, "largest": 3}),
]
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n")
print(len(cases), "cases")
