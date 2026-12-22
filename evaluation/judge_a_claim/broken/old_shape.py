"""BASELINE: what a first draft would read: the old hand-written reply shape ({"verdicts": [...]}) and every number it names, in or out of range. The cases must
give it no pass on the standard replies."""
import json


class Arm:
    def judge(self, task, claims, evidence, ask):
        raw = ask("Task: " + task)
        found = json.loads(raw) if raw.strip().startswith("{") else {}
        rows = found.get("verdicts") or []
        return {int(r["n"]) - 1: {"fails": r.get("fails"), "quote": r.get("quote", "")} for r in rows if isinstance(r, dict) and "n" in r}


def build(meter):
    from judge_a_claim.score import adapt
    return adapt(Arm, meter)
