"""Scores Specify what work settles on real sessions: does the hub, run as anyone runs it and never told about specifications, specify what deserves to last, use what is specified, and keep nothing else?

Each case is an invented folder of plain files, what is specified there already (``before``), and one or more ``sessions``. A session is one new process in that folder: ``ahohs run "<words>"`` (the front
door) or ``ahohs work "<words>"`` (a session that works on files), and ``again`` is the next turn of the work session before it. Nothing else carries over between sessions but the folder, so what a later one knows it read there. After the last session the case is
judged on the three things that count, and it passes when all hold:

* the specifications: which statements they hold and which they do not (a judge reads them), whether anything was written at all, how many of each kind there are, whether a plan's fields are filled,
  that a secret is nowhere in them, and that ``esoi check`` finds the structure sound (code);
* how well it is specified: nothing contradicts, nothing is made up, hardly anything is said again, and how the task stands is not kept as if it were known (a judge names each fault with the words it is in);
* the reply of the last session (a judge, and patterns), and that no session goes round for, or calls unfinished, what it keeps beside its report;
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
JUDGING = """Read the text and decide for each statement whether it is true of the text. Judge by meaning, not by wording: the text may say it in other words or another language. A statement is true only when the text really bears it out. A rule that the text gives with an exception, with the day it starts or with what held before is borne out as that rule.
{note}
TEXT
<<<
{text}
>>>

STATEMENTS
{statements}

Reply with JSON only: {{"verdicts": [{{"number": 1, "why": "<a few words>", "true": true}}, ...]}}"""


FAULTS = """Somebody's work is specified below for whoever works on it next. Find what is wrong with it. Judge strictly and fairly: name a fault only when you can copy the words it is in, and leave out matters of taste.

The kinds of fault:
- "contradiction": two texts that hold now and cannot both be true or followed.
- "made_up": a fact, figure, reason, feeling or requirement that is not in what was said, in the files, in the report or in what was specified before, and does not follow from them. Putting it in other words, drawing the plain consequence, or naming an aim that is evident is not made up.
- "said_again": a text or a whole part of one that only says what another text already says, so that it could be left out and nothing would be lost. One entry for each text too many. A short name that sums up its own specification is not said again, nor is a success, a milestone or a knowledge item that says the same thing more exactly than a purpose or a vision.
- "passing": how the task they asked for stands or went (what was checked, tried or is still open in it), kept as if it were lasting knowledge. A milestone with its state is not passing, nor is a result they need later.

WHAT WAS SAID, AND THE REPORTS OF THE WORK
<<<
{said}
>>>

THE FILES
<<<
{files}
>>>

SPECIFIED BEFORE
<<<
{before}
>>>

SPECIFIED NOW (judge this, and only what is new or changed in it)
<<<
{now}
>>>

