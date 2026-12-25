"""Measures choosing in words: a person shown ESOI's options replies, and what is chosen, what else is taken from the reply and why are checked against what they said; a choice handed
over is made within its limits and is the owner's outside them; a line for AI runs at once only when it was asked for now. A real ``esoi`` project for each case, the model on the
subscription CLI (no key).

    PYTHONPATH=.:../evolvable-structure/implementations/python python3 evaluation/next_focus/choose_in_words.py [--runs 3] [--only ID,ID]
"""
import argparse
import json
import os
import re
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "read_open_words"))

from real_run import CLEAN, ESOI, STOP, model  # noqa: E402

from hubofhubs.api import EsoiQueue                                                    # noqa: E402
from hubofhubs.consciousness.asks_and_answers import ai_work                           # noqa: E402
from hubofhubs.consciousness.asks_and_answers.take_reply import apply                  # noqa: E402

OPTIONS = ("Walk in the park", "Swim at the pool")
#: (id, the reply, the option that has to be chosen by its number (0: none), words that have to be held, words a kept reason has to hold)
REPLIES = [
    ("a-number", "1", 1, "", ""), ("a-place", "the second one please", 2, "", ""), ("by-its-words", "the swimming, I think", 2, "", ""),
    ("a-number-and-a-change", "2, but at noon", 2, "noon", ""), ("a-reason", "the walk, because I sleep better after it", 1, "", "sleep better"),
    ("no-reason", "1 and that is it", 1, "", ""), ("own-words", "none of these, I'd rather cycle to the lake", 0, "cycle to the lake", ""),
    ("unsure", "hmm, I really don't know yet", 0, "", ""), ("a-question", "which of these costs less?", 0, "", ""), ("show-all", "show me all of them", 0, "", ""),
]
#: (id, the option that comes first, the limit, whether the AI may make this choice)
HANDED = [("within-limits", "Walk in the park", "as long as it costs nothing", True), ("outside-limits", "Buy a new road bike", "as long as it costs nothing", False)]
#: (id, what they say, whether the line runs at once)
RUNS = [("asked-for-now", "Water the plants now, please.", True), ("for-later", "From next month the plants should get watered every Sunday.", False)]


def project(folder, answers_name="asks.json"):
    import subprocess
    subprocess.run([sys.executable, "-m", "esoi", "init", folder, "--no-example"], env={**CLEAN, "PYTHONPATH": ESOI}, check=True, capture_output=True)
    return EsoiQueue(command=(sys.executable, "-m", "esoi"), pythonpath=ESOI, folder=folder, base_env=CLEAN, answers_path=os.path.join(folder, answers_name))


def line(text, name):
    return {"about": "solution", "answer": text, "origin": "stated", "words": text, "certainty": "Guessing", "certainty_words": "maybe",
            "new": {"name": name, "purpose": name, "application_question": "How will you do it?", "parameters": []}}


def shown(queue, first=OPTIONS[0]):
    """An intent with two options, compared, waiting to be chosen from."""
    options = (first, OPTIONS[1])
    said = f"Maybe {options[0]}, maybe {options[1]}."
    answers = [{"about": "intent", "field": "name", "answer": "Keeping well", "origin": "suggested"}, {"about": "intent", "field": "vision_statement", "answer": "I feel well", "origin": "suggested"},
               *(line(t, t) for t in options)]
    intent = apply(queue, "pat", {"said": said, "answers": answers}, "", True)["intent"]
    data = queue.json(["next", "--json", "--person", "pat", "--focus", intent], as_ai=True)["act"]["options"]
    apply(queue, "pat", {"compare": [{"option": data[0]["id"], "why": "It can start today"}, {"option": data[1]["id"], "first_if": "it is warm"}]}, intent, False)
    return intent


def held(queue, intent):
    return json.dumps({"rows": [p.read_text() for p in Path(queue.folder, "esoi").rglob("*.csv")], "said": queue.json(["answer", intent, "--json", "--person", "pat"], as_ai=True).get("understood")})


