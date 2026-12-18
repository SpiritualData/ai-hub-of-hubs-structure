"""Scores the arm of Judge whether context is sufficient on its written cases (``cases.json``): the share of cases whose result equals what is expected, over ``line`` cases (the line the rule
reads from score and label pairs and how many labels the verdict at it gets right) and ``judge`` cases (the verdict and the 0 to 1 score for an item and value, or the refusal). No model is called."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
HERE = Path(__file__).resolve().parent


def run(args):
    from hubofhubs.intelligence.critical_thinking.context_sufficiency import judge
    if args["kind"] == "line":
        points = [tuple(p) for p in args["points"]]
        line = judge.line_from_cases(points)
        agree, total = judge.agreement(points, line) if points else (0, 0)
        return {"line": "inf" if line == float("inf") else line, "agree": agree, "of": total}
    answers = args["answers"]
    scorers = {name: (lambda value, table=table: table[value]) for name, table in answers.items()}
    arm = judge.ScoredAgainstALine(scorers, line=args["line"])
    try:
        return dict(arm.judge(args["item"], args["value"]))
    except Exception as error:      # noqa: BLE001  the case says which refusal it expects
        return {"raises": type(error).__name__}


def score_case(case):
    try:
        got = run(case["args"])
    except Exception as error:      # noqa: BLE001
        return {"id": case["id"], "ok": False, "note": f"{type(error).__name__}: {error}"[:140]}
    ok = got == case["expect"]
    return {"id": case["id"], "ok": ok, "note": "" if ok else f"expected {json.dumps(case['expect'])}, got {json.dumps(got)}"}
