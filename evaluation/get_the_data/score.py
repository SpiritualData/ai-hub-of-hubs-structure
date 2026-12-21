"""Scores an arm of Get the data for named slots on written cases over a small neutral prompt solution: a slot a used solution declares is supplied by name with that
solution as its provenance, one supplier of several slots runs once, a supplier that raises or omits a slot leaves it unsupplied and said, a slot the caller gives is
never supplied, a list longer than the threshold is cut to the limit. One number: the share of cases whose result equals what is expected. No model call."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402


def adapt(implementation, meter):
    from hubofhubs.world.model_plumbing.solution_prompts.tests.support import records

    def run(kind, args):
        calls = []

        def supplier(names, given):
            calls.append(tuple(names))
            if args.get("raises"):
                raise RuntimeError("down")
            return {n: ([f"line {i} about {n}" for i in range(args["long"])] if args.get("long") else f"value of {n}") for n in names if n not in args.get("omit", [])}
        got = implementation({"daily-prices": supplier}).get(records(), "pick-a-trip-length", args["slots"], args.get("given", {}), "line 3 about budget")
        return {"supplied": {n: d.provenance for n, d in got["data"].items()}, "calls": len(calls), "problems": len(got["problems"]),
                "largest": max([len(d.value) for d in got["data"].values() if isinstance(d.value, list)] or [0])}
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == k)}/{sum(r['kind'] == k for r in rows)}" for k in sorted({r["kind"] for r in rows})}
