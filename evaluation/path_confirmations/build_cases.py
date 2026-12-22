"""Rebuild cases.json: forty people, each taking the same kind of path five times, with the answers an AI gave along it.

    python3 evaluation/path_confirmations/build_cases.py

How sure the AI was and whether a person kept the answer are drawn, together, from the 120 recorded answers of ``evaluation/confirm_answer`` (sixty written, sixty real decisions), so the certainty is
as informative here as it was measured to be. A person is steady about a topic: what they did with an answer on it the first time they do again in four paths of five, which is an assumption stated here,
and it is what there is to learn. What each answer is used for is drawn evenly but for a step that cannot be undone, which one answer in six feeds. The seed is fixed."""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "confirm_answer"))
from live_run import observed  # noqa: E402

PEOPLE, PATHS, STEADY = 40, 5, 0.8


def build():
    draw = random.Random(20261222)
    pool = [r for rows in observed() for r in rows if r["sure"] is not None]
    cases = []
    for person in range(1, PEOPLE + 1):
        topics = [{"topic": f"t{n}", "first": draw.choice(pool), "harm": draw.choices(("redo", "noticed", "lasting", "never"), (5, 5, 5, 3))[0]} for n in range(1, draw.randint(4, 9))]
        paths = []
        for _ in range(PATHS):
            row = []
            for t in topics:
                seen = t["first"] if draw.random() < STEADY else draw.choice(pool)
                row.append({"id": t["topic"], "topic": t["topic"], "harm": t["harm"], "sure": seen["sure"], "kept": bool(seen["kept"])})
            paths.append(row)
        cases.append({"id": f"person-{person:02d}", "kind": "five-paths", "args": {"paths": paths}, "expect": {}})
    return cases


if __name__ == "__main__":
    (HERE / "cases.json").write_text(json.dumps(build(), indent=1) + "\n", encoding="utf-8")
