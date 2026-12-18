"""Write the spot-check sample for Joshua: ten judged job and candidate pairs, with the job, the candidate as the judges read it, and both judges' levels and reasons.

The pairs are drawn from ``summary.json`` with a fixed seed and a stated rule, so that a reader sees clear fits, clear misfits and the cases the two judges split on: three the
judges agreed apply (both at 0.75 or more), two they agreed only partly apply (the mean from 0.25 up to 0.75), two they agreed do not apply (both 0), and three they split on (two
levels or more apart), filled from the other groups when a group is short. The judge prompt is printed once, in full, with its levels."""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from evaluation.find_applicable_solution import snapshots as sn   # noqa: E402
from hubofhubs.intelligence.subconscious.find_applicable_solution import applicability   # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "applicability_sample.md"
SEED = "applicability-sample-2026-12-17"


def main() -> None:
    summary = json.loads((HERE / "summary.json").read_text())
    cases = {c["id"]: c for c in json.loads((HERE / "cases.json").read_text())}
    pairs = [(d["id"], i, r) for d in summary["per_job"] for i, r in d["labels"].items() if "A" in r and "B" in r]
    a = lambda p: p[2]["A"]["likelihood"]
    b = lambda p: p[2]["B"]["likelihood"]
    groups = {"agreed apply": [p for p in pairs if min(a(p), b(p)) >= 0.75], "agreed partly": [p for p in pairs if abs(a(p) - b(p)) <= 0.25 and 0.25 <= (a(p) + b(p)) / 2 < 0.75],
              "agreed not": [p for p in pairs if a(p) == 0 and b(p) == 0], "split": [p for p in pairs if abs(a(p) - b(p)) >= 0.5]}
    want = {"agreed apply": 3, "agreed partly": 2, "agreed not": 2, "split": 3}
    rng = random.Random(SEED)
    chosen, used = [], set()
    for name, n in want.items():
        pool = [p for p in groups[name] if (p[0], p[1]) not in used]
        rng.shuffle(pool)
        for p in pool[:n]:
            chosen.append((name, p)); used.add((p[0], p[1]))
    rest = [p for p in pairs if (p[0], p[1]) not in used]
    rng.shuffle(rest)
    for p in rest[:10 - len(chosen)]:
        chosen.append(("other", p)); used.add((p[0], p[1]))
    lines = ["# Applicability judgements: ten pairs to spot-check", "",
             f"Drawn from the case set of Find an applicable solution ({summary['jobs']} jobs, case set `{summary['case_set']}`), judged by two independent judges of Measure solution applicability "
             f"(model `{summary['model']}`, each reading the candidates in its own order and not seeing the other's answers). The levels are 0 (no), 0.25 (slightly), 0.5 (partly), 0.75 (sound), 1 (full). "
             "Rule for the ten: three the judges agreed apply, two they agreed apply partly, two they agreed do not apply, three they split on, drawn at random with a fixed seed. "
             "Tell me which judgements you would change and why; that goes into the judge's knowledge and is the confirmation tier of the measure.", "",
             "Every call, with its full prompt and reply, is in `evaluation/find_applicable_solution/judgements.jsonl` in the hub repository; the jobs are in `cases.json` beside it, and the judge's prompt is `PROMPT` in `hubofhubs/intelligence/subconscious/find_applicable_solution/applicability.py`.", ""]
    for n, (group, (job, cid, rec)) in enumerate(chosen, 1):
        case = cases[job]
        pool = {e["id"]: e for e in sn.index_at([tuple(p) for p in case["pool"]])}
        cand = pool[cid]
        lines += [f"## {n}. {group}: {case['source']} ({case['repo']}, {case['kind']})", "", f"**Job (purpose):** {case['purpose']}", ""]
        if case["approach"]:
            lines += [f"**Job approach, problems and ideals given to the judges:** {case['approach']} | problems: {case['problems'].replace(chr(10), ' / ')[:400]} | ideals: {case['ideals'].replace(chr(10), ' / ')[:400]}", ""]
        lines += ["**Candidate as the judges read it:**", "", "```", applicability.candidate_block(cand, pool), "```", ""]
        for role in "AB":
            r = rec[role]
            lines.append(f"- **Judge {role}: {r['likelihood']}.** {r['reason']}" + (f" Adapting parameter: `{r['adapting_parameter']}`." if r["adapting_parameter"] else ""))
        lines.append("")
    lines += ["## The judge prompt", "", "```", applicability.PROMPT.replace("{levels}", "\n".join(f"  {v}: {m}" for v, m in applicability.MEANINGS)), "```", ""]
    OUT.write_text("\n".join(lines))
    print(len(chosen), "pairs written to", OUT)


if __name__ == "__main__":
    main()
