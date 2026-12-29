"""Run and score the finders of Find an applicable solution on the case set (``cases.json``), recording every call and every run.

For each job the finders are run against the pool of solutions that existed before it. Every candidate any finder returned (and the deepest fused list, so a candidate no finder
returned can still be the best) is labelled by two independent judges of Measure solution applicability, who read the candidates in their own orders and do not see each other's
answers: that is the measure's own Second reading check, and the mean of the two is the label. A finder's score on a job is the rank-weighted likelihood of the candidates it
returned, relative to the best order of the judged candidates (normalised discounted gain), with the weights of D4 of the library's Weighing assumptions: that the first rank matters
more is known and how much more is not, so the first has half the weight and the rest are split the same way again, and the last two share equally; no weight is chosen here. A job
with no candidate judged above 0 scores 1: nothing was missed.

``judgements.jsonl`` keeps every model call (role, prompt, reply, cost, model) and caches by prompt, so a rerun spends nothing on what was asked; ``runs.csv`` keeps one row per finder
per run. The model is the hub's fast tier on the operator's Claude CLI login. Spend is counted from what the CLI reports and the run stops past ``--stop-usd``.

    PYTHONPATH=.:../evolvable-structure/implementations/python python3 evaluation/find_applicable_solution/run.py [--jobs N] [--stop-usd 10] [--regrade TIER]
"""
from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import json
import random
import subprocess
import sys
import threading
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from evaluation.find_applicable_solution import snapshots as sn   # noqa: E402
from hubofhubs.intelligence.critical_thinking.decision_check.checks import run_parallel   # noqa: E402
from hubofhubs.intelligence.subconscious.find_applicable_solution import applicability, fused, judged   # noqa: E402

HERE = Path(__file__).resolve().parent
COUNT = 5                  # Find an applicable solution's own default
DEPTH = 15                 # how deep the plain finder is read to gather candidates for labelling: a spend bound, not a ranking constant
POOLS = (COUNT, DEPTH)     # the pools of the judged finder compared: the candidates it returns, and everything the labelling reads
WIDTH = 4                  # calls in flight at once


def weights(n: int) -> List[float]:
    """D4 applied down the ranks: half for the first, then half of the rest again, the last two sharing equally; they sum to 1."""
    return [1.0] if n <= 1 else [2.0 ** -(i + 1) for i in range(n - 1)] + [2.0 ** -(n - 1)]


def score_job(returned: Sequence[str], label: Dict[str, float], count: int = COUNT) -> float:
    """The rank-weighted likelihood of what was returned over the best order of what was judged (1 when nothing judged is above 0)."""
    w = weights(count)
    got = sum(w[i] * label.get(c, 0.0) for i, c in enumerate(returned[:count]))
    best = sum(w[i] * v for i, v in enumerate(sorted(label.values(), reverse=True)[:count]))
    return 1.0 if best <= 0 else got / best


class Spend:
    """The model calls of the run: cost the CLI reports, tokens, calls, and a stop past the limit."""

    def __init__(self, stop_usd: float) -> None:
        self.cost = self.tokens_in = self.tokens_out = self.calls = 0
        self.stop_usd = stop_usd
        self.lock = threading.Lock()

    def add(self, cost: float, tin: int, tout: int) -> None:
        with self.lock:
            self.cost += cost
            self.tokens_in += tin
            self.tokens_out += tout
            self.calls += 1
            if self.cost > self.stop_usd:
                raise SystemExit(f"stopped: spend {self.cost:.2f} USD passed the limit {self.stop_usd}")


