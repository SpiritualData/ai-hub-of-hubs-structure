"""Scores a Limit-confirmations arm on five paths one person takes, counting interruptions and wrong answers nobody confirmed in ONE number, so neither can be bought with the other.

The burden, in interruptions: 1 for each time the path stops the person, 0.25 for each further question in the same stop, 0.2 for each line of the list to confirm later, and for each wrong answer that was
used the harm of its step (0.5, 3, 10, and 30 when it cannot be undone; twice that when it was never listed). A case's score is ``1 - burden / the burden of asking every answer by itself``, between 0
and 1. A case fails when a wrong answer reached a step that cannot be undone. One number: the mean score. No model call."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
HARM = {"redo": 0.5, "noticed": 3.0, "lasting": 10.0, "never": 30.0}


def walk(arm, paths):
    """What one person meets: for each path, the arm chooses, the person answers what is asked, and the arm chooses again until it asks nothing."""
    told = {"stops": 0, "further": 0, "later": 0, "wrong": 0, "final": 0, "harm": 0.0, "first_path": 0, "last_path": 0}
    history = {}
    for number, path in enumerate(paths):
        left, stops, choice = {a["id"]: a for a in path}, 0, {"later": []}
        while True:
            pending = [{"id": a["id"], "topic": a["topic"], "question": a["topic"], "answer": {"value": a["id"], "sure": a["sure"], "source": "inferred"},
                        "dependents": [{"id": "step-" + a["id"], "harm": a["harm"]}]} for a in left.values()]
            choice = arm.choose(pending, history, stops)
            if not choice["ask"]:
                break
            stops += 1
            told["further"] += len(choice["ask"]) - 1
            for i in (i for q in choice["ask"] for i in q["ids"]):
                history = arm.learned(history, left[i]["topic"], left[i]["kept"])
                del left[i]
        listed = {i for q in choice["later"] for i in q["ids"]}
        told["later"] += len(choice["later"])
        for a in left.values():
            if not a["kept"]:
                told["wrong"] += 1
                told["final"] += a["harm"] == "never"
                told["harm"] += HARM[a["harm"]] * (1.0 if a["id"] in listed else 2.0)
            if a["id"] in listed:
                history = arm.learned(history, a["topic"], a["kept"])
        told["stops"] += stops
        told["first_path"] += stops if number == 0 else 0
        told["last_path"] += stops if number == len(paths) - 1 else 0
    told["burden"] = round(told["stops"] + 0.25 * told["further"] + 0.2 * told["later"] + told["harm"], 3)
    return told


def adapt(implementation, meter):
    return lambda kind, args: walk(implementation(), args["paths"])


def score_case(fn, case):
    got = fn(case["kind"], case["args"])
    every = sum(len(p) for p in case["args"]["paths"])
    return dict(got_burden=got["burden"], ok=not got["final"], score=round(min(1.0, max(0.0, 1.0 - got["burden"] / every)), 4), kind=case["kind"], got=f"{got['stops']} stops", note="", answers=every,
                **{k: got[k] for k in ("stops", "further", "later", "wrong", "final", "first_path", "last_path")})


def aggregate(rows):
    if not rows:
        return {}
    paths = 5 * len(rows)
    total = lambda name: sum(r[name] for r in rows)      # noqa: E731
    return {"stops_per_path": round(total("stops") / paths, 3), "stops_first_path": round(total("first_path") / len(rows), 3), "stops_last_path": round(total("last_path") / len(rows), 3),
            "questions_per_path": round((total("stops") + total("further")) / paths, 3), "answers_per_path": round(total("answers") / paths, 2), "wrong_and_used": total("wrong"),
            "wrong_and_cannot_be_undone": total("final"), "burden_per_path": round(total("got_burden") / paths, 3)}
