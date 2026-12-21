"""Writes cases.json for the Brief a worker session component: one case per brief the hub hands a worker session (the text of the hand-written constant it replaced, from the
migration's accounting) and the refusals. Run: python3 evaluation/brief_a_worker_session/build_cases.py"""
import json
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[2] / "hubofhubs" / "world" / "model_plumbing" / "solution_prompts" / "migrations" / "brief-a-worker-session.json"
stored = json.loads(FOLDER.read_text(encoding="utf-8"))


def case(cid, kind, args, expect):
    return {"id": cid, "kind": kind, "args": args, "expect": expect}


cases = [case(f"{e['part']}-{'-'.join(e['options']) or 'plain'}", "equals", {"part": e["part"], "options": e["options"], "values": e["values"], "old_text": e["old_text"]}, {"identical": True})
         for e in stored["equality"]]
cases += [
    case("an-unknown-part-is-refused", "refused", {"part": "no_such_part"}, {"refused": True}),
    case("an-unknown-option-is-refused", "refused", {"part": "frame_rules", "options": ["hub", "typo"]}, {"refused": True}),
    case("a-missing-value-is-refused", "refused", {"part": "helper_sub_agents_note", "values": {"name": "helper"}}, {"refused": True}),
    case("an-undeclared-value-is-refused", "refused", {"part": "wrap_up_message", "values": {"nonsense": 1}}, {"refused": True}),
    case("a-value-with-no-place-is-refused", "refused", {"part": "wrap_up_message", "values": {"calls": 1}}, {"refused": True}),
]
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n")
print(len(cases), "cases")
