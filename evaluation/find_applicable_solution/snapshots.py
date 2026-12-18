"""The specifications of a repository as they were at a commit, read from git (nothing is checked out, so the quest-ai-runner repository is only read), and when each
solution first appeared. A job is searched as if it were new, against only the solutions that existed before it: the pool of a job is the solutions of its own repository at the
parent of the commit that added it, with the solutions of the repositories it builds on as they stood at that moment."""
from __future__ import annotations

import csv
import io
import re
import subprocess
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

LAUNCH = Path(__file__).resolve().parents[3]
REPOS = {"esoi": LAUNCH / "evolvable-structure", "hub": LAUNCH / "ai-hub-of-hubs-structure", "qar": LAUNCH / "quest-ai-runner"}
BUILDS_ON = {"esoi": (), "hub": ("esoi",), "qar": ("esoi", "hub")}
NAMES = ("intent.csv", "problems.csv", "ideals.csv", "solutions.csv", "implementations.csv", "metrics.csv")
SKIP = re.compile(r"(^|/)(tracker|evaluation|tests?|docs|examples|scratch|build|node_modules|archive[^/]*|backup[^/]*)(/|$)")
SLUG = re.compile(r"^[a-z][a-z0-9-]+$")
csv.field_size_limit(10 ** 8)


def git(repo: str, *args: str, check: bool = True) -> str:
    done = subprocess.run(["git", "-C", str(REPOS[repo]), *args], capture_output=True, text=True, errors="replace")
    if check and done.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed in {repo}: {done.stderr[:200]}")
    return done.stdout


def before(repo: str, date: str) -> str:
    """The last commit of ``repo`` made before ``date`` (an ISO time), on its checked out branch."""
    return git(repo, "rev-list", "-n1", f"--before={date}", "HEAD").strip()


def commit_date(repo: str, sha: str) -> str:
    return git(repo, "show", "-s", "--format=%cI", sha).strip()


def rows_at(repo: str, sha: str) -> Dict[str, List[Dict[str, str]]]:
    """Every specification row of the repository at ``sha``, by table name; rows of one id are merged, keeping the one with more filled cells."""
    names = git(repo, "ls-tree", "-r", "--name-only", sha).splitlines()
    wanted = [n for n in names if Path(n).name in NAMES and not SKIP.search(n)]
    tables: Dict[str, Dict[str, Dict[str, str]]] = {n[:-4]: {} for n in NAMES}
    key = {"intent": "intent_id", "problems": "problem_id", "ideals": "ideal_id", "solutions": "solution_id", "implementations": "implementation_id", "metrics": "metric_id"}
    for name in wanted:
        text = git(repo, "show", f"{sha}:{name}", check=False)
        table = Path(name).stem
        for row in csv.DictReader(io.StringIO(text)):
            row = {k: (v if isinstance(v, str) else "") for k, v in row.items() if k is not None}   # a short or long line of an old file
            ident = (row.get(key[table]) or "").strip()
            if not ident:
                continue
            old = tables[table].get(ident)
            if old is None or sum(1 for v in row.values() if v) > sum(1 for v in old.values() if v):
                tables[table][ident] = row
    return {("intents" if t == "intent" else t): list(v.values()) for t, v in tables.items()}


def index_at(repos: Sequence[Tuple[str, str]]) -> List[Dict[str, Any]]:
    """The entries of the specification index for the given ``(repo, sha)`` pairs together; each entry is tagged with its ``library`` (the repository)."""
    from esoi.understanding.spec_search import spec_index
    tables: Dict[str, List[Dict[str, str]]] = {}
    owner: Dict[str, str] = {}
    for repo, sha in repos:
        for table, rows in rows_at(repo, sha).items():
            for row in rows:
                for column in ("intent_id", "problem_id", "ideal_id", "solution_id", "implementation_id", "metric_id"):
                    if row.get(column):
                        owner.setdefault(row[column].strip(), repo)
            tables.setdefault(table, []).extend(rows)
    index = spec_index.build_from_rows(tables)
    entries = index["entries"]
    seen = set()
    out = []
    for e in entries:
        if e["id"] in seen:
            continue
        seen.add(e["id"])
        out.append(dict(e, library=owner.get(e["id"], "")))
    return out


@lru_cache(maxsize=None)
def first_appearances(repo: str) -> Dict[str, str]:
    """``{solution id: sha of the commit that first added a row of it to any solutions.csv}``, from the history of the repository."""
    log = git(repo, "log", "--reverse", "--format=COMMIT:%H", "-p", "-U0", "--", "*solutions.csv")
    found: Dict[str, str] = {}
    sha = ""
    for line in log.splitlines():
        if line.startswith("COMMIT:"):
            sha = line[7:]
        elif line.startswith("+") and not line.startswith("+++"):
            ident = line[1:].split(",", 1)[0].strip().strip('"')
            if SLUG.match(ident) and ident not in found:
                found[ident] = sha
    return found


def pool_for(repo: str, sha: str) -> Tuple[List[Tuple[str, str]], str]:
    """The ``(repo, sha)`` pairs a job added by ``sha`` is searched against (its repository at the parent commit, and what it builds on at that moment) and the commit's date."""
    date = commit_date(repo, sha)
    parent = git(repo, "rev-parse", f"{sha}^", check=False).strip()
    pairs = [(repo, parent)] if parent else []
    pairs += [(b, before(b, date)) for b in BUILDS_ON[repo]]
    return [p for p in pairs if p[1]], date
