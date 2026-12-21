"""Scores an arm of Migrate a prompt to a solution on written cases over a small neutral prompt solution: an accounting in which every unit of the old text has one real
home is accepted; a unit with no home, two homes, a spec place the spec does not hold, an unknown knowledge id, a rule outside the standard reply or a drop with no reason is
refused with the problem named; the paired gate passes only when the new mean score is at least the old one (scripted replies, no model call). One number: the share of
cases whose result equals what is expected."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402

OLD = "How many days should the trip last? Use the budget first.\nReply with JSON only.\nWrite no em dashes."


def adapt(implementation, meter):
    from hubofhubs.world.model_plumbing.solution_prompts.tests.support import item, records

    def run(kind, args):
        arm = implementation(records([item(1)]))
        if kind == "gate":
            cases = [{"id": str(n), "gold": g} for n, g in enumerate(args["gold"])]
            done = arm.compare(cases, lambda c: "old " + c["gold"], lambda c: "new " + c["gold"], lambda p: p.split()[0], lambda c, r: args["scores"][r][cases.index(c)])
            return {"ok": done["ok"], "difference": done["difference"]}
        done = arm.check("pick-a-trip-length", OLD, args["homes"])
        return {"ok": done["ok"], "problems": [p.split(":")[0] if p.startswith("unit") else p[:30] for p in done["problems"]], "units": done["units"]}
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == k)}/{sum(r['kind'] == k for r in rows)}" for k in sorted({r["kind"] for r in rows})}
