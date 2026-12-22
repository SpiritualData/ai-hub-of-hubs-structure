"""Rebuild cases.json: forty drawn people, each living thirty days with a set of open questions.

    python3 evaluation/next_question/build_cases.py

A person has their own chance of answering each kind of question, and a patience: how many questions passed over within seven days before they turn the questions off. A question carries the fields a caller
would state; what its answer is really worth to the person is drawn around what those fields suggest and is never shown to an arm, so an arm that trusts the fields fully is also wrong at times. Some questions
open later, some held answers grow old or lose what they stood on. The seed and every range were fixed before any arm was scored."""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
PEOPLE, DAYS = 40, 30
KINDS = ("answer", "check", "milestone")


def build():
    draw = random.Random(20261222)
    cases = []
    for person in range(1, PEOPLE + 1):
        chance = {k: draw.choice((0.15, 0.4, 0.65, 0.9)) for k in KINDS}
        questions = []
        for n in range(1, draw.randint(9, 25)):
            kind = draw.choice(KINDS)
            questions.append({"id": f"q{n}", "kind": kind, "opens": 0 if draw.random() < 0.6 else draw.randint(1, DAYS - 1), "certainty": None if kind == "answer" else draw.choice((0.25, 0.5, 0.75, 1.0)),
                              "age_days": draw.choice((0, 10, 40, 120)), "changed_since": draw.random() < 0.2, "unblocks": [f"w{i}" for i in range(draw.choice((0, 0, 1, 2, 4)))],
                              "rank": draw.randint(0, 5), "moves_milestone": kind == "milestone", "effort": draw.choice((0.5, 1, 3)), "surprise": round(draw.lognormvariate(0, 0.6), 3)})
        cases.append({"id": f"person-{person:02d}", "kind": "thirty-days", "expect": {}, "args": {
            "chance": chance, "patience": draw.randint(3, 6), "questions": questions, "luck": [round(draw.random(), 4) for _ in range(DAYS)]}})
    return cases


if __name__ == "__main__":
    (HERE / "cases.json").write_text(json.dumps(build(), indent=1) + "\n", encoding="utf-8")
