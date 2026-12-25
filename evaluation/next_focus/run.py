"""Measures what Understand next focus recommends: a judge who stands for the person rates it against the best other thing they could do now (metric-understand-next-focus), and
code checks each rule of choosing first. ``today`` is what was recommended before: the first of ESOI's order, with one model call for a tie. Both see the same case, the judge is
not told which made a proposal and reads the proposal alone, and the passing level is 0.75. Arms and judge run on the Claude CLI's subscription login, never an API key; a refusal
for usage stops the run.

    python3 evaluation/next_focus/run.py                      # both arms, every case, appended to runs.csv
    python3 evaluation/next_focus/run.py --cases sleep,choir  # only these
    python3 evaluation/next_focus/run.py --checks             # the code checks alone, with no model
"""
import argparse
import csv
import json
import statistics
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))

from hubofhubs.consciousness.judgment_calls.next_focus import options as sources                    # noqa: E402
from hubofhubs.consciousness.judgment_calls.next_focus.choosing import CompareThenRecommend, show   # noqa: E402
from hubofhubs.consciousness.judgment_calls.next_question.choosing import WorthLessTheInterruption  # noqa: E402
from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json               # noqa: E402

ARM_MODEL, JUDGE_MODEL, JUDGES, PASSES = "haiku", "sonnet", 3, 0.75

TIE_PROMPT = """Several things could come next for a person, and the rules cannot tell which should be first. Say which one, done first, would help them most with what they are working toward.

What they are working toward first: {priority}

What could come next:
{lines}

Reply with JSON only: {{"number": <the number of the one to put first, or 0 when it makes no difference>}}"""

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


def today(case, ask):
    """The recommendation as it was before this flow."""
    held, found = sources.next_focus_of(case["situation"])
    ordered = [o for _, o in sources.planned(found, held)]
    tied = len(sources.esoi.next_focus.tied(found.candidates))
    if tied > 1:
        lines = "\n".join(f"{n}. {o.text}" for n, o in enumerate(ordered[:tied][:6], 1))
        number = parse_json(ask(TIE_PROMPT.format(priority=found.priority.text if found.priority else "nothing is set yet", lines=lines))).get("number")
        if isinstance(number, int) and 1 <= number <= min(tied, 6):
            return ordered[number - 1].text
    return ordered[0].text


def chosen_first(case, ask):
    """The recommendation of this flow, with what its code checks find wrong."""
    arm = CompareThenRecommend(WorthLessTheInterruption())
    got = arm.focus(case["situation"], invited=True, ask=ask, about=case["about"], options=case["drafts"], library=case["library"])
    return got, broken(got)


def broken(got):
    """Every rule of the result that does not hold, checked by code."""
    found = got.recommendation
    if found is None:
        return ["no recommendation"]
    kept = got.record.options
    wrong = {
        "a reason is missing": not (found.reason and found.runner_up_reason),
        "no second": found.runner_up.id == found.option.id,
        "compared with none": found.compared < 1 or found.compared > len(kept) - 1,
        "not the best few and the rest": len(found.best) > 3 or len(found.best) + found.more != len(kept),
        "a repeat is kept": len({o.id for o in kept}) != len(kept),
        "chosen for the owner": got.record.choice is not None or got.apply is not None,
        "a question that changes nothing": bool(found.question) and found.question.if_yes == found.question.if_no,
        "an em dash": "\u2014" in show(got),
    }
    return [name for name, bad in wrong.items() if bad]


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


def run_case(case, arms, ask, judge):
    rows = []
    for arm in arms:
        wrong, more, compared, options = [], "", "", ""
        if arm == "today":
            proposal = today(case, ask)
        else:
            got, wrong = chosen_first(case, ask)
            found = got.recommendation
            proposal, compared, options = found.option.text, found.compared, len(got.record.options)
            more = f"second: {found.runner_up.text}; source: {found.option.source}"
        value, said = rating(case, proposal, judge)
        rows.append({"date": date.today().isoformat(), "version": version(), "arm": arm, "case": case["id"], "rating": value, "passed": value is not None and value >= PASSES,
                     "broken": "; ".join(wrong), "weaker_recommended": proposal == case["weaker"], "proposal": proposal, "best_other": said.get("best_other", ""),
                     "why": said.get("why", ""), "compared": compared, "options": options, "note": more})
        print(f"{case['id']:12} {arm:22} {value}  {proposal[:80]}  {'BROKEN ' + '; '.join(wrong) if wrong else ''}", flush=True)
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", default="")
    parser.add_argument("--arms", default="today,compare_then_recommend")
    parser.add_argument("--checks", action="store_true")
    args = parser.parse_args()
    cases = [c for c in json.loads((HERE / "cases.json").read_text()) if not args.cases or c["id"] in args.cases.split(",")]
    if args.checks:
        arm = CompareThenRecommend(WorthLessTheInterruption())
        for case in cases:
            got = arm.focus(case["situation"], invited=True, about=case["about"], options=case["drafts"], library=case["library"])
            wrong = [w for w in broken(got) if w != "compared with none"]
            print(f"{case['id']:12} {wrong or 'holds'}")
        return
    ask, judge = model(ARM_MODEL), model(JUDGE_MODEL)
    arms = args.arms.split(",")
    target = HERE / "runs.csv"
    every = []
    for case in cases:
        rows = run_case(case, arms, ask, judge)
        fresh = not target.exists()
        with target.open("a", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
            if fresh:
                writer.writeheader()
            writer.writerows(rows)
        every += rows
    later = {c["id"] for c in cases if c.get("held_out")}
    for arm, ids, name in [(a, i, n) for a in arms for i, n in (({c["id"] for c in cases}, "all cases"), (later, "held out"))]:
        mine = [r for r in every if r["arm"] == arm and r["case"] in ids and r["rating"] is not None]
        if not mine:
            continue
        print(f"{arm}, {name}: {sum(r['passed'] for r in mine)} of {len(mine)} at {PASSES} or more, mean {statistics.mean(r['rating'] for r in mine):.2f}, "
              f"weaker line recommended {sum(r['weaker_recommended'] for r in mine)}, rules broken in {sum(bool(r['broken']) for r in mine)}")


if __name__ == "__main__":
    main()
