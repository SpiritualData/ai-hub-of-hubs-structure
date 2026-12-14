"""Scores a Simulated People arm on its spread alone: offline, a scripted reply stands in for the model so ``cast`` can run with no
network call, and every check below reads only what code decided (ids, traits, the simulated marking), never the written text, so the
scripted reply teaches nothing about whether a real model writes a believable person. A case passes when the cast covers every stated
value the count allows, no two people share a cell while one remains unused, cells beyond the grid repeat no more unevenly than one
apart, the same seed gives the same cast, every person carries a distinct id, and every person is marked ``simulated`` with the role it
was cast for. Staying in character and agreeing with real people need a real model run (tiers one and thirty of the metric), not this
stage. The one number is the share of cases passed; ``details`` carries the share per kind. No model call, no network."""
from collections import Counter

SCRIPTED_REPLY = (
    '{"name": "Robin", "background": "A fictional person made up for this test, with no claim to be real.", '
    '"intent": "to get through the task asked of them.", "deciding": "weighs the few options in front of them and picks the one that fits their own situation."}'
)


def adapt(implementation, meter):
    def run(kind, args):
        arm = implementation(plumbing=None, ask=lambda prompt: SCRIPTED_REPLY)
        first = arm.cast(args["role"], args["population"], args["count"], (), args["seed"])
        again = arm.cast(args["role"], args["population"], args["count"], (), args["seed"])
        return {"first": first, "again": again}
    return run


def cells_of(differences):
    total = 1
    for values in differences.values():
        total *= len(values)
    return total


def score_case(fn, case):
    got = fn(case["kind"], case["args"])
    first, again = got["first"], got["again"]
    args = case["args"]
    differences, count, role = args["population"]["differences"], args["count"], args["role"]
    reasons = []

    if [p.get("traits") for p in first] != [p.get("traits") for p in again]:
        reasons.append("the same seed did not give the same cast")
    if not all(p.get("simulated") is True and p.get("character") is True and p.get("role") == role for p in first):
        reasons.append("a person was not marked simulated with the role it was cast for")
    ids = [p.get("representative") for p in first]
    if len(set(ids)) != len(ids):
        reasons.append("two people shared an id")

    cells = cells_of(differences)
    seen = [tuple(sorted((p.get("traits") or {}).items())) for p in first]
    distinct_used = len(set(seen[:min(count, cells)]))
    if distinct_used != min(count, cells):
        reasons.append("two people shared a cell while one remained unused")

    if count >= cells:
        for name, values in differences.items():
            covered = {str(v) for p in first for k, v in (p.get("traits") or {}).items() if k == name}
            missing = set(map(str, values)) - covered
            if missing:
                reasons.append(f"{name} did not cover {sorted(missing)} though the count allowed it")
    if count > cells:
        tally = Counter(seen)
        if tally and max(tally.values()) - min(tally.values()) > 1:
            reasons.append("cells beyond the grid did not repeat evenly")

    ok = not reasons
    return {"ok": ok, "kind": case["kind"], "note": "; ".join(reasons)}


def aggregate(rows):
    return {f"{kind}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == kind)}/{sum(r['kind'] == kind for r in rows)}" for kind in sorted({r["kind"] for r in rows})}
