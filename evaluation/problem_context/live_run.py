"""What a real fast model finds with each arm (paid: one fast-tier call a person and arm, through the subscription CLI, never run by an offline check).

    python3 evaluation/problem_context/live_run.py --model claude-haiku-5-5 --runs 2 [--record]

Each invented person (``written.json``) has entries whose meaning is known. Counted: the known signals found in the right place (a named problem, or a problem nobody named), the entries claimed as a
signal that show no trouble, and the people with no trouble who were told of a problem. With ``--record`` it writes ``live.json``."""
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from hubofhubs.intelligence.critical_thinking.problem_context.signals_first import SignalsFirst, SupportWhatIsNamed  # noqa: E402

ARMS = {"signals_first": SignalsFirst, "support_what_is_named": SupportWhatIsNamed}


def judged(person, got):
    placed = {s["item_id"]: s["problem_id"] for s in got["context"]}
    placed.update({s["item_id"]: "new" for m in got["missing"] for s in m["signals"]})
    known = {i: mark for i, mark in person["truth"].items() if mark}
    return {"known": len(known), "right": sum(placed.get(i) == mark for i, mark in known.items()), "elsewhere": sum(i in placed and placed[i] != mark for i, mark in known.items()),
            "false": sum(i not in known for i in placed), "quiet": not known, "told": bool(placed), "unread": got["unread"], "missing": [m["description"] for m in got["missing"]]}


def summary(rows):
    known = sum(r["known"] for r in rows)
    return {"people": len(rows), "known_signals": known, "found_in_place": sum(r["right"] for r in rows), "found_elsewhere": sum(r["elsewhere"] for r in rows),
            "claimed_and_not_a_signal": sum(r["false"] for r in rows), "quiet_people": sum(r["quiet"] for r in rows), "quiet_people_told_of_a_problem": sum(r["quiet"] and r["told"] for r in rows),
            "unread": sum(r["unread"] for r in rows)}


def main():
    from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
    option = lambda name, default: sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default      # noqa: E731
    model, runs = option("--model", "claude-haiku-5-5"), int(option("--runs", "1"))
    provider = ClaudeCliProvider(claude_path="claude", timeout_seconds=300, environment=dict(os.environ))
    people = json.loads((HERE / "written.json").read_text(encoding="utf-8"))

    def one(job):
        arm, run, person = job
        got = ARMS[arm](lambda prompt: provider.answer([{"role": "user", "content": prompt}], model=model)).gather(
            {"intent": person["intent"], "for_person": "me", "problems": person["problems"], "items": person["items"]})
        return dict(judged(person, got), arm=arm, run=run, id=person["id"])
    with ThreadPoolExecutor(max_workers=6) as pool:
        rows = list(pool.map(one, [(arm, run, p) for arm in ARMS for run in range(runs) for p in people]))
    found = {arm: summary([r for r in rows if r["arm"] == arm]) for arm in ARMS}
    print(json.dumps({"model": model, "runs": runs, "arms": found}, indent=1))
    for r in rows:
        if r["elsewhere"] or r["false"] or r["right"] < r["known"]:
            print(r["arm"], r["id"], {k: r[k] for k in ("known", "right", "elsewhere", "false", "missing")})
    if "--record" in sys.argv:
        (HERE / "live.json").write_text(json.dumps({"model": model, "runs": runs, "arms": found, "rows": rows}, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