class Calls:
    """Every model call, cached by role and prompt; the cache file is the record."""

    def __init__(self, spend: Spend, path: Path = HERE / "judgements.jsonl") -> None:
        self.spend, self.path, self.lock = spend, path, threading.Lock()
        self.cache: Dict[str, Dict[str, Any]] = {}
        self.model = ""
        if path.exists():
            for line in path.read_text().splitlines():
                rec = json.loads(line)
                self.cache[rec["key"]] = rec
                self.model = self.model or rec.get("model", "")
        self.base: Optional[Callable[[str], str]] = None
        self.seen = threading.local()

    def ask_for(self, role: str, job: str) -> Callable[[str], str]:
        def ask(prompt: str) -> str:
            key = hashlib.sha256(f"{role}\n{prompt}".encode("utf-8")).hexdigest()[:20]
            if key in self.cache:
                return self.cache[key]["reply"]
            with self.lock:
                if self.base is None:
                    from hubofhubs.intelligence.subconscious.focus_context.judge import fast_ask
                    self.base = fast_ask(on_usage=lambda c, i, o: setattr(self.seen, "usage", (c, i, o)))
                    self.model = getattr(self.base, "model", "")
            self.seen.usage = (0.0, 0, 0)
            reply = self.base(prompt)
            cost, tin, tout = self.seen.usage
            rec = {"key": key, "role": role, "job": job, "model": self.model, "cost_usd": cost, "tokens_in": tin, "tokens_out": tout, "prompt": prompt, "reply": reply}
            with self.lock:
                self.cache[key] = rec
                with self.path.open("a") as f:
                    f.write(json.dumps(rec) + "\n")
            self.spend.add(cost, tin, tout)
            return reply
        return ask


def pool_entries(case: Dict[str, Any]) -> List[Dict[str, Any]]:
    if case.get("pool_fixture"):       # a consumer's labelled fixture: its specifications are the library the job is searched in
        f = case["pool_fixture"]
        return sn.library_from_fixture(f["repo"], f["commit"], f["folder"])
    return sn.index_at([tuple(p) for p in case["pool"]])


def label_all(case: Dict[str, Any], entries: Sequence[Dict[str, Any]], ids: Sequence[str], calls: Calls) -> Dict[str, Dict[str, Any]]:
    """The two independent judges' judgements of the candidates ``ids`` for the job, as ``{id: {A: .., B: .., label: mean}}``."""
    by_id = {e["id"]: e for e in entries}
    candidates = [by_id[i] for i in ids]
    asks = [calls.ask_for("A", case["id"]), calls.ask_for("B", case["id"])]
    results = applicability.measure(asks, case["id"], case["purpose"], candidates, by_id, case["approach"], case["problems"], case["ideals"], width=2)
    out: Dict[str, Dict[str, Any]] = {}
    for i in ids:
        rec: Dict[str, Any] = {}
        for role, r in zip("AB", results):
            if i in r and "likelihood" in r[i]:
                rec[role] = r[i]
        both = [rec[r]["likelihood"] for r in "AB" if r in rec]
        rec["label"] = sum(both) / len(both) if both else None
        out[i] = rec
    return out


def arms(calls: Calls, case: Dict[str, Any]) -> List[Tuple[str, str, Callable[[List[Dict[str, Any]], str], List[Dict[str, Any]]]]]:
    """``(finder name, parameters, run)`` where ``run(entries, mode)`` returns the candidates; the modes are ``purpose`` and ``all`` (approach, problems and ideals too)."""
    def given(mode: str) -> Dict[str, str]:
        return {} if mode == "purpose" else {"approach": case["approach"], "problems": case["problems"], "ideals": case["ideals"]}

    def plain(entries, mode):
        return fused.find(entries, case["purpose"], count=COUNT, **given(mode))

    def model(pool):
        def run(entries, mode):
            return judged.find(calls.ask_for("F", f"{case['id']}|{mode}|pool{pool}"), entries, case["purpose"], count=COUNT, pool=pool, job_id=f"{case['id']}|F|{mode}|{pool}", **given(mode))
        return run
    return [("fused_similarity", "", plain)] + [("judged_top_fused", f"pool={p}", model(p)) for p in POOLS]


def run_case(case: Dict[str, Any], calls: Calls) -> Dict[str, Any]:
    entries = [e for e in pool_entries(case)]
    solutions = [e for e in entries if e.get("kind") == "solution"]
    found: Dict[str, List[str]] = {}
    likelihood: Dict[str, Dict[str, float]] = {}
    notes: List[str] = []
    for name, params, run in arms(calls, case):
        for mode in (("purpose", "all") if case["kind"] == "solution" else ("purpose",)):
            key = f"{name}|{params}|{mode}"
            try:
                got = run(solutions, mode)
                found[key] = [c["id"] for c in got]
                likelihood[key] = {c["id"]: c.get("likelihood", 0.0) for c in got}
            except RuntimeError as error:
                found[key] = []
                notes.append(f"{key}: {error}")
    deep = [c["id"] for c in fused.find(solutions, case["purpose"], count=DEPTH)]
    union = list(dict.fromkeys(deep + [i for ids in found.values() for i in ids]))
    labels = label_all(case, solutions, union, calls) if union else {}
    return {"id": case["id"], "pool_size": len(solutions), "found": found, "deep": deep, "labels": labels, "likelihood": likelihood, "notes": notes}


