"""Scores Elicit on its written cases (``cases.json``, built by ``build_cases.py``): one number, the share of cases whose every expected key equals what the run reports, and the same
for each group (a ``sources`` or ``values_by`` key is met when every name it lists has that source or value; the others must be equal; ``kept``: behaviour Elicit had before the change of 2026-12-17; ``new``: the sufficiency check, the item prompts, one pass over several interfaces). A case that raises, or
that calls a name the code under test does not have, fails. No model is called: the reply is written into the case, and the number of calls the code made is counted."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

HERE = Path(__file__).resolve().parent


class Scripted:
    """The one model call of a case: it returns the reply written into the case and counts how many times it was asked."""

    def __init__(self, reply):
        self.reply, self.calls = reply, 0

    def __call__(self, prompt):
        self.calls += 1
        return self.reply if isinstance(self.reply, str) else json.dumps(self.reply)


def checker(args):
    """The ``sufficient(item, value)`` a case hands in: a value listed in ``thin`` is too thin (with the score the case gives it, if any), a name in ``raises`` makes the check raise, else enough."""
    if args.get("thin") is None and not args.get("raises"):
        return None

    def sufficient(item, value):
        if item["name"] in args.get("raises", []):
            raise RuntimeError("the scorer is down")
        if value in (args.get("thin") or []):
            score = args.get("scores", {}).get(value)
            return {"sufficient": False, "score": score} if score is not None else False
        return True
    return sufficient


def run(args):
    from hubofhubs.intelligence.critical_thinking.esoi_application import elicit as module
    if args["mode"] == "interface_of":
        face = module.interface_of(args["row"])
        return {"inputs": [[i["name"], i["user_can_supply"], i.get("prompt", "")] for i in face["inputs"]]}
    ask = Scripted(args["reply"])
    sufficient = checker(args)
    extra = {"sufficient": sufficient} if sufficient is not None else {}
    if args["mode"] == "one":
        got = module.elicit(args["request"], args["interface"], ask, args["known"] or None, **extra)
        return {"missing": got["missing"], "thin": got.get("thin", []), "drafts": got["drafts"], "question": got["question"], "calls": ask.calls,
                "sources": {n: v["source"] for n, v in got["values"].items()}, "finding_kinds": sorted(f["kind"] for f in got["findings"])}
    got = module.elicit_together(args["request"], args["interfaces"], ask, args["known"] or None, **extra)
    asks = got["questions"]
    return {"calls": ask.calls, "order": [f"{a['solution_id']}.{a['name']}" if a["name"] else a["solution_id"] for a in asks], "reasons": [a["reason"] for a in asks],
            "values_by": {sid: {n: v["value"] for n, v in app["values"].items()} for sid, app in got["applications"].items()}}


def score_case(case):
    try:
        got = run(case["args"])
    except Exception as error:     # noqa: BLE001  a name the code does not have, or a raise, is a failed case
        return {"id": case["id"], "group": case["group"], "ok": False, "note": f"{type(error).__name__}: {error}"[:140]}
    inside = lambda key, want: all(got.get(key, {}).get(s) == x for s, x in want.items()) if key == "sources" else all(got.get(key, {}).get(s, {}).get(n) == x for s, d in want.items() for n, x in d.items())
    wrong = {k: got.get(k) for k, v in case["expect"].items() if got.get(k) != v and not (k in ("sources", "values_by") and inside(k, v))}
    return {"id": case["id"], "group": case["group"], "ok": not wrong, "note": "" if not wrong else f"expected {json.dumps({k: case['expect'][k] for k in wrong})[:120]}, got {json.dumps(wrong)[:120]}"}


def aggregate(rows):
    out = {"passed": f"{sum(r['ok'] for r in rows)}/{len(rows)}"}
    for group in ("kept", "new"):
        sub = [r for r in rows if r["group"] == group]
        out[f"{group}_passed"] = f"{sum(r['ok'] for r in sub)}/{len(sub)}"
    return out


def main() -> None:
    cases = json.loads((HERE / "cases.json").read_text())
    rows = [score_case(c) for c in cases]
    for r in rows:
        print("PASS" if r["ok"] else "FAIL", r["id"], r["note"])
    print(json.dumps(aggregate(rows)))


if __name__ == "__main__":
    main()