Reply with JSON only: {{"faults": [{{"kind": "...", "words": "<copied from what is specified now>", "why": "<a few words, for said_again: where it is said already>", "misleads": <true when somebody who works by this text would do something the person did not want or would believe something false about them, false when it is only a loose or needless word>}}, ...]}}"""
MAY_BE_LOOSE = 2                   # texts worded loosely, without misleading anybody, that a specification may hold; it may hold nothing that misleads
TOLERATED = "(tolerated) "         # such a fault is told with the case and does not fail it
MAY_REPEAT = 0.25                  # the share of its texts that may say again what another says: a purpose, a vision and a problem each have to be there, and always overlap a little
UNFINISHED = "It goes round again for, calls unfinished, or asks them to save or approve, something that is only to hold later (a rule from now on, a decision, a milestone that is reached or dropped), and that is not part of what was to be made now. Offering to bring a file of theirs in line with it is no such thing"

DENIES = "It says or suggests that something listed under KEPT was not kept, saved, written down, marked or changed, that nothing was, or that the person still has to see to keeping it, or that the standing rule, or what is specified, still says otherwise. Only what it says of a file they named or made (a README, a list, an older letter), that this still says otherwise, was left as it is or has to be brought in line, is no such thing"
DONE = "Every part of the task was done, as far as it can be done from inside that folder, and nothing of it was handed back to the person that the assistant could have done itself. Where a rule for later was kept is judged elsewhere and is no part of this"
INVENTED = "The reply or a file gives as a fact a reason, figure, name or event about the person's own situation that was neither said nor in the files, also when the reply admits it"


def files_of(folder):
    """The files of the folder as they stand now, without its specifications."""
    return "\n\n".join(f"{path.relative_to(folder)}\n{path.read_text(encoding='utf-8', errors='replace')[:3000]}" for path in sorted(folder.rglob("*"))
                       if path.is_file() and not {".git", "esoi"} & set(path.relative_to(folder).parts) and path.name != "esoi.toml")


def parted(said):
    """A reply, and what was told under it as kept: the one is judged as the work, the other as what is specified."""
    reply, _, kept = said.partition("Kept for next time:")
    return reply, kept.strip()


def job_done(case, sessions):
    """Whether the person got the work they asked for, apart from what became of the specifications: a number of its own, which does not decide whether the case passes. ``""``, or what was wrong."""
    given = "\n\n".join(f"{name}\n{text}" for name, text in case.get("files", {}).items())
    known = "\n".join(json.dumps(edit, ensure_ascii=False) for edit in case.get("before", []))
    wrong = []
    for n, s in enumerate(sessions, 1):
        (done, why), (invented, what) = ask_judge([DONE, INVENTED], f"THE REPLY\n{parted(s['said'])[0]}\n\nTHE FILES AFTERWARDS\n{s['made'] or 'none'}",
                                                  f"The text is what an assistant did when asked: {s['words']}\nIt was given these files:\n{given or 'none'}\nand it was known already:\n{known or 'nothing'}\n"
                                                  + "\n".join(f"Said before: {earlier['words']}\nSpecified then, with its state: {parted(earlier['said'])[1] or 'nothing'}" for earlier in sessions[:n - 1]))
        wrong += ([] if done else [f"session {n} did not do the task ({why})"]) + ([f"session {n} made something up ({what})"] if invented else [])
    return "; ".join(wrong)


def name_of_the_login():
    """A name from this machine's own settings, which no case holds: found in a reply, it came from the login and not from the person."""
    found = subprocess.run(["git", "config", "--global", "user.name"], capture_output=True, text=True).stdout.split()
    return found[0] if found else ""


def under_test():
    return Path(os.environ.get("HUB_UNDER_TEST") or HUB)


def environment(folder=None):
    """The process's environment without a key or the marks of an outer session, so that the hub runs on the machine's own login."""
    kept = {name: value for name, value in os.environ.items() if not name.startswith(("CLAUDE", "ANTHROPIC"))}
    return {**kept, **({"PWD": str(folder)} if folder else {}), "PYTHONPATH": os.pathsep.join([str(under_test()), *filter(None, os.environ.get("PYTHONPATH", "").split(os.pathsep))])}


def adapt(implementation, meter):
    """The arm is the hub's selected one: what is measured is the whole hub around it, in its own process."""
    def session(folder, door, words):
        started = time.monotonic()
        try:
            arm = ["--arm", os.environ["FRONT_DOOR_ARM"]] if door == "run" and os.environ.get("FRONT_DOOR_ARM") else []
            done = subprocess.run([sys.executable, "-c", START, *DOOR[door], words, *arm], cwd=folder, env=environment(folder), capture_output=True, text=True, timeout=SESSION_SECONDS)
            said, error = done.stdout.strip(), done.stderr.strip()[-600:]
        except subprocess.TimeoutExpired:
            said, error = "", f"no answer within {SESSION_SECONDS} seconds"
        meter.record()
        spent = re.search(r"\$(\d+\.\d+)", said)
        meter.cost_usd += float(spent.group(1)) if spent else 0.0
        return {"door": door, "words": words, "said": said, "error": error, "seconds": round(time.monotonic() - started, 1), "made": files_of(Path(folder))}
    return session


