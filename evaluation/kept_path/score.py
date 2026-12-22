"""Scores a Continue-a-path arm on thirty paths that stop for a person, go on with the answers, run once more with nothing new, and then have one answer changed.

Counted: model calls (every step that is not a write), acts (writes made) and changes to a write already made. A case fails when a write is made more than once or the last outputs are not those of a
fresh run with the final answers. Its score is the fewest calls the graph allows over the calls made, and 0 for a failed case. One number: the mean. No model call: a step stands in for one."""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def path_of(args, calls, acts, revised, said):
    from hubofhubs.intelligence.mind.kept_path.interface import PathStep

    def step(s):
        def think(values):
            calls.append(s["id"])
            text = s["id"] + "(" + ",".join(str(values[n]) for n in s["needs"]) + ")"
            return {"value": text, "sure": 0.25, "source": "inferred"} if s["asks"] else text

        def act(values):
            acts.append(s["id"])
            return {"act": s["id"], "holds": [values[n] for n in s["needs"]]}

        def revise(old, values):
            revised.append(s["id"])
            return dict(old, holds=[values[n] for n in s["needs"]])
        if s["writes"]:
            return PathStep(s["id"], act, tuple(s["needs"]), writes=True, harm="never", revise=revise)
        return PathStep(s["id"], think, tuple(s["needs"]), question=f"Which {s['id']}?" if s["asks"] else "")
    return [step(s) for s in args["steps"]]


def expected(args, answers):
    out = {}
    for s in args["steps"]:
        held = [str(out[n]) for n in s["needs"]]
        out[s["id"]] = {"act": s["id"], "holds": [out[n] for n in s["needs"]]} if s["writes"] else answers[s["id"]] if s["id"] in answers else s["id"] + "(" + ",".join(held) + ")"
    return out


def adapt(implementation, meter):
    def run(kind, args):
        from hubofhubs.intelligence.mind.kept_path.stores import MemoryKept
        calls, acts, revised, answers = [], [], [], {}
        store = MemoryKept()
        held = implementation(store) if implementation.__name__ == "StartOver" else None
        arm = lambda: held or implementation(store)      # noqa: E731  a fresh arm over the same store is a new process
        steps = lambda: path_of(args, calls, acts, revised, answers)      # noqa: E731
        got = arm().carry_on("p", steps())
        while got.asks:
            now = {i: q["value"] for q in got.asks for i in q["ids"]}
            answers.update(now)
            got = arm().carry_on("p", steps(), now)
        # an answer nobody was asked about is confirmed as it is, so every answer is the person's before one changes
        rest = {s["id"]: got.outputs[s["id"]] for s in args["steps"] if s["asks"] and s["id"] not in answers and s["id"] in got.outputs}
        answers.update(rest)
        got = arm().carry_on("p", steps(), rest)
        got = arm().carry_on("p", steps())
        answers[args["change"]] = "changed"
        got = arm().carry_on("p", steps(), {args["change"]: "changed"})
        return {"calls": len(calls), "repeated": sum(n - 1 for n in Counter(acts).values()), "acts": len(acts), "revised": len(revised),
                "right": json.loads(json.dumps(dict(got.outputs))) == expected(args, answers), "status": got.status}
    return run


def score_case(fn, case):
    got, want = fn(case["kind"], case["args"]), case["expect"]
    ok = got["right"] and not got["repeated"] and got["status"] == "done"
    return dict(ok=ok, score=round(want["calls"] / got["calls"], 4) if ok and got["calls"] else 0.0, kind=case["kind"], got=f"{got['calls']} calls", note="" if ok else json.dumps(got)[:120],
                calls_made=got["calls"], fewest=want["calls"], repeated=got["repeated"], revised=got["revised"], revisions_due=want["revised"])


def aggregate(rows):
    if not rows:
        return {}
    return {name: sum(r[name] for r in rows if name in r) for name in ("calls_made", "fewest", "repeated", "revised", "revisions_due")}
