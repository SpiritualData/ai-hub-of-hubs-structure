"""Both forms of every migrated prompt on its own real cases, and the choice of form they support (``form_choice``). The hand-written prompts have not changed, so their stored scores are
reused, never asked again. The scores of the last run are kept in ``form_measurements.json``, and ``--rechoose`` applies the choice to them with no model call. ``--record`` writes, for each solution, the ``parameter:form`` rows of its ``knowledge.csv`` and the comparison and digest of its accounting.

Run: PYTHONPATH=.:../evolvable-structure/implementations/python python3 evaluation/context_prompts/form_run.py [--runs 2] [--only <solution id>] [--rechoose] [--record]"""
import csv
import io
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parents[1])]
sys.argv.append("--more") if "--more" not in sys.argv else None      # the keyword suite with its further labelled questions
import real_run as rr  # noqa: E402
from hubofhubs.world.model_plumbing.solution_prompts.form_choice import COMPACT, STANDARD, choose_form, form_rows  # noqa: E402
from hubofhubs.world.model_plumbing.solution_prompts.migrate import FOLDER, estimate_tokens, spec_digest  # noqa: E402
from hubofhubs.world.model_plumbing.solution_prompts.records import own_records  # noqa: E402
from hubofhubs.world.model_plumbing.solution_prompts.render import recorded_fields  # noqa: E402

HUB = HERE.parents[1] / "hubofhubs"
KEPT = HERE / "form_measurements.json"
RETRIEVER, CHECK, APPLYING = HUB / "intelligence/subconscious/context_retriever", HUB / "intelligence/critical_thinking/decision_check", HUB / "intelligence/critical_thinking/esoi_application"
# solution: (its records, stem of its knowledge ids, whether few tokens matter for the call: a retrieval step runs on every turn and judges nothing)
SOLUTIONS = {"write-search-queries-for-a-task": (RETRIEVER, "search-queries", True), "write-keyword-queries-for-a-task": (RETRIEVER, "keyword-queries", True),
             "choose-relevant-candidates-for-a-task": (RETRIEVER, "choose-candidates", True), "describe-what-a-task-touches": (RETRIEVER, "describe-task", True),
             "find-what-records-say-about-a-need": (RETRIEVER, "find-need", True), "judge-a-claim-against-evidence": (CHECK, "judge", False),
             "read-how-sure-a-person-is-from-their-words": (APPLYING, "read-certainty", False)}


def suite(sid, emb):
    """``(units, prompt(unit), score(units of one case, replies) by case id)``: a unit is one model call; the digest's cases have several."""
    if sid == "judge-a-claim-against-evidence":
        from hubofhubs.intelligence.critical_thinking.decision_check.checks import FormedJudge, read_verdicts
        from judge_real_claims.score import score_case
        cases = json.loads((HERE.parent / "judge_real_claims/cases.json").read_text(encoding="utf-8"))

        def prompt(c):
            kept = []
            FormedJudge(form=rr.FORM[0]).judge(c["args"]["task"], c["args"]["claims"], c["args"]["evidence"], lambda p: kept.append(p) or "", c["args"]["standards"])
            return kept[0]
        return cases, prompt, lambda c, reply: float(score_case(lambda kind, args: read_verdicts(reply, len(args["claims"])), c)["ok"])
    if sid == "read-how-sure-a-person-is-from-their-words":
        from read_certainty import real_run as certain
        cases, records = json.loads((HERE.parent / "read_certainty/real_cases.json").read_text(encoding="utf-8")), own_records(APPLYING)
        return cases, lambda c: rr.render(records, sid, {"words": c["words"]}, form=rr.FORM[0]).text, lambda c, reply: float(certain.reading(reply) == c["gold"])
    if sid == "write-search-queries-for-a-task":
        found = rr.search_suite(sid, lambda q: emb.nearest(q, rr.TOP), emb)
    elif sid == "write-keyword-queries-for-a-task":
        found = rr.search_suite(sid, lambda q: rr.bm25_top(q, rr.TOP), emb)
    else:
        found = rr.review_suite(emb) if sid.startswith("choose") else rr.association_suite()
    return found[0], found[2], found[3]


def digest_scores(ask, runs, pool):
    flat, _, prompt, _, _ = rr.digest_suite()
    replies = list(pool.map(lambda job: ask(prompt(job[1])), [(r, c) for r in range(runs) for c in flat]))
    per_case = {}
    for case in rr.CASES["digest"]:
        good = 0
        for r in range(runs):
            cited = set()
            for n, c in enumerate(flat):
                if c["id"] == case["id"]:
                    valid = {i for i, _ in c["window"][1]}
                    rows = (rr.json_of(replies[r * len(flat) + n]) or {}).get("findings") or []
                    cited |= {str(i) for row in rows if isinstance(row, dict) for i in row.get("source_ids") or [] if str(i) in valid}
            good += cited == set(case["expect_cited"])
        per_case[case["id"]] = good / runs
    return {"per_case": per_case, "tokens": sum(estimate_tokens(prompt(c)) for c in flat) / len(rr.CASES["digest"])}