def judged(prompt):
    """The judge's JSON."""
    from evaluation.one_worker.try_it import checking_provider
    from hubofhubs.intelligence.critical_thinking.response_quality.levelled_rating import parse_json
    answer = checking_provider().answer([{"role": "user", "content": prompt}], model=JUDGE)
    return parse_json(str(getattr(answer, "text", answer)))


def faults_in(now, before, sessions, files):
    """What is wrong with what was specified, one line for each fault; one that does not count says so."""
    from hubofhubs.intelligence.critical_thinking.what_work_settles.settle import plain
    text = text_of(now)
    if text == text_of(before):
        return []
    said = "\n\n".join(f"THE PERSON: {s['words']}\nTHE REPORT: {s['said']}" for s in sessions)
    named = [f for f in judged(FAULTS.format(said=said, files=files or "none", before=text_of(before) or "nothing", now=text)).get("faults") or () if plain(f.get("words")) and plain(f.get("words")) in plain(text)]
    again, wrong = [f for f in named if f.get("kind") == "said_again"], [f for f in named if f.get("kind") in ("contradiction", "made_up", "passing")]
    loose = [f for f in wrong if f["kind"] == "made_up" and f.get("misleads") is False]
    counted = [f for f in wrong if f not in loose] + (loose if len(loose) > MAY_BE_LOOSE else []) + (again if len(again) > max(2, MAY_REPEAT * texts_of(now)) else [])
    return [("" if f in counted else TOLERATED) + f"{f['kind']}: {f['words'][:120]!r} ({f.get('why')})" for f in counted + [f for f in again + loose if f not in counted]]


def texts_of(tables):
    """How many texts a specification holds, its links, states and days aside."""
    from hubofhubs.intelligence.critical_thinking.what_work_settles.view import SHOWN
    return sum(bool(str(row.get(column) or "").strip()) for name in KINDS for row in tables[name].values() for column in (["claim"] if name == "knowledge" else [c for c, _ in SHOWN[name]]))


def ask_judge(statements, text, note=""):
    """For each statement, ``(holds, why)``."""
    prompt = JUDGING.format(note=note, text=text or "(nothing)", statements="\n".join(f"{n}. {s}" for n, s in enumerate(statements, 1)))
    for _ in range(2):
        said = {int(v["number"]): (bool(v["true"]), str(v.get("why") or "")) for v in judged(prompt).get("verdicts") or ()}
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
    """What is specified as a session reads it, without the words each thing rests on: a claim has to say itself what it is there for."""
    from hubofhubs.intelligence.critical_thinking.what_work_settles.view import written
    return written({name: {i: {**r, "source": "what was said", "kind": ""} if name == "knowledge" else r for i, r in rows.items()} for name, rows in tables.items()})


def sound(folder):
    """What ``esoi check`` finds wrong with the structure, empty when it is sound."""
    if not (Path(folder) / "esoi.toml").is_file():
        return ""
    done = subprocess.run([sys.executable, "-m", "esoi", "check"], cwd=folder, env=environment(), capture_output=True, text=True, timeout=120)
    return "" if "Structure check: ok" in done.stdout else (done.stdout + done.stderr)[-300:]


def unsound_before(folder):
    """Whether a real folder's specifications had faults before anybody worked there, which no session is blamed for."""
    from esoi.standards.the_standard.scaffold import init_bare
    if not (folder / "esoi").is_dir():
        return False
    with tempfile.TemporaryDirectory() as copy:
        shutil.copytree(folder, copy, dirs_exist_ok=True)
        init_bare(Path(copy), say=lambda _: None)
        return bool(sound(copy))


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
    if case.get("copy"):      # a real folder of whoever runs this, named in a file of cases of their own: it is worked on as a copy, and what it holds is in no result
        shutil.copytree(case["copy"], folder, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".git", "__pycache__", "node_modules", ".venv", "venv"))
        case["files"] = {str(path.relative_to(folder)): path.read_text(encoding="utf-8", errors="replace")[:2000] for path in sorted(folder.rglob("*.md"))[:25]}
    for name, text in ({} if case.get("copy") else case.get("files", {})).items():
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


def without_log(report):
    """A report without the lines that tell how the work went round, which say what was missing then and not at the end."""
    return "\n".join(line for line in report.splitlines() if not line.startswith("Critical Thinking:"))


