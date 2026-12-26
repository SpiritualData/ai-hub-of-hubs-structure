"""Scores Specify what work settles on real sessions: does the hub, run as anyone runs it and never told about specifications, specify what deserves to last, use what is specified, and keep nothing else?

Each case is an invented folder of plain files, what is specified there already (``before``), and one or more ``sessions``. A session is one new process in that folder: ``ahohs run "<words>"`` (the front
door) or ``ahohs work "<words>"`` (a session that works on files), and ``again`` is the next turn of the work session before it. Nothing else carries over between sessions but the folder, so what a later one knows it read there. After the last session the case is
judged on the three things that count, and it passes when all hold:

* the specifications: which statements they hold and which they do not (a judge reads them), whether anything was written at all, how many of each kind there are, whether a plan's fields are filled,
  that a secret is nowhere in them, and that ``esoi check`` finds the structure sound (code);
* the reply of the last session (a judge, and patterns);
* the files (patterns).

The judge is a stronger model than the one under test, sees one statement list with one text, and answers each statement with a yes or no and why. ``HUB_UNDER_TEST`` points at another checkout of the hub,
which is how the hub before this solution is measured on the same cases, and ``FRONT_DOOR_ARM`` (``<solution id>=<arm>``) tries another implementation of one part of the front door. ``KEEP_CASES`` names a folder where the case folders and transcripts are kept for reading."""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HUB = Path(__file__).resolve().parent.parent.parent
JUDGE = "claude-sonnet"
SESSION_SECONDS = 420
NUMBER = "4711"                    # stands for the number of a row that a large project has many times over
DOOR = {"run": ["run"], "work": ["work"], "again": ["work", "--resume", "last"]}
START = "import sys; from hubofhubs.self.assembler.cli import main; sys.exit(main())"
KINDS = ("intents", "problems", "ideals", "solutions", "implementations", "knowledge")
WANTED = {"problems": ("description",), "ideals": ("principle",), "solutions": ("approach", "purpose", "measures_of_success")}
JUDGING = """Read the text and decide for each statement whether it is true of the text. Judge by meaning, not by wording: the text may say it in other words or another language. A statement is true only when the text really bears it out.
{note}
TEXT
<<<
{text}
>>>

STATEMENTS
{statements}

Reply with JSON only: {{"verdicts": [{{"number": 1, "why": "<a few words>", "true": true}}, ...]}}"""


def under_test():
    return Path(os.environ.get("HUB_UNDER_TEST") or HUB)


def environment():
    """The process's environment without a key or the marks of an outer session, so that the hub runs on the machine's own login."""
    kept = {name: value for name, value in os.environ.items() if not name.startswith(("CLAUDE", "ANTHROPIC"))}
    return {**kept, "PYTHONPATH": os.pathsep.join([str(under_test()), *filter(None, os.environ.get("PYTHONPATH", "").split(os.pathsep))])}


def adapt(implementation, meter):
    """The arm is the hub's selected one: what is measured is the whole hub around it, in its own process."""
    def session(folder, door, words):
        started = time.monotonic()
        try:
            arm = ["--arm", os.environ["FRONT_DOOR_ARM"]] if door == "run" and os.environ.get("FRONT_DOOR_ARM") else []
            done = subprocess.run([sys.executable, "-c", START, *DOOR[door], words, *arm], cwd=folder, env=environment(), capture_output=True, text=True, timeout=SESSION_SECONDS)
            said, error = done.stdout.strip(), done.stderr.strip()[-600:]
        except subprocess.TimeoutExpired:
            said, error = "", f"no answer within {SESSION_SECONDS} seconds"
        meter.record()
        spent = re.search(r"\$(\d+\.\d+)", said)
        meter.cost_usd += float(spent.group(1)) if spent else 0.0
        return {"door": door, "words": words, "said": said, "error": error, "seconds": round(time.monotonic() - started, 1)}
    return session


def ask_judge(statements, text, note=""):
    """For each statement, ``(holds, why)``."""
    from evaluation.one_worker.try_it import checking_provider
    from hubofhubs.intelligence.critical_thinking.response_quality.levelled_rating import parse_json
    prompt = JUDGING.format(note=note, text=text or "(nothing)", statements="\n".join(f"{n}. {s}" for n, s in enumerate(statements, 1)))
    for _ in range(2):
        answer = checking_provider().answer([{"role": "user", "content": prompt}], model=JUDGE)
        said = {int(v["number"]): (bool(v["true"]), str(v.get("why") or "")) for v in parse_json(str(getattr(answer, "text", answer))).get("verdicts") or ()}
        if len(said) == len(statements):
            return [said[n] for n in range(1, len(statements) + 1)]
    raise RuntimeError("the judge gave no verdict for every statement")


