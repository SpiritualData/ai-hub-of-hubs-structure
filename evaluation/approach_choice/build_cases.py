"""Rebuild cases.json for Choose approaches by likelihood: eleven written decisions with each rater's reply scripted, and what must be chosen, how it was settled and what is out.

    python3 evaluation/approach_choice/build_cases.py

They check the rule (gate, rating, tie, a part not rated, unread, outcomes), not whether a real rater reads a design well: the stages with real calls do that. Standard library only."""
import json
from pathlib import Path

A = {"name": "One folder", "how": "Every note is a file in one folder."}
B = {"name": "Folder and board", "how": "Each note is a file, and a copy is kept on a board."}
HIGH, MIDDLE, LOW = ["Shown", "Converging", "Running"], ["Partly shown", "Some agreement", "Built"], ["Stated only", "One view", "Described"]
BREAK = {"rule": 1, "quote": "a copy is kept on a board"}
cases = []


def add(name, first, second, chosen, settled_by, out=(), breaks=None, confirms=True, order=(A, B), outcomes=None, prefers=""):
    cases.append({"id": name, "kind": name.split("-")[0], "args": {
        "decision": {"question": "Where should notes live?", "ideals": ["A note is found again"], "settled": ["A note is kept in one place"], "facts": ["Twelve people write notes"],
                     "candidates": list(order), "outcomes": outcomes or {}},
        "ratings": {A["name"]: first, B["name"]: second}, "breaks": breaks or {}, "confirms": confirms, "prefers": prefers},
        "expect": {"chosen": chosen, "settled_by": settled_by, "out": list(out)}})


add("rate-higher-wins", HIGH, LOW, A["name"], "forecast")
add("rate-higher-wins-named-second", LOW, HIGH, B["name"], "forecast")
add("rate-order-named-does-not-matter", LOW, HIGH, B["name"], "forecast", order=(B, A))
add("tie-same-level", MIDDLE, ["Partly shown", "Converging", "Built"], B["name"], "tied")
add("tie-head-to-head", MIDDLE, ["Partly shown", "Converging", "Built"], A["name"], "head to head", prefers=A["name"])
add("gap-less-known-is-not-ahead", ["Partly shown", "n/a", "Built"], ["Partly shown", "One view", "Running"], B["name"], "tied")
add("gate-a-break-is-out", LOW, HIGH, A["name"], "forecast", [B["name"]], {B["name"]: BREAK})
add("gate-a-made-up-quote-is-not", LOW, HIGH, B["name"], "forecast", (), {B["name"]: dict(BREAK, quote="kept in three places")})
add("gate-an-unconfirmed-break-is-not", LOW, HIGH, B["name"], "forecast", (), {B["name"]: BREAK}, confirms=False)
add("unread-is-never-chosen", None, LOW, B["name"], "forecast")
add("outcomes-correct-a-level", HIGH, ["Shown", "Converging", "Nothing yet"], B["name"], "forecast", outcomes={"0.75": [0, 16]})
(Path(__file__).resolve().parent / "cases.json").write_text(json.dumps(cases, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(len(cases), "cases")
