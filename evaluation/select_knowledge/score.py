"""Scores an arm of Select knowledge for a slot on written cases: a place with the threshold number of items or fewer includes them all and never builds or calls a
retriever, a larger one is ranked and cut to the limit with a person's items first, inactive items and override rows are left out, and the items of the solution
specialized are included. One number: the share of cases whose result equals what is expected. No model call."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402


def adapt(implementation, meter):
    from hubofhubs.world.model_plumbing.solution_prompts import knowledge as kn
    from hubofhubs.world.model_plumbing.solution_prompts.tests.support import item, records

    class Spy:
        calls = 0

        def retrieve(self, query, files, budget_tokens):
            Spy.calls += 1
            from hubofhubs.intelligence.subconscious.context_retriever.lexical import Bm25Body
            return Bm25Body().retrieve(query, files, budget_tokens)

    def run(kind, args):
        Spy.calls = 0
        rows = [item(i, "days") for i in range(args["items"])]
        for n, patch in args.get("patch", {}).items():
            rows[int(n)].update(patch)
        arm = implementation(retriever=Spy())
        chosen = arm.select(records(rows), "pick-a-trip-length", args.get("request", ""), ["days"], kinds=args.get("kinds"))
        days = chosen.get("days")
        whole = chosen.get("")
        return {"mode": days.mode if days else "none", "total": days.total if days else 0, "picked": len(days.picked) if days else 0,
                "first": days.picked[0].id if days and days.picked else "", "retriever_calls": Spy.calls, "whole_mode": whole.mode if whole else "none"}
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == k)}/{sum(r['kind'] == k for r in rows)}" for k in sorted({r["kind"] for r in rows})}
