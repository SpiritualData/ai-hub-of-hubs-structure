"""Build the case set of Find an applicable solution: 30 jobs from the purposes of solutions across the esoi library, the hub and quest-ai-runner (ten of each), plus six jobs
from the docstrings of functions in their code (two of each). Each job is searched as if it were new, against only what existed before it (``snapshots.pool_for``).

The selection rule was fixed before any finder was scored and is never tuned to a result: every solution (or public function with a docstring) of a repository is a candidate
job when its purpose is written (at least forty characters, the shortest that says what a solution is for) and at least twenty solutions existed before it (so that finding is not
trivial); ten solutions and two functions per repository are drawn at random with a fixed seed. The job is the purpose as it stands now, and for a solution job the approach,
problems and ideals as they stand now are kept as the optional fields. quest-ai-runner is only read (``git show``)."""
from __future__ import annotations

import ast
import json
import random
import sys
from pathlib import Path
from typing import Any, Dict, List

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from evaluation.find_applicable_solution import snapshots as sn   # noqa: E402

HERE = Path(__file__).resolve().parent
SEED = "find-applicable-solution-2026-12-17"
SOLUTIONS_PER_REPO, FUNCTIONS_PER_REPO = 10, 2
MIN_PURPOSE, MIN_POOL = 40, 20
CODE = {"esoi": "implementations/python/esoi", "hub": "hubofhubs", "qar": "quest_ai_runner"}


def short(text: str, chars: int = 320) -> str:
    text = " ".join((text or "").split())
    return text if len(text) <= chars else text[:chars].rsplit(" ", 1)[0] + "..."


def has_pool(pool) -> bool:
    """Whether the solutions that existed before the job number at least ``MIN_POOL`` (read from the specifications at those commits, not from the order of first appearances)."""
    return sum(1 for e in sn.index_at([tuple(p) for p in pool]) if e["kind"] == "solution") >= MIN_POOL


def solution_jobs(repo: str, rng: random.Random) -> List[Dict[str, Any]]:
    own = sn.rows_at(repo, "HEAD")
    first = sn.first_appearances(repo)
    order = {i: n for n, i in enumerate(first)}
    support: Dict[str, Dict[str, str]] = {}
    for b in (repo,) + sn.BUILDS_ON[repo]:
        rows = own if b == repo else sn.rows_at(b, "HEAD")
        for table in ("problems", "ideals"):
            for r in rows[table]:
                support[(r.get("problem_id") or r.get("ideal_id")).strip()] = r
    eligible = [r for r in own["solutions"] if r["solution_id"] in first and len((r.get("purpose") or "").strip()) >= MIN_PURPOSE and order[r["solution_id"]] >= MIN_POOL]
    rng.shuffle(eligible)
    jobs: List[Dict[str, Any]] = []
    for row in eligible:
        sha = first[row["solution_id"]]
        pool, date = sn.pool_for(repo, sha)
        if not pool or not pool[0][1] or not has_pool(pool):
            continue
        def listed(column: str, name: str, text: str) -> str:
            found = [support[i.strip()] for i in (row.get(column) or "").split(";") if i.strip() in support]
            return "\n".join(f"{short(r.get('name'), 80)}: {short(r.get(text), 240)}" for r in found)
        jobs.append({"id": f"{repo}:{row['solution_id']}", "kind": "solution", "repo": repo, "source": row["solution_id"], "commit": sha, "date": date, "pool": pool,
                     "purpose": " ".join(row["purpose"].split()), "approach": " ".join((row.get("approach") or "").split()),
                     "problems": listed("problem_ids", "problem", "description"), "ideals": listed("ideal_ids", "ideal", "principle")})
        if len(jobs) == SOLUTIONS_PER_REPO:
            break
    return jobs


