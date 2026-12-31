"""The judged cases of Coordinate requests that run at the same time (``overlap_cases.json``) asked of the real judge. It calls a model, so it is run by hand only:

    python3 hubofhubs/consciousness/conversation_parts/tests/run_overlap_cases.py"""
import json
from pathlib import Path

CASES = Path(__file__).with_name("overlap_cases.json")


def main() -> int:
    from hubofhubs.api import how_it_relates, relation_judge
    from hubofhubs.consciousness.conversation_parts.judging import ROLE
    from hubofhubs.intelligence.subconscious.focus_context.judge import fast_ask
    from hubofhubs.world.model_plumbing.model_tier_chooser import role_tiers

    judge = relation_judge(fast_ask(role_tiers.tier_for(ROLE)))
    cases = json.loads(CASES.read_text(encoding="utf-8"))
    right = 0
    for case in cases:
        got = how_it_relates(case["running"], case["request"], case["intent_owner"], judge=judge)
        passed = got.relation == case["expected"] and list(got.with_requests) == case["with_requests"]
        right += passed
        if not passed:
            print(f"FAIL {case['name']}: expected {case['expected']} {case['with_requests']}, got {got.relation} {list(got.with_requests)} ({got.reason})")
    print(f"{right}/{len(cases)} passed")
    return 0 if right == len(cases) else 1


if __name__ == "__main__":
    raise SystemExit(main())
