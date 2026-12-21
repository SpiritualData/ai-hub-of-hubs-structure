"""Scores an edit-files-as-asked arm on real past edits: the instruction names a change to one file, the check is the file afterwards.

Each case is one past commit of this repository that changed one file by a few lines (``build_cases.py``). A fresh temporary folder holds the file as it was
before the commit; the arm gets the generated instruction and that folder as its writable root. Pass = the file now equals the commit's file, byte for byte
apart from the final newline (so a wrong place, a lost or changed line, a reflowed paragraph and a reply that edits nothing all fail). Tokens and cost
come from the arm's meter. The instruction states the new lines, so the metric sees whether the edit is applied correctly, not whether the arm chose the
right change.
"""
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

GOAL = "{instruction}\n\nThe file is {name} in the current folder. Edit only that file."


def same(a, b):
    return a.rstrip("\n") == b.rstrip("\n")


def score_case(fn, case):
    root = Path(tempfile.mkdtemp(prefix="file_edit_apply_"))
    try:
        target = root / case["name"]
        target.write_text(case["before"], encoding="utf-8")
        result = fn("edit", dict(root=str(root), name=case["name"], goal=GOAL.format(instruction=case["instruction"], name=case["name"]), case=case))
        now = target.read_text(encoding="utf-8")
        ok = same(now, case["after"])
        others = sorted(p.name for p in root.iterdir() if p.name != case["name"])
        if others:
            ok = False
        note = "" if ok else (getattr(result, "error", None) or ("other files written: " + ", ".join(others) if others else "the file differs from the commit's file"))
        return dict(ok=ok, got=("equal to the commit's file" if ok else ("unchanged" if now == case["before"] else "edited but differs"))[:60], note=str(note)[:120])
    finally:
        shutil.rmtree(root, ignore_errors=True)
