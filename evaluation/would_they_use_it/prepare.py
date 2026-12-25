"""Make the folder the reviewers work in: ``python prepare.py DIR [--commit REF] [--esoi PATH] [--allow-claude-cli] [--ids P-001 ...]``. It calls no model and calls no paid service.

DIR gets ``how_to_review.md``, ``people/ID.json`` (only who they are: no tier, no bar, no other person), a copy of the repository for each (``repo-ID``), a work folder (``work-ID``), one
environment (``venv``; installing needs the network) and a command for each, ``run-ID``, which drops every variable but the few a shell needs, so no vendor key reaches AHOHS.

The copies leave out this metric and every line that names it, so a reviewer is never told what is hoped for. AHOHS can answer only through a model: with ``--allow-claude-cli`` the reviewers can
use the logged in Claude CLI, which spends the plan's allowance. Without it no model can be reached. Decide this before the first review and keep it: ``version.txt`` records it."""
from __future__ import annotations

import argparse
import csv
import io
import json
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path
from typing import Iterable

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
HIDDEN = ("would_they_use_it", "would-they-use", "would they use")


def strip(copy: Path) -> None:
    """Take this metric out of a copy: its folder, the rows of a table that name it and the lines of a page that name it."""
    shutil.rmtree(copy / "evaluation" / "would_they_use_it", ignore_errors=True)
    names = lambda text: any(word in text.lower() for word in HIDDEN)
    for path in [*copy.rglob("*.csv"), *copy.rglob("*.md"), *copy.rglob("*.toml")]:
        text = path.read_text(encoding="utf-8", errors="replace")
        if not names(text):
            continue
        if path.suffix == ".csv":
            out = io.StringIO()
            csv.writer(out, lineterminator="\n").writerows(row for row in csv.reader(io.StringIO(text)) if not names(",".join(row)))
            path.write_text(out.getvalue(), encoding="utf-8")
        else:
            path.write_text("".join(line for line in text.splitlines(keepends=True) if not names(line)), encoding="utf-8")


def command(folder: Path, identifier: str, claude: bool) -> None:
    path = folder / f"run-{identifier}"
    extra = f":{folder / 'bin'}" if claude else ""
    path.write_text(f'#!/bin/sh\nexec env -i HOME="$HOME" LANG="${{LANG:-C.UTF-8}}" PATH="{folder / "venv" / "bin"}{extra}:/usr/bin:/bin" PYTHONPATH="{folder / ("repo-" + identifier)}" "$@"\n', encoding="utf-8")
    path.chmod(0o755)


def prepare(folder: Path, commit: str, ids: Iterable[str], claude: bool, esoi: str = "", install: bool = True) -> None:
    folder = folder.resolve()
    if folder == REPO or REPO in folder.parents:
        sys.exit("choose a folder outside the repository")
    cases = {case["id"]: case["args"] for case in json.loads((HERE / "cases.json").read_text(encoding="utf-8")) if case["kind"] == "perspective"}
    version = subprocess.run(["git", "-C", str(REPO), "rev-parse", "--short", commit], check=True, capture_output=True, text=True).stdout.strip()
    archive = subprocess.run(["git", "-C", str(REPO), "archive", version], check=True, capture_output=True).stdout
    (folder / "people").mkdir(parents=True, exist_ok=False)
    shutil.copy(HERE / "how_to_review.md", folder)
    wanted = list(ids) or sorted(cases)
    for identifier in wanted:
        (folder / "people" / f"{identifier}.json").write_text(json.dumps(cases[identifier], indent=1) + "\n", encoding="utf-8")
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(folder / f"repo-{identifier}", filter="data")
        strip(folder / f"repo-{identifier}")
        (folder / f"work-{identifier}").mkdir()
        command(folder, identifier, claude)
    if claude:
        found = shutil.which("claude")
        if not found:
            sys.exit("--allow-claude-cli: no claude program on PATH")
        (folder / "bin").mkdir()
        (folder / "bin" / "claude").symlink_to(found)
    if install:
        subprocess.run([sys.executable, "-m", "venv", str(folder / "venv")], check=True)
        pip = [str(folder / "venv" / "bin" / "pip"), "install", "--quiet"]
        subprocess.run([*pip, str(folder / f"repo-{wanted[0]}")], check=True)
        if esoi:
            subprocess.run([*pip, "--force-reinstall", "--no-deps", esoi], check=True)
    (folder / "version.txt").write_text(f"{version}{'+claude-cli' if claude else '+no-model'}{'+local-esoi' if esoi else ''}\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--commit", default="HEAD")
    parser.add_argument("--ids", nargs="*", default=[])
    parser.add_argument("--esoi", default="", help="install this ESOI checkout in place of the pinned release")
    parser.add_argument("--allow-claude-cli", action="store_true")
    parser.add_argument("--no-install", action="store_true")
    args = parser.parse_args()
    prepare(args.folder, args.commit, args.ids, args.allow_claude_cli, args.esoi, not args.no_install)