def measured(sid, form, ask, runs, emb, pool):
    rr.FORM[0] = form
    if sid == "find-what-records-say-about-a-need":
        return digest_scores(ask, runs, pool)
    cases, prompt, score = suite(sid, emb)
    prompts = [prompt(c) for c in cases]
    replies = list(pool.map(ask, prompts * runs))
    per_case = {c["id"]: sum(score(c, replies[r * len(cases) + n]) for r in range(runs)) / runs for n, c in enumerate(cases)}
    return {"per_case": per_case, "tokens": sum(map(estimate_tokens, prompts)) / len(prompts)}


def write_rows(path, rows):
    raw = path.read_bytes().decode("utf-8")
    table, end = list(csv.reader(io.StringIO(raw, newline=""))), "\r\n" if "\r\n" in raw else "\n"
    head = table[0]
    for row in rows:
        line = [str(row.get(col, "")) for col in head]
        at = next((n for n, held in enumerate(table) if held and held[0] == row["knowledge_id"]), None)
        table.append(line) if at is None else table.__setitem__(at, line)
    out = io.StringIO(newline="")
    csv.writer(out, lineterminator=end).writerows(table)
    path.write_bytes(out.getvalue().encode("utf-8"))


def main():
    from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
    from datetime import date
    runs = int(sys.argv[sys.argv.index("--runs") + 1]) if "--runs" in sys.argv else 2
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(SOLUTIONS)
    model, again = "claude-haiku", "--rechoose" in sys.argv
    kept = json.loads(KEPT.read_text(encoding="utf-8")) if KEPT.is_file() else {}
    provider = ClaudeCliProvider(claude_path="claude", timeout_seconds=300, environment={k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"})
    ask = lambda prompt: provider.answer([{"role": "user", "content": prompt}], model=model) or ""
    emb = None if again else rr.Embeddings()
    with ThreadPoolExecutor(max_workers=6) as pool:
        for sid in only:
            folder, stem, tokens_matter = SOLUTIONS[sid]
            if not again:
                kept[sid] = {"runs": runs, "model": model, "measured_on": date.today().isoformat(), **{form: measured(sid, form, ask, runs, emb, pool) for form in (STANDARD, COMPACT)}}
                KEPT.write_text(json.dumps(kept, indent=1) + "\n", encoding="utf-8")
            runs, standard, compact = kept[sid]["runs"], kept[sid][STANDARD], kept[sid][COMPACT]
            form = choose_form(standard, compact, tokens_matter)
            fixed = bool(recorded_fields(own_records(folder), sid))      # a solution with its own recorded fields has one prompt whatever the form, so there is no form to choose
            rows = form_rows(sid, standard, compact, tokens_matter, f"{len(standard['per_case'])} cases x {runs} runs", date.today().isoformat(), stem)
            stored = json.loads((FOLDER / f"{sid}.json").read_text(encoding="utf-8"))
            before = {c["case"]: c["old"] for c in stored.get("comparison", {}).get("per_case", [])}
            new = standard if form == STANDARD else compact
            shared = sorted(set(before) & set(new["per_case"]))
            old_mean, new_mean = (round(sum(s[c] for c in shared) / len(shared), 4) if shared else None for s in (before, new["per_case"]))
            print(json.dumps({"solution": sid, "form": form, "old_mean": old_mean, "new_mean_same_cases": new_mean, "why": rows[1]["claim"],
                              "missed": {f: {c: v for c, v in arm["per_case"].items() if v < 1} for f, arm in ((STANDARD, standard), (COMPACT, compact))}}), flush=True)
            if "--record" in sys.argv:
                if not fixed:
                    write_rows(folder / "knowledge.csv", rows)
                if shared:
                    stored["comparison"] = dict(stored["comparison"], cases=len(shared), new_runs=runs, form=form, new_mean=new_mean, old_mean=old_mean, difference=round(new_mean - old_mean, 4),
                                                ok=new_mean >= old_mean, new_tokens_per_case=round(new["tokens"], 1), measured_on=date.today().isoformat(), old_scores="as first measured; the old prompt has not changed",
                                                per_case=[{"case": c, "old": before[c], "new": new["per_case"][c]} for c in shared])
                    stored["comparison"].pop("per_run", None)
                stored["digest"] = spec_digest(own_records(folder), sid)
                (FOLDER / f"{sid}.json").write_text(json.dumps(stored, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
