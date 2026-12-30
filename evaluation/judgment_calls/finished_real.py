"""The finished-work judgment on a real cheap model: ``--ask`` is a command that reads one prompt on stdin and prints the reply (the model is the caller's choice)."""
import argparse
import json
import shlex
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from hubofhubs.consciousness.judgment_calls.finished_output import judge_finished
from hubofhubs.consciousness.judgment_calls.judgment import SeverityPolicy


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ask", required=True)
    parser.add_argument("--only", default="", help="comma-separated case ids")
    parser.add_argument("--repeats", type=int, default=1)
    args = parser.parse_args()
    cases = json.loads(Path(__file__).with_name("finished_cases.json").read_text())
    only = {i for i in args.only.split(",") if i}
    cases = [c for c in cases if not only or c["id"] in only] * args.repeats
    with tempfile.TemporaryDirectory() as empty:
        def ask(prompt: str) -> str:
            return subprocess.run(shlex.split(args.ask), input=prompt, capture_output=True, text=True, timeout=120, cwd=empty, check=True).stdout

        def one(case):
            got = judge_finished(case, {"ask": ask}, SeverityPolicy().decide)
            return case["id"], case["want"], ("person" if got["person_needed"] else "done"), got.get("outcome", "")

        with ThreadPoolExecutor(max_workers=4) as pool:
            rows = list(pool.map(one, cases))
    for row in rows:
        if row[1] != row[2]:
            print("FAIL", *row)
    print(f"{sum(w == g for _, w, g, _ in rows)} of {len(rows)} right; outcomes unjudged: {sum(o == 'unjudged' for *_, o in rows)}")


if __name__ == "__main__":
    main()