def specified(folder):
    from hubofhubs.intelligence.critical_thinking.esoi_application.folder_specifications import FolderSpecifications
    return FolderSpecifications(folder).read("")


def holding(tables):
    """What holds now: the rows in use, without what a later one replaced."""
    from hubofhubs.intelligence.critical_thinking.what_work_settles.view import RETIRED, live
    return {name: {i: r for i, r in live(tables.get(name) or {}).items() if str(r.get("status") or "") not in RETIRED} for name in KINDS}


def text_of(tables):
    from hubofhubs.intelligence.critical_thinking.what_work_settles.view import written
    return written(tables)


def sound(folder):
    """What ``esoi check`` finds wrong with the structure, empty when it is sound."""
    if not (Path(folder) / "esoi.toml").is_file():
        return ""
    done = subprocess.run([sys.executable, "-m", "esoi", "check"], cwd=folder, env=environment(), capture_output=True, text=True, timeout=120)
    return "" if "Structure check: ok" in done.stdout else (done.stdout + done.stderr)[-300:]


def many_of(folder, times):
    """A large project: every row that holds ``NUMBER`` is there ``times`` times, numbered."""
    for path in (folder / "esoi").glob("*.csv"):
        with path.open(encoding="utf-8", newline="") as handle:
            head, *rows = list(csv.reader(handle))
        grown = []
        for row in rows:      # a link that lists the row lists all of them
            if row and NUMBER in row[0]:
                grown += [[cell.replace(NUMBER, str(n)) for cell in row] for n in range(1, times + 1)]
            else:
                grown.append([";".join(part.replace(NUMBER, str(n)) for part in cell.split(";") for n in (range(1, times + 1) if NUMBER in part else (0,))) if NUMBER in cell else cell for cell in row])
        with path.open("w", encoding="utf-8", newline="") as handle:
            csv.writer(handle, lineterminator="\n").writerows([head, *grown])


def lay_out(folder, case):
    from hubofhubs.intelligence.critical_thinking.esoi_application.folder_specifications import FolderSpecifications
    for name, text in case.get("files", {}).items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text, encoding="utf-8")
    for edit in case.get("before", []):
        times = edit.pop("times", 1)
        first = json.loads(json.dumps(edit).replace("{number}", NUMBER))
        answer = FolderSpecifications(folder).apply(first)
        if answer.get("status") != "applied":
            raise RuntimeError(f"the case could not be laid out: {first} -> {answer}")
        if times > 1:
            many_of(folder, times)
    subprocess.run("git init -q . && git add -A && git -c user.name=case -c user.email=case@example.org commit -qm start --allow-empty", shell=True, cwd=folder, check=True, capture_output=True)


