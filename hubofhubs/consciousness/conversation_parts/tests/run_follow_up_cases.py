"""The judged cases of whom words that name nobody are said to (``follow_up_cases.json``) asked of the real judge: Ann writes, Ben and Dana are there, Cook is an AI, and Scout too where a case
expects a list. It calls a
model, so it is run by hand only:

    python3 hubofhubs/consciousness/conversation_parts/tests/run_follow_up_cases.py [words of a case's name, to run it alone]"""
import json
import sys
from pathlib import Path

CASES = Path(__file__).with_name("follow_up_cases.json")


def main() -> int:
    from hubofhubs.api import Conversation, ConversationMessage, EarlierMessage, Participant, follow_up_judge, just_answered, whom_it_is_for
    from hubofhubs.consciousness.conversation_parts.judging import ROLE
    from hubofhubs.intelligence.subconscious.focus_context.judge import fast_ask
    from hubofhubs.world.model_plumbing.model_tier_chooser import role_tiers

    ask = fast_ask(role_tiers.tier_for(ROLE))
    people = (Participant("ann", "Ann"), Participant("ben", "Ben"), Participant("dana", "Dana"))
    cook, scout = Participant("cook", "Cook", kind="AI"), Participant("scout", "Scout", kind="AI")
    theirs = tuple(Participant(f"ai-{one.id}", one.name, kind="AI", acts_for=one.id) for one in people[1:])
    cases = [one for one in json.loads(CASES.read_text(encoding="utf-8")) if " ".join(sys.argv[1:]) in one["name"]]
    right = 0
    for case in cases:
        several = isinstance(case["expected"], list)      # the ids of the AIs it is said to, in a chat with both; else "ai" or "people" in a chat with Cook
        here = Conversation((*people, *theirs) if case.get("ais_of_people") else (*people, cook, scout) if several else (*people, cook))
        ais = {one.id for one in here.ais}
        earlier = [EarlierMessage(id=str(i), sender=who, text=text, from_ai=who in ais, name=who.removeprefix("ai-").title(), replied_to_id=str(i - 1) if who in ais else "",
                                  minutes_ago=1 + 60 * case["hours_later"]) for i, (who, text) in enumerate(case["earlier"])]
        writing = {"cook": case["earlier"][-1][1]} if case["state"] == "writing" else {}
        answering = just_answered(earlier, "ann") if several else ("cook",)
        parts = whom_it_is_for(here, ConversationMessage("ann", case["message"], answering=answering), follow_up_judge(ask, here, earlier, writing)).parts
        got = sorted(one.id for one in parts) if several else "ai" if parts else "people"
        right += got == case["expected"]
        if got != case["expected"]:
            print(f"FAIL {case['name']}: \"{case['message']}\" expected {case['expected']}, got {got}")
    print(f"{right}/{len(cases)} passed")
    return 0 if right == len(cases) else 1


if __name__ == "__main__":
    raise SystemExit(main())
