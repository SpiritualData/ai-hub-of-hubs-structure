"""Scores an arm of Read how sure a person is from their words on written cases with a scripted reply (no model call): the level the reply names is read as that
level of ESOI's certainty scale, a null, an unknown phrase, a reply that is not the standard shape, empty words and a failing call all read as no level, and the one
prompt the arm sends carries the words as named data and the application question first. One number: the share of cases whose result equals what is expected."""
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
        level = implementation().read(args["words"], ask)
        out = {"level": level, "calls": len(sent)}
        if sent:
            out["prompt_ok"] = sent[0].startswith("Question: How sure does the person sound about their answer?") and f'<given name="words">{args["words"]}</given>' in sent[0]
        return out
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == k)}/{sum(r['kind'] == k for r in rows)}" for k in sorted({r["kind"] for r in rows})}
