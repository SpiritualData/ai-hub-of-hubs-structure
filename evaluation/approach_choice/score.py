"""Scores an arm of Choose approaches by likelihood on written decisions with scripted raters: the candidate chosen, how the choice was settled and what was ruled out all equal what the case
expects. One number: the share of cases. No model call."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402

AREAS = ("Effectiveness", "Perspectives", "Carrier")


def rater_of(args):
    def ask(prompt):
        if "about to be ruled out" in prompt:
            return json.dumps({"breaks": args["confirms"], "why": "The words say so."})
        if "were rated alike" in prompt:
            names = sorted(args["ratings"], key=lambda n: prompt.index(f"\n{n}: "))
            return json.dumps({"ideals": [{"ideal": 1, "better": "AB"[names.index(args["prefers"])] if args["prefers"] else "same"}]})
        name = next(n for n in args["ratings"] if f"\n{n}: " in prompt)
        levels = args["ratings"][name]
        held = args["breaks"].get(name)
        return "" if levels is None else json.dumps({"breaks": [held] if held else [], "parts": {a: {"level": v, "reason": "A recorded fact."} for a, v in zip(AREAS, levels)}})
    return ask


def adapt(implementation, meter):
    def run(kind, args):
        got = implementation([rater_of(args)]).choose(args["decision"])
        return {"chosen": got["chosen"], "settled_by": got["settled_by"], "out": [o["name"] for o in got["out"]]}
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r.get('kind') == k)}/{sum(r.get('kind') == k for r in rows)}" for k in ("rate", "tie", "gap", "gate", "unread", "outcomes")}
