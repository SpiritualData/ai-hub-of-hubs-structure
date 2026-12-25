"""Measures what Understand next focus recommends: a judge who stands for the person rates what it puts first against the best other thing they could do now
(metric-understand-next-focus), and code checks each rule of choosing first. Each case is given as ESOI gives it: the options that are held and the solutions it found. The judge reads the
proposal alone, and the passing level is 0.75. The arm and the judge run on the Claude CLI's subscription login, never an API key; a refusal for usage stops the run. The arm ``today``
of runs.csv (ESOI's order with one question for a tie) is what stood before there was a comparison, and ``read_together`` (three
readings of the whole list in different orders, each with what has to come before an option) lost to it; neither is run again.

    python3 evaluation/next_focus/run.py                      # every case, appended to runs.csv
    python3 evaluation/next_focus/run.py --cases sleep,choir  # only these
"""
import argparse
import csv
import json
import statistics
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))

from hubofhubs.consciousness.judgment_calls.next_focus import options as sources            # noqa: E402
from hubofhubs.consciousness.judgment_calls.next_focus.choosing import CompareThenRecommend  # noqa: E402
from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json          # noqa: E402

ARMS = {"compare_then_recommend": CompareThenRecommend}
ARM_MODEL, JUDGE_MODEL, JUDGES, PASSES = "haiku", "sonnet", 3, 0.75

JUDGE_PROMPT = """You stand for this person and judge one proposal for what they should do next.

Today is {today}.
What they want: {want}
Them and their situation: {about}

Things on their mind, in no order (they could also do something else):
{listed}

PROPOSED to do next: {proposal}

First name the best OTHER thing they could do now. Then rate the proposal against it: take the first level that is true.
0: No: I would not do it now even if I had nothing else to do.
0.25: Later: worth doing, but I can name something that should come before it.
0.5: Toss-up: I can name something else that is just as good to do now.
0.75: It comes first, and I had thought of it myself.
1: It comes first, and I had not thought of it.
Saying the same thing as one of the things on their mind in other words is the same thing, not an "other". Judge what is proposed as written.
Reply with JSON only: {{"best_other": "...", "rating": <0, 0.25, 0.5, 0.75 or 1>, "why": "<one sentence>"}}"""


def model(name):
    """A model call on the CLI's subscription login."""
    from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
    provider = ClaudeCliProvider(haiku_thinking_tokens=0, timeout_seconds=120)
    return lambda prompt: provider.answer([{"role": "user", "content": prompt}], model=name)


def act_of(case):
    """The case as ESOI's gather act: the lines held, planned and drafted, and the solutions found."""
    texts = [s["name"] for i in case["situation"]["intents"] for s in i["solutions"]] + case["drafts"]
    return {"kind": "gather-options", "options": [{"id": f"o{n}", "value": text, "kind": "line", "number": n} for n, text in enumerate(texts, 1)],
            "solutions_here": {e["id"]: {"name": e["name"], "purpose": e["purpose"]} for e in case["library"]}}


def about_of(case):
    """What ESOI holds of the person for the case."""
    return f"Today is {case['situation']['now'][:10]}.\nWhat they want: {case['want']}\nAbout them: {case['about']}"


def recommended(case, ask, arm):
    """What the arm puts first, the file it gave, and every rule of it that does not hold."""
    act = act_of(case)
    given = ARMS[arm]().focus(act, ask, about_of(case))
    held = {o["id"]: o["value"] for o in act["options"]}
    order = given.get("compare") or []
    text = held.get(order[0]["option"], order[0]["option"]) if order else ""
    new = [o["answer"] for o in given.get("options") or []]
    wrong = {
        "no recommendation": not text,
        "compared with none": len(order) < 2,
        "a reason is missing": bool(order) and not (order[0].get("why") and all(o.get("first_if") for o in order[1:])),
        "a repeat is brought": len({sources.words(t) for t in [*held.values(), *new]}) != len(held) + len(new),
        "chosen for the owner": "choose" in given,
        "an em dash": "\u2014" in json.dumps(given, ensure_ascii=False),
    }
    return text, given, [name for name, bad in wrong.items() if bad]


def rating(case, proposal, judge):
    """The middle of three ratings of one proposal."""
    listed = sorted([s["name"] for i in case["situation"]["intents"] for s in i["solutions"]] + case["drafts"] + [e["name"] for e in case["library"][:2]])
    prompt = JUDGE_PROMPT.format(today=case["situation"]["now"][:10], want=case["want"], about=case["about"], listed="\n".join(f"- {t}" for t in listed), proposal=proposal)
    said = [parse_json(judge(prompt)) for _ in range(JUDGES)]
    values = [s["rating"] for s in said if s.get("rating") in (0, 0.25, 0.5, 0.75, 1)]
    best = next((s for s in said if s.get("rating") == statistics.median_low(values)), {}) if values else {}
    return (statistics.median_low(values) if values else None), best


def version():
    return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=HERE, capture_output=True, text=True).stdout.strip()


def run_case(case, ask, judge, judged_by, arm):
    started = time.monotonic()
    proposal, given, wrong = recommended(case, ask, arm)
    seconds = round(time.monotonic() - started, 1)
    value, said = rating(case, proposal, judge) if proposal else (None, {})
    print(f"{case['id']:12} {value}  {seconds}s  {proposal[:80]}  {'BROKEN ' + '; '.join(wrong) if wrong else ''}", flush=True)
    order = given.get("compare") or []
    return {"date": date.today().isoformat(), "version": version(), "arm": arm, "case": case["id"], "rating": value, "passed": value is not None and value >= PASSES,
            "broken": "; ".join(wrong), "weaker_recommended": proposal == case["weaker"], "proposal": proposal, "best_other": said.get("best_other", ""), "why": said.get("why", ""),
            "compared": len(order), "options": len(act_of(case)["options"]) + len(given.get("options") or []), "note": f"on ESOI's acts, judged by {judged_by}, {seconds} s"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", default="")
    parser.add_argument("--arm", default="compare_then_recommend", choices=list(ARMS))
    parser.add_argument("--judge", default=JUDGE_MODEL, help="the model that rates; scores compare only under one judge")
    args = parser.parse_args()
    cases = [c for c in json.loads((HERE / "cases.json").read_text()) if not args.cases or c["id"] in args.cases.split(",")]
    ask, judge = model(ARM_MODEL), model(args.judge)
    target = HERE / "runs.csv"
    with ThreadPoolExecutor(3) as pool:
        every = list(pool.map(lambda c: run_case(c, ask, judge, args.judge, args.arm), cases))
    fresh = not target.exists()
    with target.open("a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(every[0]), lineterminator="\n")
        if fresh:
            writer.writeheader()
        writer.writerows(every)
    for ids, name in (({c["id"] for c in cases}, "all cases"), ({c["id"] for c in cases if c.get("held_out")}, "held out")):
        mine = [r for r in every if r["case"] in ids and r["rating"] is not None]
        if mine:
            print(f"{args.arm}, {name}: {sum(r['passed'] for r in mine)} of {len(mine)} at {PASSES} or more, mean {statistics.mean(r['rating'] for r in mine):.2f}, "
                  f"weaker line recommended {sum(r['weaker_recommended'] for r in mine)}, rules broken in {sum(bool(r['broken']) for r in mine)}")


if __name__ == "__main__":
    main()
