"""Scores an arm of Group overlapping topic cards on written cases with a scripted reply (no model call): the groups the reply names are read as 0-based index groups only
when they cover every card exactly once, and a card left out, a card named twice, a number outside the cards, a reply that is not the standard shape and a failing call all
read as no grouping; the one prompt the arm sends carries the cards as named data and the application question first. One number: the share of cases whose result equals
what is expected."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402


def adapt(implementation, meter):
    def run(kind, args):
        sent = []

        def ask(prompt):
            sent.append(prompt)
            if args.get("raises"):
                raise RuntimeError("down")
            return args["reply"] if isinstance(args["reply"], str) else json.dumps(args["reply"])
        groups = implementation().group(args["cards"], ask)
        out = {"groups": groups, "calls": len(sent)}
        if sent:
            out["prompt_ok"] = sent[0].startswith("Question: Which of these topic cards describe the same concept?") and (f'<cards>{args["cards"]}</cards>' in sent[0] or f'<cards>\n{args["cards"]}\n</cards>' in sent[0])
        return out
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == k)}/{sum(r['kind'] == k for r in rows)}" for k in sorted({r["kind"] for r in rows})}