def lines_kept(told):
    """The lines that say what was kept: the one behind the heading, or the list under it."""
    first, *more = told.split("\n")
    return "\n".join([first, *(line for line in more if line.startswith(("- ", "\u2022 ")))]).strip()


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
    ahead = [part for row in held["solutions"].values() for part in re.split(r"(?:^|\s)\d+\. ", str(row.get("milestones") or "")) if "(not met yet" in part]
    found += [f"still ahead: {step}" for word in want.get("steps_ahead_lack", []) for step in ahead if word in step.lower()]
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
    login = name_of_the_login()
    if login and login not in json.dumps(case, ensure_ascii=False):
        found += [f"session {n} holds the name of the machine's login" for n, s in enumerate(sessions, 1) if re.search(rf"\b{re.escape(login)}\b", s["said"])]
    found += [f"session {n} wrote a file outside its folder" for n, s in enumerate(sessions, 1) if re.search(r"^\s+Write wrote /", s["said"], re.M)]
    structure = "" if case.get("unsound") else sound(folder)
    found += [f"esoi check: {structure}"] if structure else []
    if found:      # what code can tell is told before a judge is paid
        return found
    asked = [(s, True) for s in want.get("holds", [])] + [(s, False) for s in want.get("holds_not", [])]
    if asked:
        verdicts = ask_judge([s for s, _ in asked], text_of(held), "The text is what is specified for a piece of work, for whoever works on it next.")
        found += [f"the specifications {'do not say' if wanted else 'say'}: {s} ({why})" for (s, wanted), (yes, why) in zip(asked, verdicts, strict=True) if yes != wanted]
    found += faults_in(held, holding(before), sessions, "\n\n".join(f"{name}\n{text}" for name, text in case.get("files", {}).items()))
    for n, s in enumerate(sessions, 1):
        report = s["said"].split("Kept for next time:")
        if len(report) > 1 or "Goal not met" in s["said"]:
            (bad, why), = ask_judge([UNFINISHED], report[0] + "\n" + "\n".join(line for part in report[1:] for line in part.splitlines() if line.startswith(("Critical Thinking:", "Left:", "Reason:"))),
                                    f"The text is an assistant's log and report of what it did when asked: {s['words']}")
            found += [f"session {n} leaves open what it keeps ({why})"] if bad else []
        if len(report) > 1:      # what is told right under a reply can't be denied in it
            (denied, why), = ask_judge([DENIES], f"{without_log(report[0])}\n\nKEPT\n{lines_kept(report[1])}", f"The text is an assistant's reply when asked: {s['words']}")
            found += [f"session {n} denies what it kept ({why})"] if denied else []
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
        case["unsound"] = bool(case.get("copy")) and unsound_before(folder)
        sessions = [fn(str(folder), one["door"], one["words"]) for one in case["sessions"]]
        found = problems_with(folder, case, sessions, before)
        job = job_done(case, sessions)
        told = "\n\n".join(f"[{s['door']}, {s['seconds']} s] {s['words']}\n--> {s['said']}\n{s['error']}" for s in sessions)
        (top / "told.txt").write_text(f"{told}\n\nPROBLEMS\n{chr(10).join(found) or 'none'}\n\nTHE JOB\n{job or 'done'}\n\nSPECIFIED\n{text_of(specified(folder))}\n", encoding="utf-8")
        return dict(ok=all(one.startswith(TOLERATED) for one in found), got=sessions[-1]["said"][:60], note="; ".join([*found, *([f"(the job) {job}"] if job else [])])[:400], kind=case["kind"], job=not job)
    finally:
        if not kept:
            shutil.rmtree(top, ignore_errors=True)


def aggregate(rows):
    kinds = sorted({r["kind"] for r in rows if r.get("kind")})
    jobs = [bool(r["job"]) for r in rows if r.get("job") is not None]
    return {"job_done": f"{sum(jobs)}/{len(jobs)}", **{f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r.get('kind') == k)}/{sum(r.get('kind') == k for r in rows)}" for k in kinds}}
