"""Scores an arm of Rate a prompt solution on written cases: each prompt solution registered in the hub passes every deterministic check, and neutral solutions that
are badly formed (a slot with no explanatory phrase, no application question, a blown token budget, a reply that leaves a slot unfilled, a chain that does not reach
the core) fail the named check and so cannot be rated. One number: the share of cases where the checks give what is expected. No model call. ``build_cases.py``
adds a case for every prompt solution found in the records, so registering a prompt solution puts it under this metric."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402

ROOT = Path(__file__).resolve().parents[2] / "hubofhubs"


def adapt(implementation, meter):
    from hubofhubs.world.model_plumbing.solution_prompts.records import repo_records
    from hubofhubs.world.model_plumbing.solution_prompts.tests.support import records

    def run(kind, args):
        arm = implementation(repo_records(ROOT) if kind == "registered" else records(trip=args.get("trip")), args.get("budget", 1800))
        done = arm.rate(args["solution"], args.get("cases", []))
        return {"gate": done["gate"], "failed": done["failed"]}
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == k)}/{sum(r['kind'] == k for r in rows)}" for k in sorted({r["kind"] for r in rows})}
