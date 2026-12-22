"""Rebuild cases.json for Continue a path from kept outputs: thirty paths, each stopped, continued and changed.

    python3 evaluation/kept_path/build_cases.py

A path is a random graph of three to nine steps (the seed is fixed): some are AI answers, the last one or two write. ``change`` names an answer the person changes at the end. ``fewest`` is worked out here
from the graph alone: every step once, then only the steps under the changed answer, and one act for each write (plus one change of it when it is under the changed answer)."""
import json
import random
from pathlib import Path


def under(steps, start):
    found = set()
    for s in steps:
        if set(s["needs"]) & (found | {start}):
            found.add(s["id"])
    return found


def build():
    draw = random.Random(20261222)
    cases = []
    for n in range(1, 31):
        size, writes = draw.randint(3, 9), draw.randint(1, 2)
        steps = [{"id": f"s{i}", "needs": sorted(draw.sample([f"s{j}" for j in range(i)], min(i, draw.randint(1, 2)))) if i else [], "asks": i > 0 and draw.random() < 0.4, "writes": False} for i in range(size)]
        if not any(s["asks"] for s in steps):
            steps[-1]["asks"] = True
        steps += [{"id": f"w{i}", "needs": [draw.choice([s["id"] for s in steps if not s["writes"]])], "asks": False, "writes": True} for i in range(writes)]
        change = draw.choice([s["id"] for s in steps if s["asks"]])
        again = under(steps, change)
        settled = {s["id"] for s in steps if s["asks"] and s["id"] != change}
        # an answer the person gave stands, so nothing passes through it
        reach, open_steps = set(), {change}
        for s in steps:
            if set(s["needs"]) & (reach | open_steps) and s["id"] not in settled:
                reach.add(s["id"])
        calls = [s for s in steps if not s["writes"]]
        cases.append({"id": f"path-{n:02d}", "kind": "stop-continue-change", "args": {"steps": steps, "change": change},
                      "expect": {"calls": len(calls) + sum(s["id"] in reach for s in calls), "acts": sum(s["writes"] for s in steps), "revised": sum(s["writes"] and s["id"] in reach for s in steps)}})
        assert reach <= again
    return cases


if __name__ == "__main__":
    (Path(__file__).resolve().parent / "cases.json").write_text(json.dumps(build(), indent=1) + "\n", encoding="utf-8")
