"""The real-model stage of reading a person's open words: each saying of cases.json is taken in by Asks and Answers through a real ``esoi`` in a new project, the model called on the
subscription CLI (no key), and what is held afterwards is scored item by item: found, held as stated, the right certainty, no more left to check than may be, nothing forbidden, and nothing
called stated that they did not say.

    PYTHONPATH=.:../evolvable-structure/implementations/python python3 evaluation/read_open_words/real_run.py [--runs 3] [--only ID,ID] [--model haiku] [--out FILE]

The project folders and every prompt and reply are left in a temporary folder, whose path is printed."""
import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import esoi
from hubofhubs.api import EsoiQueue

HERE = Path(__file__).resolve().parent
ESOI = str(Path(esoi.__file__).resolve().parent.parent)
CLEAN = {k: v for k, v in os.environ.items() if not (k.startswith(("ANTHROPIC", "CLAUDE")) or k == "AI_AGENT")}
USAGE = re.compile(r"usage limit|rate limit|credit balance|quota", re.I)
STOP = threading.Event()


def model(name, folder, log):
    def ask(prompt):
        if STOP.is_set():
            raise RuntimeError("stopped: calls were refused for usage")
        done = subprocess.run(["claude", "-p", "--model", name, "--system-prompt", "Reply with JSON only.", "--tools", ""], input=prompt, capture_output=True, text=True, env=CLEAN, timeout=240, cwd=folder)
        log.append({"prompt": prompt, "reply": done.stdout, "status": done.returncode})
        if done.returncode and USAGE.search(done.stdout + done.stderr):
            STOP.set()
        return done.stdout
    return ask


def plain(text):
    return re.findall(r"[^\W_]+", str(text).lower().replace("’", "'").replace("'", ""))


def said(answer, words):
    """Whether the words of an answer are theirs: every number of it, and four in five of its other words, a typing mistake allowed."""
    theirs = plain(words)
    mine = [w for w in plain(answer) if w not in ("am", "pm", "a", "the", "to", "i", "my", "we")]
    close = [w for w in mine if w in theirs or (not w.isdigit() and difflib.get_close_matches(w, theirs, 1, 0.75))]
    return not mine or (len(close) >= 0.8 * len(mine) and all(w in theirs for w in mine if w.isdigit()))


def kind_of(item):
    field, name = item["field"]["type"], item["field"]["field"]
    if field == "Problem":
        return "problem"
    if field == "Ideal" or name in ("Vision Statement", "Measures of Success") or field == "Metric":
        return "want"
    if field == "Intent":
        return "name"
    return "line"