def function_jobs(repo: str, rng: random.Random) -> List[Dict[str, Any]]:
    root = sn.REPOS[repo]
    files = [f for f in sn.git(repo, "ls-files", CODE[repo]).splitlines() if f.endswith(".py") and not sn.SKIP.search(f) and "/vendor/" not in f]
    rng.shuffle(files)
    jobs: List[Dict[str, Any]] = []
    for f in files:
        try:
            tree = ast.parse(sn.git(repo, "show", f"HEAD:{f}"))
        except SyntaxError:
            continue
        found = [(n.name, ast.get_docstring(n)) for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_")]
        found = [(name, doc.split("\n\n")[0]) for name, doc in found if doc and len(" ".join(doc.split("\n\n")[0].split())) >= MIN_PURPOSE]
        if not found:
            continue
        name, doc = rng.choice(found)
        shas = sn.git(repo, "log", "--follow", "--reverse", "--format=%H", f"-S def {name}(", "--", f).split()
        if not shas:
            continue
        pool, date = sn.pool_for(repo, shas[0])
        if not pool or not pool[0][1] or not has_pool(pool):
            continue
        jobs.append({"id": f"{repo}:{f}::{name}", "kind": "function", "repo": repo, "source": f"{f}::{name}", "commit": shas[0], "date": date, "pool": pool,
                     "purpose": " ".join(doc.split()), "approach": "", "problems": "", "ideals": ""})
        if len(jobs) == FUNCTIONS_PER_REPO:
            break
    return jobs


FIXTURE = {"repo": "quest", "folder": "tests/fixtures/spec_match", "file": "tests/fixtures/spec_match/cases.json"}


def fixture_jobs() -> List[Dict[str, Any]]:
    """The jobs of a consumer's labelled fixture (Quest's ``spec_match``: 18 labelled visions and 2 searches, each against a library of two specifications, one of them the one the labels
    are about). The label is the consumer's own, made before any finder was scored: ``expect_map`` is whether the labelled specification applies to the text, ``borderline`` whether the
    labeller called it a close call. The jobs are ordered matching and not matching alternately, so a pilot of a few shows both. Nothing is copied from the fixture but the sentences; the
    specifications are read at the commit with ``git show`` when a job runs."""
    repo = FIXTURE["repo"]
    sha = sn.git_fixture_sha(repo, FIXTURE["folder"])
    data = sn.fixture_json(repo, sha, FIXTURE["file"])
    texts = [(c["vision"], c["matchesDevelopmentalMap"], c["borderline"], "vision") for c in data["labelled"]] + [(c["query"], c["topSpec"] == "map", False, "search") for c in data["searches"]]
    yes, no = [t for t in texts if t[1]], [t for t in texts if not t[1]]
    ordered: List[Any] = []
    while yes or no:
        for pool in (yes, no):
            if pool:
                ordered.append(pool.pop(0))
    date = sn.fixture_date(repo, sha)
    return [{"id": f"{repo}-fixture:{n + 1:02d}", "kind": "vision", "repo": repo, "source": f"{FIXTURE['folder']}#{n}", "commit": sha, "date": date, "pool": [], "pool_fixture": {"repo": repo, "commit": sha, "folder": FIXTURE["folder"]},
             "purpose": text, "approach": "", "problems": "", "ideals": "", "expect_map": matches, "borderline": border, "text_kind": kind} for n, (text, matches, border, kind) in enumerate(ordered)]


def main() -> None:
    if "--fixture" in sys.argv:       # replace only the fixture jobs of the existing case set, keeping every other job as it was
        cases = [c for c in json.loads((HERE / "cases.json").read_text()) if c["kind"] != "vision"] + fixture_jobs()
        (HERE / "cases.json").write_text(json.dumps(cases, indent=1) + "\n")
        print(sum(c["kind"] == "vision" for c in cases), "fixture jobs;", len(cases), "jobs in all")
        return
    rng = random.Random(SEED)
    cases: List[Dict[str, Any]] = []
    for repo in sn.REPOS:
        cases += solution_jobs(repo, rng)
    for repo in sn.REPOS:
        cases += function_jobs(repo, rng)
    (HERE / "cases.json").write_text(json.dumps(cases, indent=1) + "\n")
    for c in cases:
        print(c["kind"], c["id"], c["date"][:10], "|", c["purpose"][:90])


if __name__ == "__main__":
    main()
