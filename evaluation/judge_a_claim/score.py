"""Scores an arm of Judge a claim against evidence on written cases with a scripted reply (no model call): one verdict per numbered claim is read from the standard
reply, a number outside the claims and a verdict with no true or false are left out, a reply that is not the standard shape gives no verdict, and the one prompt the
arm sends starts with the application question and carries the claims and the evidence as named data. One number: the share of cases whose result equals what is
expected."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402

QUESTION = "Task: Decide, for each claim, whether it fails the task on this evidence."


def adapt(implementation, meter):
    def run(kind, args):
        sent = []

        def ask(prompt):
            sent.append(prompt)
            return args["reply"] if isinstance(args["reply"], str) else json.dumps(args["reply"])
        value = implementation().judge(args["task"], args["claims"], args["evidence"], ask)
        out = {"value": {str(k): v for k, v in value.items()}, "calls": len(sent)}
        if sent:
            out["prompt_ok"] = sent[0].startswith(QUESTION) and f'<evidence>{args["evidence"]}</evidence>' in sent[0]
        return out
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {"judge_passed": f"{sum(bool(r['ok']) for r in rows)}/{len(rows)}"}
