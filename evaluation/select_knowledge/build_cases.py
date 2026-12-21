"""Writes cases.json for the Select knowledge for a slot component. Run: python3 evaluation/select_knowledge/build_cases.py"""
import json
from pathlib import Path


def case(cid, kind, args, expect):
    return {"id": cid, "kind": kind, "args": args, "expect": expect}


cases = [case(f"{n}-items-go-in-directly-with-no-retrieval", "direct", {"items": n}, {"mode": "direct" if n else "none", "total": n, "picked": n, "first": "k-t-0" if n else "", "retriever_calls": 0, "whole_mode": "direct"}) for n in (0, 1, 3)]
cases += [
    case("four-items-are-ranked", "ranked", {"items": 4, "request": "weekend city breaks small budgets", "patch": {"2": {"claim": "Weekend city breaks suit small budgets."}}}, {"mode": "ranked", "total": 4, "picked": 4, "first": "k-t-2", "retriever_calls": 1, "whole_mode": "direct"}),
    case("thousand-items-are-cut-to-the-limit", "ranked", {"items": 1000, "request": "weekend city breaks small budgets", "patch": {"417": {"claim": "Weekend city breaks suit small budgets."}}}, {"mode": "ranked", "total": 1000, "picked": 8, "first": "k-t-417", "retriever_calls": 1, "whole_mode": "direct"}),
    case("a-persons-item-comes-first", "ranked", {"items": 200, "request": "weekend city breaks small budgets", "patch": {"17": {"claim": "Weekend city breaks suit small budgets."}, "5": {"source": "person:the owner, 2026-12-01: \"keep it short\""}}}, {"mode": "ranked", "total": 200, "picked": 8, "first": "k-t-5", "retriever_calls": 1, "whole_mode": "direct"}),
    case("an-inactive-item-is-left-out", "direct", {"items": 3, "patch": {"1": {"status": "superseded"}}}, {"mode": "direct", "total": 2, "picked": 2, "first": "k-t-0", "retriever_calls": 0, "whole_mode": "direct"}),
    case("an-override-row-is-not-knowledge", "direct", {"items": 2, "patch": {"0": {"kind": "override", "context": "section:approach"}}}, {"mode": "direct", "total": 1, "picked": 1, "first": "k-t-1", "retriever_calls": 0, "whole_mode": "direct"}),
]
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n")
print(len(cases), "cases")
