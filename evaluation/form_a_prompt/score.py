"""Scores an arm of Form a prompt from its solution on written cases over a small neutral prompt solution (a trip length): the prompt starts with the application
question, carries every slot with its explanatory phrase and the one-liners of its problems and ideals, asks the parameters or the inputs as chosen, keeps given and
supplied data as named fields, is replaced in a section only by a recorded override, and a reply is read into a value and a certainty per slot or refused with
what is missing. One number: the share of cases whose result equals what is expected. No model call: the reply is part of the case."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from offline import judge  # noqa: E402


def adapt(implementation, meter):
    from hubofhubs.world.model_plumbing.solution_prompts.tests.support import item, records

    def run(kind, args):
        rows = [item(i, "days") for i in range(args.get("items", 0))] + list(args.get("rows", []))
        arm = implementation(records(rows))
        options = args.get("options", {})
        suppliers = {sid: (lambda names, given, out=out: {n: out[n] for n in names if n in out}) for sid, out in args.get("suppliers", {}).items()}
        try:
            if kind == "refuse":
                arm.render(args["solution"], args.get("values"), **options)
                return {"refused": False}
            shown = arm.render(args["solution"], args.get("values"), **({"suppliers": suppliers} if suppliers else {}), **options)
        except Exception as error:      # noqa: BLE001  a refusal is a result the case may expect
            return {"refused": type(error).__name__}
        text = shown.text
        out = {"first": text.splitlines()[0], "slots": list(shown.slots), "given": list(shown.given),
               "present": all(p in text for p in args.get("look", [])), "absent": all(p not in text for p in args.get("never", []))}
        if kind == "parse":
            read = arm.parse(shown, args["reply"])
            out = {"ok": read.ok, "values": read.values, "certainty": read.certainty, "missing": read.missing, "extra": read.extra}
        if kind == "supply":
            out["provenance"] = {d.name: d.provenance for d in shown.data}
        if kind == "override":
            out["overrides"] = list(shown.overrides)
        return out
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    kinds = sorted({r["kind"] for r in rows})
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == k)}/{sum(r['kind'] == k for r in rows)}" for k in kinds}