def run_case(case, name, root, number):
    from esoi.structure.library_adoption.applied import certainty_number
    folder = os.path.join(root, f"{case['id']}-{number}")
    subprocess.run([sys.executable, "-m", "esoi", "init", folder, "--no-example"], env={**CLEAN, "PYTHONPATH": ESOI}, check=True, capture_output=True)
    queue = EsoiQueue(command=(sys.executable, "-m", "esoi"), pythonpath=ESOI, folder=folder, base_env=CLEAN, answers_path=os.path.join(folder, "asks.json"))
    log = []
    result = queue.reply_in_words("pat", case["words"], model(name, folder, log))
    items, checks, screen = [], 0, ""
    if result.get("ok") and result.get("intent") and result.get("written"):
        data = queue.json(["answer", result["intent"], "--json", "--person", "pat"], as_ai=True)
        items = [i for i in data.get("understood") or [] if "seen" in i]
        for ask in result.get("asks") or []:
            if ask.get("kind") != "choose-option":      # the numbers there are options to choose from, not answers to check
                checks += len({e["number"] for e in ask.get("screen") or [] if e["number"]})
            screen += ask.get("text", "")
    points = {}
    levels = ("Open", "Guessing", "Between a few", "Leaning", "Decided")
    if case.get("question"):
        points["nothing written"] = result.get("status") in ("written", "nothing_said") and not result.get("written")
    elif case.get("both"):
        shown = json.dumps([result.get("contradictions"), [i.get("value") for i in items]], ensure_ascii=False)
        for pattern in case["both"]:
            points[f"kept {pattern}"] = bool(re.search(pattern, shown))
        points["name takes no side"] = not any(re.search(case["both"][0], str(i.get("value"))) and not re.search(case["both"][1], str(i.get("value"))) for i in items if i["field"]["type"] == "Intent")
        points["not decided on one"] = not any(i.get("certainty") and certainty_number(i["certainty"]) == 1 for i in items if not all(re.search(p, str(i.get("value"))) for p in case["both"]))
    else:
        for n, (kind, pattern, right) in enumerate(case["expect"]):
            found = [i for i in items if (kind == "any" or kind_of(i) == kind) and re.search(pattern, str(i.get("value")), re.I)]
            best = max(found, key=lambda i: (i.get("origin") == "stated", bool(i.get("certainty"))), default=None)
            sure = {next((w for w in levels if certainty_number(w) == certainty_number(i["certainty"])), "") if i.get("certainty") else "" for i in found if i.get("origin") == "stated"}
            points[f"{n} found {pattern}"] = bool(found)
            points[f"{n} stated {pattern}"] = bool(best) and best.get("origin") == "stated"
            points[f"{n} sure {pattern} {right}"] = bool(sure & set(right))
        points["few to check"] = bool(items) and checks <= case["checks"]
        if case.get("forbid"):
            points["nothing forbidden"] = bool(items) and not any(re.search(case["forbid"], str(i.get("value")), 0 if "I|my" in case["forbid"] else re.I) for i in items if i["field"]["type"] != "Implementation")
        points["stated only what they said"] = bool(items) and all(said(i["value"], case["words"]) for i in items if i.get("origin") == "stated" and i["field"]["field"] != "Operator")
    reasons = [str(r.get("reason")) for r in result.get("reasons") or []]
    for pattern in case.get("reasons") or []:
        points[f"reason {pattern}"] = any(re.search(pattern, r, re.I) for r in reasons)
    points["no reason made up"] = all(any(re.search(p, r, re.I) for p in case.get("reasons") or []) and r.lower() in case["words"].lower() for r in reasons)
    held = [(i["field"]["type"], i["field"]["field"], i.get("value"), i.get("origin"), i.get("certainty")) for i in items]
    out = {"id": case["id"], "run": number, "score": sum(points.values()) / len(points), "points": points, "checks": checks, "calls": len(log), "status": result.get("status"),
           "held": held, "message": result.get("message"), "reason": result.get("reason"), "dropped": result.get("dropped"), "screen": screen, "reasons": reasons}
    Path(folder, "run.json").write_text(json.dumps({**out, "log": log}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{case['id']} {number} {out['score']:.2f} calls={len(log)} checks={checks} {result.get('status')} missed: {[k for k, v in points.items() if not v]}", flush=True)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--only", default="")
    parser.add_argument("--model", default="haiku")
    parser.add_argument("--out", default="")
    args = parser.parse_args()
    cases = [c for c in json.loads((HERE / "cases.json").read_text(encoding="utf-8")) if not args.only or c["id"] in args.only.split(",")]
    root = tempfile.mkdtemp(prefix="open_words_")
    with ThreadPoolExecutor(5) as pool:
        done = list(pool.map(lambda a: run_case(a[0], args.model, root, a[1]), [(c, n) for n in range(1, args.runs + 1) for c in cases]))
    if STOP.is_set():
        print("STOPPED: calls were refused for usage; these scores do not count")
    mean = lambda key: sum(d[key] for d in done) / len(done)
    print(f"mean score {mean('score'):.3f}  full marks {sum(d['score'] == 1 for d in done)}/{len(done)}  calls per reply {mean('calls'):.1f}  left to check {mean('checks'):.1f}")
    print("per case:", {c["id"]: round(sum(d["score"] for d in done if d["id"] == c["id"]) / args.runs, 2) for c in cases})
    print("folder:", root)
    if args.out:
        Path(args.out).write_text(json.dumps(done, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
