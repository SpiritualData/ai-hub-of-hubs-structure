"""Run the cases of Judge whether context is sufficient and record the run in ``runs.csv`` (date, hub commit, digest of the arm, case set, passes).

    PYTHONPATH=.:../evolvable-structure/implementations/python python3 evaluation/context_sufficiency/run.py [--record --note "..."]"""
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
from evaluation.context_sufficiency import score  # noqa: E402

ARM = ROOT / "hubofhubs" / "intelligence" / "critical_thinking" / "context_sufficiency" / "judge.py"
HEADER = ["when", "hub_sha", "code_digest", "case_set", "cases", "passed", "failed_ids", "note"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--record", action="store_true")
    parser.add_argument("--note", default="")
    args = parser.parse_args()
    cases = json.loads((HERE / "cases.json").read_text())
    rows = [score.score_case(c) for c in cases]
    for r in rows:
        print("PASS" if r["ok"] else "FAIL", r["id"], r["note"])
    sha = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    row = [datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), sha, hashlib.sha256(ARM.read_bytes()).hexdigest()[:12],
           hashlib.sha256(json.dumps(cases, sort_keys=True).encode()).hexdigest()[:12], len(cases), f"{sum(r['ok'] for r in rows)}/{len(rows)}", ";".join(r["id"] for r in rows if not r["ok"]), args.note]
    print(json.dumps(dict(zip(HEADER, row))))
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
