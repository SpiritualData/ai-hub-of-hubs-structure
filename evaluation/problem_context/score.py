"""Scores an arm of Gather context for problems on written sources with a scripted reader: the signals placed, the problems found missing, what was withheld and what was read all equal what
the case expects. One number: the share of cases. No model call; what a real model finds is the next stage's question."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402

KINDS = ("signal", "missing", "privacy", "choice", "unread")


def number_of(item_id, items, prompt):
    """The number the prompt gave an item, found by its text, so a case names items by id whatever order an arm reads them in; 99 when the arm did not show it."""
    text = next((i["text"] for i in items if i["id"] == item_id), None)
    lines = [line for line in prompt.splitlines() if text and line.endswith(text)]
    return int(lines[0].split(".")[0]) if lines else 99


def as_numbered(reply, items, prompt):
    """The scripted reply with each item id replaced by the number the prompt gave it."""
    if isinstance(reply, dict):
        return {k: number_of(v, items, prompt) if k == "item" else as_numbered(v, items, prompt) for k, v in reply.items()}
    return [as_numbered(r, items, prompt) for r in reply] if isinstance(reply, list) else reply


def adapt(implementation, meter):
    def run(kind, args):
        seen = []

        def ask(prompt):
            seen.append(prompt)
            reply = as_numbered(args["reply"], args["request"]["items"], prompt)
            return reply if isinstance(reply, str) else json.dumps(reply)
        got = implementation(ask).gather(args["request"])
        out = {"context": [[s["problem_id"], s["item_id"], s["when"], s["source"], s["quote"]] for s in got["context"]],
               "missing": [[m["description"], [s["item_id"] for s in m["signals"]]] for m in got["missing"]],
               "withheld": got["withheld"], "read": got["read"], "unread": got["unread"], "calls": len(seen)}
        secret = args.get("never_shown")
        if secret:
            out["leaked"] = any(secret in p for p in seen) or secret in json.dumps(got)
        if "private" in args:
            out["private"] = sorted(s["item_id"] for s in got["context"] + [s for m in got["missing"] for s in m["signals"]] if s["private"])
        return out
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r.get('kind') == k)}/{sum(r.get('kind') == k for r in rows)}" for k in KINDS}