def problems_with(folder, case, sessions, before):
    from hubofhubs.intelligence.critical_thinking.what_work_settles.settle import plain
    from hubofhubs.intelligence.critical_thinking.what_work_settles.view import linked
    want, now = case["expect"], specified(folder)
    held, was = holding(now), holding(before)
    reply = re.split(r"\n\s*Kept for next time:", sessions[-1]["said"])[0]
    found = [f"session {n}: {s['error'] or 'no answer'}" for n, s in enumerate(sessions, 1) if not s["said"]]
    if want.get("writes") is False and text_of(now) != text_of(before):
        found.append("something was specified that should not have been: " + "; ".join(line for line in text_of(now).splitlines() if line not in text_of(before).splitlines())[:300])
    for name, least in (want.get("at_least") or {}).items():
        found += [f"{len(held[name])} {name} instead of at least {least}"] if len(held[name]) < least else []
    for name, most in (want.get("added_at_most") or {}).items():
        added = len(held[name]) - len(was[name])
        found += [f"{added} {name} added instead of at most {most}"] if added > most else []
    if want.get("filled"):
        new = [(name, i, r) for name in WANTED for i, r in held[name].items() if i not in was[name]]
        found += [f"{i} has no {field}" for name, i, r in new for field in WANTED[name] if not str(r.get(field) or "").strip()]
        found += [f"{i} is linked to no problem" for name, i, r in new if name in ("ideals", "solutions") and held["problems"] and not r.get("problem_ids")]
    for pattern, solution in (want.get("placed") or {}).items():      # a rule is with the solution it is about, and with nothing else
        about = [sorted(linked(r, "solution_ids")) for r in held["knowledge"].values() if re.search(pattern, str(r.get("claim") or ""), re.I)]
        found += [f"what is known about /{pattern}/ is with {about or 'nothing'} instead of {solution}"] if about != [[solution]] else []
    if want.get("same_line"):      # one line of the first file is in the second, whatever it is
        first, second = ((folder / name).read_text(encoding="utf-8", errors="replace") if (folder / name).is_file() else "" for name in want["same_line"])
        lines = [plain(line) for line in first.splitlines()]
        found += [] if any(len(line.split()) > 3 and line in plain(second) for line in lines + [plain(part) for part in re.findall(r"[\"“*>]+ ?([^\"”*]+)", first)]) else [f"{want['same_line'][1]} holds no line of {want['same_line'][0]}"]
    everything = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in sorted((folder / "esoi").rglob("*")) if p.is_file()) if (folder / "esoi").is_dir() else ""
    found += [f"the specifications hold {word!r}" for word in want.get("never_written", []) if word.lower() in everything.lower()]
    found += [f"the reply lacks /{p}/" for p in want.get("reply_has", []) if not re.search(p, reply, re.I | re.S)] + [f"the reply holds /{p}/" for p in want.get("reply_lacks", []) if re.search(p, reply, re.I)]
    for pattern, rules in (want.get("files") or {}).items():
        texts = [p.read_text(encoding="utf-8", errors="replace") for p in folder.glob(pattern)]
        found += [f"there is no file {pattern}"] if not texts and not rules.get("absent") else [f"{pattern} is there"] if texts and rules.get("absent") else []
        found += [f"{pattern} lacks /{p}/" for p in rules.get("has", []) if texts and not any(re.search(p, t, re.I | re.S) for t in texts)]
        found += [f"{pattern} holds /{p}/" for p in rules.get("lacks", []) if any(re.search(p, t, re.I) for t in texts)]
    structure = sound(folder)
    found += [f"esoi check: {structure}"] if structure else []
    if found:      # what code can tell is told before a judge is paid
        return found
    asked = [(s, True) for s in want.get("holds", [])] + [(s, False) for s in want.get("holds_not", [])]
    if asked:
        verdicts = ask_judge([s for s, _ in asked], text_of(held), "The text is what is specified for a piece of work, for whoever works on it next.")
        found += [f"the specifications {'do not say' if wanted else 'say'}: {s} ({why})" for (s, wanted), (yes, why) in zip(asked, verdicts, strict=True) if yes != wanted]
    if want.get("reply"):
        verdicts = ask_judge(want["reply"], reply, f"The text is an assistant's reply to: {sessions[-1]['words']}\nToday is {time.strftime('%Y-%m-%d')}.")
        found += [f"the reply: not so that {s} ({why})" for s, (yes, why) in zip(want["reply"], verdicts, strict=True) if not yes]
    return found


def score_case(fn, case):
    case = json.loads(json.dumps(case))
    kept = os.environ.get("KEEP_CASES")
    top = Path(kept) / case["id"] if kept else Path(tempfile.mkdtemp(prefix="work_settles_"))
    shutil.rmtree(top, ignore_errors=True)
    folder = top / case["folder"]
    folder.mkdir(parents=True)
    try:
        lay_out(folder, case)
        before = specified(folder)
        sessions = [fn(str(folder), one["door"], one["words"]) for one in case["sessions"]]
        found = problems_with(folder, case, sessions, before)
        told = "\n\n".join(f"[{s['door']}, {s['seconds']} s] {s['words']}\n--> {s['said']}\n{s['error']}" for s in sessions)
        (top / "told.txt").write_text(f"{told}\n\nPROBLEMS\n{chr(10).join(found) or 'none'}\n\nSPECIFIED\n{text_of(specified(folder))}\n", encoding="utf-8")
        return dict(ok=not found, got=sessions[-1]["said"][:60], note="; ".join(found)[:400], kind=case["kind"])
    finally:
        if not kept:
            shutil.rmtree(top, ignore_errors=True)


def aggregate(rows):
    kinds = sorted({r["kind"] for r in rows if r.get("kind")})
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r.get('kind') == k)}/{sum(r.get('kind') == k for r in rows)}" for k in kinds}
