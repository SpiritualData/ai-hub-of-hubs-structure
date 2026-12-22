"""Writes cases.json for the Rate a prompt solution component: one case per prompt solution registered in the hub's records, and the badly formed neutral ones.
Run: python3 evaluation/rate_a_prompt_solution/build_cases.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import standard_reply  # noqa: E402

from hubofhubs.world.model_plumbing.solution_prompts.records import prompt_solutions, repo_records

ROOT = Path(__file__).resolve().parents[2] / "hubofhubs"
SID = "pick-a-trip-length"
REPLY = json.dumps(standard_reply(days="5"))


def case(cid, kind, args, expect):
    return {"id": cid, "kind": kind, "args": args, "expect": expect}


cases = [case(f"registered-{sid}", "registered", {"solution": sid}, {"gate": True, "failed": []}) for sid in prompt_solutions(repo_records(ROOT))]
cases += [
    case("well-formed-with-replies", "formed", {"solution": SID, "cases": [{"values": {"budget": "5"}, "reply": REPLY}, {"values": {"budget": "5"}, "reply": "no", "expect_ok": False}]}, {"gate": True, "failed": []}),
    case("slot-without-an-explanatory-phrase", "badly-formed", {"solution": SID, "trip": {"inputs": "budget\nday_count (how long)"}}, {"gate": False, "failed": ["slot_phrases"]}),
    case("no-application-question", "badly-formed", {"solution": SID, "trip": {"application_question": ""}}, {"gate": False, "failed": ["[parameters] question_first", "[inputs] question_first"]}),
    case("not-a-prompt-solution", "badly-formed", {"solution": "count-things"}, {"gate": False, "failed": ["registered"]}),
    case("blown-token-budget", "badly-formed", {"solution": SID, "budget": 60}, {"gate": False, "failed": ["[parameters] within_token_budget", "[inputs] within_token_budget"]}),
    case("reply-leaves-a-slot-unfilled", "badly-formed", {"solution": SID, "cases": [{"values": {"budget": "5"}, "reply": "{\"sureness\": {}}"}]}, {"gate": False, "failed": ["case_1_reply_fills_every_slot"]}),
    case("a-prompt-that-tells-the-model-about-its-own-making", "badly-formed", {"solution": SID, "trip": {"measures_of_success": "As good as the hand-written prompt it replaced."}},
         {"gate": False, "failed": ["[parameters] speaks_of_the_task", "[inputs] speaks_of_the_task"]}),
    case("unknown-solution", "badly-formed", {"solution": "nothing-here"}, {"gate": False, "failed": ["registered"]}),
]
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n")
print(len(cases), "cases")
