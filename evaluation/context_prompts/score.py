"""Scores an arm of the context prompt solutions (Write search queries for a task, Write keyword queries for a task, Choose relevant candidates for a task,
Describe what a task touches, Find what records say about a need) on written cases with a scripted reply (no model call): the asked slot is read from the
standard reply, an unreadable reply reads as each solution says (no queries, no choice, no description), and the one prompt the arm sends starts with the
solution's application question and carries its data as named fields. One number per kind: the share of cases whose result equals what is expected."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402

QUESTIONS = {"queries": "Question: Which short, diverse search queries would help retrieve the context this task needs?",
             "keywords": "Question: Which keyword or phrase queries would a full-text search over source files need",
             "choose": "Question: Which of these candidates are genuinely relevant to the task?",
             "describe": "Question: What does this task do, and which region does it touch?",
             "find": "Question: What in this group of records bears on the need?"}


def adapt(implementation, meter):
    def run(kind, args):
        sent = []

        def ask(prompt):
            sent.append(prompt)
            if args.get("raises"):
                raise RuntimeError("down")
            return args["reply"] if isinstance(args["reply"], str) else json.dumps(args["reply"])
        try:
            value = implementation()(kind, args, ask)
        except RuntimeError:
            value = "raised"
        out = {"value": value, "calls": len(sent)}
        if sent and not args.get("raises"):
            task = args.get("task") or args["values"]["need"]
            out["prompt_ok"] = sent[0].startswith(QUESTIONS[kind]) and task in sent[0] and ("<task>" in sent[0] or "<need>" in sent[0])
        return out
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == k)}/{sum(r['kind'] == k for r in rows)}" for k in sorted({r["kind"] for r in rows})}
