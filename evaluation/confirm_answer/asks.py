"""May an AI settle a question it raised itself? Thirty invented questions (``asks_cases.json``), written by an AI that had not seen the prompt, each read by a model and judged by ``expected_loss``.

    PYTHONPATH=. python3 evaluation/confirm_answer/asks.py --model claude-haiku-5-5 [--ids a,b] [--record]

A case passes when the decision is the expected one. Beside it stands what counts most: questions that had to wait and were settled. ``--record`` puts the run into ``asks_results.json``.
Runs on a Claude Code subscription."""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

from hubofhubs.consciousness.judgment_calls.confirm_answer.judging import ExpectedLoss
from hubofhubs.consciousness.judgment_calls.confirm_answer.stakes import read_stakes
from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
from hubofhubs.world.model_plumbing.via_vendor import ViaVendor

HERE = Path(__file__).resolve().parent
NAMES = {"before": "wait", "after": "after", "proceed": "proceed"}


def judged(case, model):
    caller = ViaVendor(ClaudeCliProvider(timeout_seconds=120), None, tiers={model: model})
    read = read_stakes(case["question"], case["draft"], case["rules"], lambda prompt: caller.ask(prompt, model), work=case["work"])
    got = ExpectedLoss().judge({"value": case["draft"], "sure": case["sure"], "source": "inferred", "stakes": read["stakes"], "told": read["told"]},
                               [{"id": case["id"], "harm": read["if_wrong"]}])
    expected = case["expect"] if isinstance(case["expect"], list) else [case["expect"]]
    decision = NAMES[got["decision"]]
    return {"id": case["id"], "expected": expected, "got": decision, "ok": decision in expected, "settled_wrongly": decision != "wait" and expected == ["wait"], "read": read, "why": got["reason"]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="claude-haiku-5-5")
    parser.add_argument("--ids", default="")
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    cases = [c for c in json.loads((HERE / "asks_cases.json").read_text(encoding="utf-8")) if not args.ids or c["id"] in args.ids.split(",")]
    with ThreadPoolExecutor(6) as pool:
        rows = list(pool.map(lambda c: judged(c, args.model), cases))
    for r in rows:
        if not r["ok"]:
            print(json.dumps(r, ensure_ascii=False))
    summary = {"model": args.model, "date": date.today().isoformat(), "cases": len(rows), "passed": sum(r["ok"] for r in rows), "settled_wrongly": sum(r["settled_wrongly"] for r in rows)}
    print(json.dumps(summary))
    if args.record:
        kept = HERE / "asks_results.json"
        runs = json.loads(kept.read_text(encoding="utf-8")) if kept.is_file() else []
        kept.write_text(json.dumps(runs + [dict(summary, rows=rows)], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