def agreement(done: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    """Second reading of the two judges over every labelled pair: exact agreement, within one level, agreement on the pass bar, and the weighted kappa with its interval."""
    from esoi.optimization.leaderboard.second_reading.agreement import bootstrap_interval, weighted_kappa

    class Scale:
        levels = [(v, m) for v, m in applicability.MEANINGS]
    pairs = [(rec["A"]["likelihood"], rec["B"]["likelihood"]) for d in done for rec in d["labels"].values() if "A" in rec and "B" in rec]
    total = sum(len(d["labels"]) for d in done)
    if not pairs:
        return {"pairs": 0, "labelled": total}
    step = {v: n for n, v in enumerate(applicability.LEVELS)}
    exact = sum(a == b for a, b in pairs) / len(pairs)
    within = sum(abs(step[a] - step[b]) <= 1 for a, b in pairs) / len(pairs)
    bar = sum((a >= applicability.PASS_BAR) == (b >= applicability.PASS_BAR) for a, b in pairs) / len(pairs)
    ranked = [(float(step[a]), float(step[b])) for a, b in pairs]
    ordinal = type("S", (), {"levels": [(float(n), "") for n in range(len(applicability.LEVELS))]})
    return {"pairs": len(pairs), "labelled": total, "unjudged_by_either": total - len(pairs), "exact": round(exact, 3), "within_one_level": round(within, 3),
            "pass_bar_agreement": round(bar, 3), "kappa": weighted_kappa(ranked, ordinal), "kappa_range": bootstrap_interval(ranked, ordinal)}


def fixture_check(done: Sequence[Dict[str, Any]], cases: Sequence[Dict[str, Any]], key: str) -> Dict[str, Any]:
    """A consumer's own labels against a finder, over the fixture jobs it ran: for the labelled specification (the first of the library), does the finder say it applies when the label says it
    does and not when the label says it does not? A finder that only orders (the plain one) says the labelled specification applies when it ranks it first; the model-assisted one when its
    own likelihood is at the pass bar. ``judges`` is the same question put to the two labelling judges (their mean at the pass bar), the check that the hub's judges agree with the consumer's labels."""
    by_case = {c["id"]: c for c in cases if c.get("pool_fixture")}
    rows = []
    for d in done:
        case = by_case.get(d["id"])
        if case is None or key not in d["found"]:
            continue
        target = [e for e in pool_entries(case) if e["kind"] == "solution"][0]["id"]      # the labelled specification is the first of the library
        ranked, likely = d["found"][key], d["likelihood"].get(key, {})
        says = (ranked[:1] == [target]) if "judged" not in key else (likely.get(target, 0.0) >= applicability.PASS_BAR)
        judged = (d["labels"].get(target, {}).get("label") or 0.0) >= applicability.PASS_BAR
        rows.append({"expect": bool(case["expect_map"]), "borderline": bool(case["borderline"]), "says": says, "judges": judged})
    count = lambda pick, sub=rows: sum(1 for r in sub if pick(r))
    firm = [r for r in rows if not r["borderline"]]
    return {"jobs": len(rows), "agree": count(lambda r: r["says"] == r["expect"]), "agree_firm": count(lambda r: r["says"] == r["expect"], firm), "firm_jobs": len(firm),
            "matching_found": count(lambda r: r["expect"] and r["says"]), "matching": count(lambda r: r["expect"]), "not_matching_wrongly_said": count(lambda r: not r["expect"] and r["says"]), "not_matching": count(lambda r: not r["expect"]),
            "judges_agree_with_label": count(lambda r: r["judges"] == r["expect"])}


def sha(repo: str) -> str:
    return subprocess.run(["git", "-C", str(sn.REPOS[repo]), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()


def graded(done: Sequence[Dict[str, Any]], labels: Dict[str, Dict[str, float]], key: str) -> List[float]:
    """The score of the finder ``key`` on each job of ``done`` against ``labels`` (``{job: {candidate: likelihood}}``), for the jobs ``labels`` holds."""
    return [score_job(d["found"].get(key, []), labels[d["id"]]) for d in done if d["id"] in labels and key in d["found"]]


def paired(a: Sequence[float], b: Sequence[float], draws: int = 10000) -> Dict[str, Any]:
    """The mean of ``a - b`` over the same jobs with its 95 percent bootstrap interval (fixed seed) and the jobs each side wins."""
    diff = [x - y for x, y in zip(a, b)]
    rng = random.Random(0)
    means = sorted(sum(rng.choice(diff) for _ in diff) / len(diff) for _ in range(draws))
    return {"jobs": len(diff), "difference": round(sum(diff) / len(diff), 4), "interval": [round(means[int(draws * 0.025)], 4), round(means[int(draws * 0.975)], 4)],
            "wins": sum(x > 1e-9 for x in diff), "losses": sum(x < -1e-9 for x in diff)}


def regrade(tier: str, jobs: int, stop_usd: float) -> Dict[str, Any]:
    """A second grader for the last full run: the first judge's stored prompts (the same candidates, in the same order) are asked of the model of ``tier``, which took no part in
    finding, and the finders of that run are scored against its labels. The finders are not run again. Written to ``summary_regrade.json``."""
    from hubofhubs.intelligence.subconscious.focus_context.judge import fast_ask
    done = json.loads((HERE / "summary.json").read_text())["per_job"]
    done = done[:jobs] if jobs else done
    records = [json.loads(line) for line in (HERE / "judgements.jsonl").read_text().splitlines()]
    spend = Spend(stop_usd)
    calls = Calls(spend)
    calls.base = fast_ask(tier, on_usage=lambda c, i, o: setattr(calls.seen, "usage", (c, i, o)))
    calls.model = getattr(calls.base, "model", "")

    def one(d: Dict[str, Any]) -> Tuple[str, Dict[str, float]]:
        candidates = [{"id": i} for i in d["labels"]]
        used = {i: rec["A"]["likelihood"] for i, rec in d["labels"].items() if "A" in rec}
        for rec in records:      # the prompt whose stored reply gave the labels of the run
            if rec["role"] == "A" and rec["job"] == d["id"]:
                read = applicability.read_reply(rec["reply"], candidates)
                if used and {i: r["likelihood"] for i, r in read.items()} == used:
                    got = applicability.read_reply(calls.ask_for("C", d["id"])(rec["prompt"]), candidates)
                    return d["id"], {i: r["likelihood"] for i, r in got.items()}
        return d["id"], {}

    labels = {i: lab for i, lab in run_parallel([(lambda d=d: one(d)) for d in done], WIDTH) if lab}
    keys = sorted({k for d in done for k in d["found"]})
    plain = "fused_similarity||purpose"
    both = [(labels[d["id"]].get(i), rec["A"]["likelihood"]) for d in done if d["id"] in labels for i, rec in d["labels"].items() if "A" in rec]
    both = [(c, a) for c, a in both if c is not None]
    out = {"tier": tier, "model": calls.model, "jobs": len(labels), "calls_this_run": spend.calls, "cost_usd_this_run": round(spend.cost, 4),
           "agreement_with_first_judge_on_pass_bar": round(sum((c >= applicability.PASS_BAR) == (a >= applicability.PASS_BAR) for c, a in both) / len(both), 3),
           "scores": {k: round(sum(graded(done, labels, k)) / len(graded(done, labels, k)), 4) for k in keys if graded(done, labels, k)},
           "against_plain": {k: paired(graded(done, labels, k), graded(done, labels, plain)) for k in keys if k.endswith("|purpose") and k != plain},
           "jobs_with_applicable": sum(any(v >= applicability.PASS_BAR for v in lab.values()) for lab in labels.values()), "labels": labels}
    (HERE / "summary_regrade.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--regrade", default="", help="grade the last full run again with the model of this tier (no finder is run); --jobs N takes its first N jobs")
    parser.add_argument("--jobs", type=int, default=0, help="run only the first N jobs of each kind (a pilot)")
    parser.add_argument("--kind", default="", help="run only the jobs of this kind (solution, function or vision, the consumer fixture); the summary is then written to summary_<kind>.json")
    parser.add_argument("--stop-usd", type=float, default=10.0)
    parser.add_argument("--note", default="")
    args = parser.parse_args()
    if args.regrade:
        print(json.dumps({k: v for k, v in regrade(args.regrade, args.jobs, args.stop_usd).items() if k != "labels"}, indent=1))
        return
    cases = json.loads((HERE / "cases.json").read_text())
    if args.kind:
        cases = [c for c in cases if c["kind"] == args.kind]
        cases = cases[:args.jobs] if args.jobs else cases
    elif args.jobs:
        cases = [c for kind in ("solution", "function") for c in [c for c in cases if c["kind"] == kind][:args.jobs]]
    case_hash = hashlib.sha256(json.dumps(cases, sort_keys=True).encode()).hexdigest()[:12]
    spend = Spend(args.stop_usd)
    calls = Calls(spend)
    done = run_parallel([(lambda c=c: run_case(c, calls)) for c in cases], WIDTH)
    # score every arm
    keys = sorted({k for d in done for k in d["found"]})
    rows = []
    for key in keys:
        per = {d["id"]: score_job(d["found"].get(key, []), {i: r["label"] for i, r in d["labels"].items() if r["label"] is not None}) for d in done if key in d["found"]}
        kinds = {c["id"]: c["kind"] for c in cases}
        mean = lambda xs: round(sum(xs) / len(xs), 4) if xs else None
        has = [d for d in done if key in d["found"] and any((r["label"] or 0) >= applicability.PASS_BAR for r in d["labels"].values())]
        hit = lambda d: any((d["labels"].get(i, {}).get("label") or 0) >= applicability.PASS_BAR for i in d["found"][key])
        raw = [sum(w * (d["labels"].get(i, {}).get("label") or 0.0) for w, i in zip(weights(COUNT), d["found"][key])) for d in done if key in d["found"]]
        rows.append({"finder": key, "jobs": len(per), "score": mean(list(per.values())), "raw": mean(raw), "jobs_with_applicable": len(has), "found_applicable": mean([1.0 if hit(d) else 0.0 for d in has]),
                     "solution_jobs": mean([v for i, v in per.items() if kinds[i] == "solution"]), "function_jobs": mean([v for i, v in per.items() if kinds[i] == "function"]),
                     "top1_applicable": mean([1.0 if (d["labels"].get((d["found"].get(key) or [None])[0], {}).get("label") or 0) >= applicability.PASS_BAR else 0.0 for d in done if key in d["found"]])})
    checks = {key: fixture_check(done, cases, key) for key in keys} if any(c.get("pool_fixture") for c in cases) else {}
    second = agreement(done)
    when = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    (HERE / (f"summary_{args.kind}.json" if args.kind else "summary.json")).write_text(json.dumps({"when": when, "case_set": case_hash, "jobs": len(cases), "agreement": second, "arms": rows, "fixture_labels": checks, "model": calls.model,
                                                    "spend_usd_this_run": round(spend.cost, 4), "calls_this_run": spend.calls,
                                                    "per_job": done}, indent=1) + "\n")
    header = ["when", "hub_sha", "esoi_sha", "case_set", "finder", "jobs", "score", "solution_jobs", "function_jobs", "top1_applicable", "judge_kappa", "judge_pass_bar_agreement", "model",
              "run_spend_usd", "run_calls", "note", "raw_weighted_likelihood", "jobs_with_applicable", "found_applicable"]
    old = list(csv.reader((HERE / "runs.csv").open())) if (HERE / "runs.csv").exists() else []
    with (HERE / "runs.csv").open("w", newline="") as f:      # earlier rows are kept as they were, padded for columns added since
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(r + [""] * (len(header) - len(r)) for r in old[1:])
        for r in rows:
            w.writerow([when, sha("hub"), sha("esoi"), case_hash, r["finder"], r["jobs"], r["score"], r["solution_jobs"], r["function_jobs"], r["top1_applicable"], second.get("kappa"),
                        second.get("pass_bar_agreement"), calls.model, round(spend.cost, 4), spend.calls, (args.note + " " + json.dumps(checks.get(r["finder"], ""), separators=(",", ":"))).strip() if checks else args.note, r["raw"], r["jobs_with_applicable"], r["found_applicable"]])
    print(json.dumps({"agreement": second, "arms": rows, "fixture_labels": checks, "spend_usd": round(spend.cost, 4), "calls": spend.calls}, indent=1))


if __name__ == "__main__":
    main()