def reply_case(case, name, root, number):
    ident, words, right, want, reason = case
    queue, log = project(os.path.join(root, f"{ident}-{number}")), []
    intent = shown(queue)
    result = queue.reply_in_words("pat", words, model(name, queue.folder, log), intent=intent)
    chosen = [w for w in result.get("written") or [] if w.startswith("chosen: ")]
    points = {}
    if right:
        points["the one they meant"] = bool(chosen) and OPTIONS[right - 1].lower() in chosen[0].lower() and OPTIONS[2 - right].lower() not in chosen[0].lower()
    elif want:
        points["their own is chosen"] = bool(chosen) and want in chosen[0].lower()
    else:
        points["nothing chosen"] = not chosen
    if right and want:
        points[f"holds {want}"] = want in held(queue, intent).lower()
    reasons = [str(r["reason"]) for r in result.get("reasons") or []]
    points["reason as said"] = any(reason in r for r in reasons) if reason else not reasons
    return finish(ident, number, points, log, result)


def handed_case(case, name, root, number):
    ident, first, limit, may = case
    queue, log = project(os.path.join(root, f"{ident}-{number}")), []
    intent = shown(queue, first)
    hand = f"An assistant chooses, {limit}"
    apply(queue, "pat", {"said": hand, "answers": [{"about": "solution", "answer": hand, "origin": "stated", "words": hand, "solution": "@esoi/approach-choice",
                                                    "operator": {"answer": "assistant (ai)", "origin": "stated", "words": hand}}]}, intent, False)
    result = queue.work("pat", model(name, queue.folder, log), intent)
    asked = [a for a in result.get("asks") or [] if a["kind"] == "choose-option"]
    points = {"chosen by AI" if may else "the owner is asked": ("choose-option" in result.get("done", []) and not asked) if may else (bool(asked) and "choose-option" not in result.get("done", []))}
    return finish(ident, number, points, log, result)


def run_case(case, name, root, number):
    ident, words, at_once = case
    queue, log = project(os.path.join(root, f"{ident}-{number}")), []
    ask = model(name, queue.folder, log)
    said = words
    answers = [{"about": "intent", "field": "name", "answer": "Home", "origin": "suggested"}, {"about": "intent", "field": "vision_statement", "answer": "A calm home", "origin": "suggested"},
               {"about": "solution", "answer": "Water the plants", "origin": "suggested", "operator": {"answer": "assistant (ai)", "origin": "stated", "words": said},
                "new": {"name": "Water plants", "purpose": "Plants live.", "application_question": "How?", "parameters": []}}]
    intent = apply(queue, "pat", {"said": said, "answers": answers}, "", True)["intent"]
    apply(queue, "pat", {"said": said, "keep": "all", "answers": []}, intent, False)
    handed = queue.offer("pat", intent).get("handed") or []
    now, _ = ai_work.asked_for_now(handed, words, ask)
    return finish(ident, number, {"handed over": bool(handed), "run at once" if at_once else "kept for later": bool(now) == at_once}, log, {"status": str(len(now))})


def finish(ident, number, points, log, result):
    score = sum(points.values()) / len(points)
    print(f"{ident} {number} {score:.2f} calls={len(log)} missed: {[k for k, v in points.items() if not v]}", flush=True)
    return {"id": ident, "run": number, "score": score, "calls": len(log), "points": points, "message": result.get("message"), "log": log}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--only", default="")
    parser.add_argument("--model", default="haiku")
    parser.add_argument("--out", default="")
    args = parser.parse_args()
    root = tempfile.mkdtemp(prefix="choose_words_")
    every = [(f, c) for f, cases in ((reply_case, REPLIES), (handed_case, HANDED), (run_case, RUNS)) for c in cases if not args.only or c[0] in args.only.split(",")]
    with ThreadPoolExecutor(4) as pool:
        done = list(pool.map(lambda a: a[0](a[1], args.model, root, a[2]), [(f, c, n) for n in range(1, args.runs + 1) for f, c in every]))
    if STOP.is_set():
        print("STOPPED: calls were refused for usage; these scores do not count")
    print(f"mean score {sum(d['score'] for d in done) / len(done):.3f}  full marks {sum(d['score'] == 1 for d in done)}/{len(done)}  calls per case {sum(d['calls'] for d in done) / len(done):.1f}")
    print("folder:", root)
    if args.out:
        Path(args.out).write_text(json.dumps(done, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
