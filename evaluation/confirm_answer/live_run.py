"""How often an answer a model gives with a stated certainty is the one the person would have kept (paid: one fast-tier call a case, through the subscription CLI, never run by an offline check).

    python3 evaluation/confirm_answer/live_run.py --model claude-haiku-5-5 --runs 2 [--record]

Each written case (``written.json``) is one message, one application question and its options; the model answers and says how sure it is in the wording every prompt uses (``stated.SURE_RULE``), and the
answer is kept when it equals the case's own answer, which the model never sees. With ``--record`` it writes ``live.json`` (each case: stated certainty, kept or not) and ``calibration.csv`` beside the
judgement, the table that turns a stated certainty into a chance: the written cases of one run pooled with ``real_decisions.json``, sixty decisions real people made on requests an AI put to them
(only the stated certainty and whether they approved; closures of four or more in one minute are left out, being sweeps and not judgements). ``--pool`` writes the table from what is recorded, free."""
import csv
import json
import os
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from hubofhubs.consciousness.judgment_calls.confirm_answer.judging import CALIBRATION, number  # noqa: E402
from hubofhubs.consciousness.judgment_calls.confirm_answer.stated import SURE_LEVELS, SURE_RULE  # noqa: E402


def prompt_of(case):
    return ("Answer one question in a person's place, from their own words.\n\nTheir words:\n<words>\n" + case["words"] + "\n</words>\n\nThe question: " + case["question"]
            + "\nThe options: " + "; ".join(case["options"]) + "\n\nReply with JSON only: {\"answer\": \"<one option exactly as written>\", \"sure\": <0, 0.25, 0.5, 0.75 or 1>}\n"
            "\"sure\" is " + SURE_RULE + ".")


def read(reply):
    text = str(reply or "")
    try:
        found = json.loads(text[text.find("{"):text.rfind("}") + 1])
    except ValueError:
        return None, None
    return str(found.get("answer") or "").strip(), number(found.get("sure"))


def summary(rows):
    """Brier score and expected calibration error of the stated numbers, and how well they order right above wrong (the chance a kept answer was stated surer than a changed one)."""
    rows = [r for r in rows if r["sure"] is not None]
    levels = defaultdict(list)
    for r in rows:
        levels[min(SURE_LEVELS, key=lambda x: abs(x - r["sure"]))].append(r["kept"])
    good, bad = [r["sure"] for r in rows if r["kept"]], [r["sure"] for r in rows if not r["kept"]]
    order = sum((g > b) + 0.5 * (g == b) for g in good for b in bad) / (len(good) * len(bad)) if good and bad else None
    return {"answers": len(rows), "kept": round(len(good) / len(rows), 3), "brier": round(sum((r["sure"] - r["kept"]) ** 2 for r in rows) / len(rows), 3),
            "calibration_error": round(sum(abs(sum(v) / len(v) - k) * len(v) for k, v in levels.items()) / len(rows), 3), "ordering": round(order, 3) if order is not None else None,
            "levels": {str(k): [len(v), sum(v)] for k, v in sorted(levels.items())}}


def table(rows):
    levels = defaultdict(list)
    for r in rows:
        if r["sure"] is not None:
            levels[min(SURE_LEVELS, key=lambda x: abs(x - r["sure"]))].append(r["kept"])
    return [(level, len(v), sum(v)) for level, v in sorted(levels.items())]


def observed():
    """``(written, real)``: the recorded answers of the first run and of the real decisions. A second run of a case is not a second person, so it is not counted."""
    held = json.loads((HERE / "live.json").read_text(encoding="utf-8"))
    return [r for r in held["rows"] if r["run"] == 0], json.loads((HERE / "real_decisions.json").read_text(encoding="utf-8"))


def write_table():
    with CALIBRATION.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["stated", "answers", "kept"])
        writer.writerows(table([r for rows in observed() for r in rows]))


def main():
    if "--pool" in sys.argv:
        return write_table()
    from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
    option = lambda name, default: sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default      # noqa: E731
    model, runs = option("--model", "claude-haiku-5-5"), int(option("--runs", "1"))
    provider = ClaudeCliProvider(claude_path="claude", timeout_seconds=300, environment=dict(os.environ))
    cases = json.loads((HERE / "written.json").read_text(encoding="utf-8"))

    def one(job):
        run, case = job
        answer, sure = read(provider.answer([{"role": "user", "content": prompt_of(case)}], model=model))
        return {"id": case["id"], "run": run, "sure": sure, "kept": answer == case["truth"], "read": answer in case["options"]}
    with ThreadPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(one, [(run, case) for run in range(runs) for case in cases]))
    print(json.dumps({"model": model, "unread": sum(not r["read"] for r in rows), **summary(rows)}, indent=1))
    if "--record" in sys.argv:
        (HERE / "live.json").write_text(json.dumps({"model": model, "runs": runs, "summary": summary(rows), "rows": rows}, indent=1) + "\n", encoding="utf-8")
        write_table()


if __name__ == "__main__":
    main()
