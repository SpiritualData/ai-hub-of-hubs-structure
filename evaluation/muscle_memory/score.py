"""Scores a Muscle Memory arm: is the right operation recalled first for a supported request, and nothing for an unsupported one?

Cases are invented and neutral (``build_cases.py``, source tag ``invented-neutral``): a catalog of declared operations, a request and the name of the operation that serves it
(or none). A ``supported`` case passes when the first operation recalled is the expected one; an ``unsupported`` case passes when nothing is recalled. The one number is the
share of cases passed; ``details`` carries the share per kind. No model call, no network."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def adapt(implementation, meter):
    def run(kind, args):
        return [item["name"] for item in implementation(args["operations"]).recall(args["request"], limit=args["limit"])]
    return run


def score_case(fn, case):
    got = fn(case["kind"], case["args"])
    want = case["expect"]
    ok = (not got) if want is None else bool(got) and got[0] == want
    return dict(ok=ok, kind=case["kind"], got=",".join(got)[:60], note="" if ok else f"expected {want or 'nothing'}")


def aggregate(rows):
    return {f"{kind}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == kind)}/{sum(r['kind'] == kind for r in rows)}" for kind in sorted({r["kind"] for r in rows})}
