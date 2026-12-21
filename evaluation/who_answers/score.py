"""Scores a Choose-who-answers arm: for each of the forty real pending inputs, does the arm settle it the way the record says it should have been settled?

A case is the facts the caller knows of one pending input (``args.pending``) and the expected ``way`` (and, for the ways that fix it, the ``answerer``). It passes when the arm's ``way``
(and ``answerer`` where the case names one) equal the written ones. One number: the share of cases that pass, balanced with cost and time by ``[balance.who_answers]`` (accuracy 70%, cost 15%,
time 15%, fixed before any arm was scored). No model call, no network."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402


def adapt(implementation, meter):
    arm = implementation()

    def run(kind, args):
        got = arm.choose(args["pending"])
        return {key: got[key] for key in ("way", "answerer")}
    return run


def score_case(fn, case):
    got = fn(case["kind"], case["args"])
    want = case["expect"]
    got = {key: got[key] for key in want}
    return dict(judge(got, case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r.get('kind') == k)}/{sum(r.get('kind') == k for r in rows)}" for k in sorted({r.get("kind") for r in rows})}
