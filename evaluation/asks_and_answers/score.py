"""Scores an Asks and Answers arm: does each scripted conversation with a fake esoi end as the case's rule says?

A case is a list of ``steps`` (``offer``, ``answer``, ``route``) against a fake esoi that holds the case's open acts and records each call. The result of a case is the short summary of
every step and how many calls applied anything; it passes when it equals the written ``expect``. One number: the share of cases that pass, balanced with cost and time by
``[balance.asks_and_answers]`` (accuracy 70%, cost 15%, time 15%, fixed before any arm was scored). No model call, no network, no real esoi."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402


class Result:
    def __init__(self, returncode, stdout="", stderr=""):
        self.returncode, self.stdout, self.stderr = returncode, stdout, stderr


class FakeEsoi:
    """Stands in for the esoi program: ``next`` and ``pending`` list the case's acts, anything else succeeds, and every call is recorded."""

    def __init__(self, acts, raw=None, fail=False):
        self.acts, self.raw, self.fail, self.calls = acts, raw, fail, []

    def __call__(self, argv, env, timeout):
        self.calls.append(list(argv))
        args = argv[argv.index("--config") + 2:] if "--config" in argv else argv[3:]
        if self.fail:
            return Result(2, "", "esoi broke")
        if self.raw is not None:
            return Result(0, self.raw)
        if args[0] == "pending":
            return Result(0, json.dumps([{"id": a["act_id"], "status": "open", "act": a} for a in self.acts]))
        if args[0] == "next":
            return Result(0, json.dumps({"kind": "intent", "act": self.acts[0]} if self.acts else {"kind": "intent"}))
        return Result(0, "ran " + " ".join(args))

    def applied(self):
        return [c for c in self.calls if "--apply" in c]


def classifier_of(name):
    if name == "none":
        return None
    if name.startswith("pick:"):
        return lambda text, candidates, pick=name[5:]: pick

    def broken(text, candidates):
        raise RuntimeError("the model call failed")
    return broken


def summary(op, got):
    if op == "offer":
        return {"op": op, "ok": got["ok"], "asks": [{"id": a["id"], "buttons": [b["choice_id"] for b in a["buttons"]]} for a in got["asks"]]}
    if op == "answer":
        return {"op": op, "ok": got["ok"], "status": got["status"], "repeat": bool(got.get("repeat"))}
    return {"op": op, "route": got["route"], "choice_id": got.get("choice_id", ""), "focus": got.get("focus", "")}


def adapt(implementation, meter):
    from hubofhubs.consciousness.asks_and_answers.answers import MemoryAnswers

    def run(kind, args):
        fake = FakeEsoi(args["acts"], args.get("raw"), args.get("fail", False))
        arm = implementation(runner=fake, answers=MemoryAnswers(), classifier=classifier_of(args.get("classifier", "none")))
        out = []
        for step in args["steps"]:
            op = step["op"]
            if op == "offer":
                out.append(summary(op, arm.offer(step.get("person", "alice"), step.get("focus", ""))))
            elif op == "answer":
                out.append(summary(op, arm.answer(step.get("person", "alice"), step["ask_id"], step["choice_id"])))
            else:
                out.append(summary(op, arm.route(step.get("text", ""), choice_id=step.get("choice_id", ""), ask_id=step.get("ask_id", ""), focus=step.get("focus", ""),
                                                 open_asks=step.get("open_asks", []), focus_candidates=step.get("focus_candidates", []))))
        return {"steps": out, "applied": len(fake.applied())}
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r.get('kind') == k)}/{sum(r.get('kind') == k for r in rows)}" for k in sorted({r.get("kind") for r in rows})}
