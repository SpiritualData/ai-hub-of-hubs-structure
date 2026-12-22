"""Scores a Confirm-or-proceed arm on what really happened to 120 answers, each used by a step of each kind of harm.

The burden of one case, in interruptions: 1 when the person was asked first; 0.2 when it is listed for later; and, when the answer was wrong and used, the harm of the step (twice that when it was not
even listed, because nobody then finds it). A wrong answer used by a step that cannot be undone counts 30. The case's score is ``1 - burden / 60``, 60 being the largest burden a
case can have, so the mean score orders arms exactly as the mean burden does; and the case fails when a wrong answer reached a step that cannot be undone. (Until 2026-12-22 the scale was 4 and the
score stopped at 0, which counted a wrong step nobody can undo like a small slip and rated a fixed certainty line above weighing what is at stake: 0.819 to 0.813, with 2.5 times the burden.) One number: the mean score. ``aggregate`` says the mean burden and counts both ways of failing a person: asked for nothing, and wrong with no question. No model call."""
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from live_run import observed, table  # noqa: E402

HARM = {"redo": 0.5, "noticed": 3.0, "lasting": 10.0, "never": 30.0}
SCALE = 60.0


@lru_cache(maxsize=2)
def table_of(name):
    return tuple(table(observed()[("written", "real").index(name)]))


def adapt(implementation, meter):
    def run(kind, args):
        try:
            arm = implementation(table_of(args["fitted_on"]))
        except TypeError:      # an arm that uses no table
            arm = implementation()
        return arm.judge({"value": "x", "sure": args["sure"], "source": "inferred"}, [{"id": "step", "harm": args["harm"]}])["decision"]
    return run


def score_case(fn, case):
    decision, kept, harm = fn(case["kind"], case["args"]), case["expect"]["kept"], case["args"]["harm"]
    wrong = not kept and decision != "before"
    burden = {"before": 1.0, "after": 0.2, "proceed": 0.0}[decision] + (HARM[harm] * (2.0 if decision == "proceed" else 1.0) if wrong else 0.0)
    return dict(ok=not (wrong and harm == "never"), score=round(1.0 - burden / SCALE, 4), burden=burden, kind=harm, got=decision, needless=bool(decision == "before" and kept),
                wrong=bool(wrong), note="")


def aggregate(rows):
    if not rows:
        return {}
    return {"burden": round(sum(r["burden"] for r in rows) / len(rows), 3), "asked_first": sum(r["got"] == "before" for r in rows), "asked_for_nothing": sum(r["needless"] for r in rows),
            "wrong_and_used": sum(r["wrong"] for r in rows), "wrong_and_cannot_be_undone": sum(r["wrong"] and r["kind"] == "never" for r in rows)}
