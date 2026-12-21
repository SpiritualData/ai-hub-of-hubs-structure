"""Scores an arm of Brief a worker session on written cases (no model call): for each brief the hub hands a worker session, the text the arm forms from the recorded lines
equals, character for character, the text of the hand-written constant it replaced; a part, an option or a value the records do not hold is refused. One number: the share of
cases whose result equals what is expected."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402


def adapt(implementation, meter):
    def run(kind, args):
        arm = implementation()
        try:
            text = arm.render(args["part"], args.get("values"), args.get("options", ())).text
        except ValueError:
            return {"refused": True}
        return {"identical": text == args["old_text"]} if kind == "equals" else {"refused": False}
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == k)}/{sum(r['kind'] == k for r in rows)}" for k in sorted({r["kind"] for r in rows})}
