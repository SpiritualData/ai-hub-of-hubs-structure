"""Run Elicit on its written cases and record the run: one row in ``runs.csv`` (date, hub commit, the elicit module's own digest, the case set, the passes in all and per group).

    PYTHONPATH=.:../evolvable-structure/implementations/python python3 evaluation/elicit/run.py [--record --note "before the change"]

The digest names the code the row describes (a hash of ``elicit.py``), so a row stays true when the file is later changed and a rerun adds a new row beside it."""
import argparse
import csv
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from evaluation.elicit import score  # noqa: E402

ELICIT = ROOT / "hubofhubs" / "intelligence" / "critical_thinking" / "esoi_application" / "elicit.py"
HEADER = ["when", "hub_sha", "code_digest", "case_set", "cases", "passed", "kept_passed", "new_passed", "failed_ids", "note"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--record", action="store_true")
    parser.add_argument("--note", default="")
    parser.add_argument("--module-file", default="", help="score this file as the elicit module instead of the one in the tree (an earlier version, saved with git show)")
    args = parser.parse_args()
    code = Path(args.module_file) if args.module_file else ELICIT
    if args.module_file:
        import importlib.util
        name = "hubofhubs.intelligence.critical_thinking.esoi_application.elicit"
        spec = importlib.util.spec_from_file_location(name, code)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    cases = json.loads((HERE / "cases.json").read_text())
    rows = [score.score_case(c) for c in cases]
    summary = score.aggregate(rows)
    failed = [r["id"] for r in rows if not r["ok"]]
    sha = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    row = [datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), sha, hashlib.sha256(code.read_bytes()).hexdigest()[:12],
           hashlib.sha256(json.dumps(cases, sort_keys=True).encode()).hexdigest()[:12], len(cases), summary["passed"], summary["kept_passed"], summary["new_passed"], ";".join(failed), args.note]
    print(json.dumps(dict(zip(HEADER, row)), indent=1))
    if args.record:
        path = HERE / "runs.csv"
        new = not path.exists()
        with path.open("a", newline="") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            if new:
                writer.writerow(HEADER)
            writer.writerow(row)


if __name__ == "__main__":
    main()
