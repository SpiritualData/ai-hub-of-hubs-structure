"""Scores a Neural Pathways arm: are the steps it offers the steps the held-out request actually needed, and no others?

Cases are invented and neutral (``build_cases.py``, source tag ``invented-neutral``), built from a synthetic history of earlier requests with the steps each took and
whether it met its goal. Per case the score is the F1 of the offered steps (kind, name and canonical arguments) against the needed steps, precision and recall weighted
equally, fixed before any arm was scored; a case that needs no step scores 1 for offering nothing and 0 otherwise. A case passes at F1 0.8 or more. The one number is the
share of cases passed; ``details`` carries the mean precision, the mean recall and the share passed per kind. No model call, no network."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

PASS_AT = 0.8


def key(step):
    return (step["kind"], step["name"], json.dumps(step.get("args", {}), sort_keys=True, separators=(",", ":")))


def adapt(implementation, meter):
    def run(kind, args):
        arm = implementation(args["history"], scope_tags=args["scope_tags"])
        return [{"kind": s["kind"], "name": s["name"], "args": s["args"]} for s in arm.pathway(args["request"], limit=4)]
    return run


def precision_recall(got, want):
    if not want:
        return (1.0 if not got else 0.0), 1.0
    hit = len({key(s) for s in got} & {key(s) for s in want})
    return (hit / len(got) if got else 0.0), hit / len(want)


def score_case(fn, case):
    got = fn(case["kind"], case["args"])
    precision, recall = precision_recall(got, case["expect"])
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    ok = f1 >= PASS_AT
    return dict(ok=ok, f1=round(f1, 4), precision=round(precision, 4), recall=round(recall, 4), kind=case["kind"], got=",".join(s["name"] for s in got)[:60],
                note="" if ok else f"expected {','.join(s['name'] for s in case['expect']) or 'nothing'}")


def aggregate(rows):
    out = {"mean_precision": round(sum(r["precision"] for r in rows) / max(len(rows), 1), 4), "mean_recall": round(sum(r["recall"] for r in rows) / max(len(rows), 1), 4)}
    for kind in sorted({r["kind"] for r in rows}):
        out[f"{kind}_passed"] = f"{sum(bool(r['ok']) for r in rows if r['kind'] == kind)}/{sum(r['kind'] == kind for r in rows)}"
    return out
