"""Rebuilds cases.json: real past single-file edits of this repository, each as (file before, a written instruction, file after).

    python3 evaluation/file_edit_apply/build_cases.py     # run inside a clone with the history

A case is one commit that changed exactly one file by a few lines. The file before is the commit's parent blob, the expected file is the commit's blob. The
instruction is generated from the diff, never written by hand: for each changed block it names the line just above it (verbatim), the first words of any
line to remove, and the exact new lines. So the case measures applying a stated edit correctly (finding the place, keeping everything else byte for byte),
not deciding what the edit should be.
"""
import difflib
import json
import subprocess
from pathlib import Path

COMMITS = [  # (commit, path in that commit), chosen to span file sizes (36 to 1136 lines), kinds (code, prose, toml) and one to four changed blocks
    ("ca04f9f5", "hubofhubs/api.py"), ("1760456e", "hubofhubs/body/muscle_memory/carried_out.py"), ("fdbe37f5", "hubofhubs/recall/vector_assembler.py"),
    ("6d645a9a", "esoi.toml"), ("d3d6782e", "hubofhubs/api.py"), ("51069959", "esoi/network.md"), ("b7724e60", "scripts/baseline.py"),
    ("d9ab2e27", "tests/test_import_boundary.py"), ("dc7b33f8", "CLAUDE.md"), ("61e44f1e", "hubofhubs/intelligence/mind/request_router/routing.py"),
    ("ac69d1e8", "hubofhubs/self/role_understanding/tests/test_term_grounding.py"), ("d2dec47f", "CHANGELOG.md"), ("ea275f50", "CHANGELOG.md"),
    ("2c0db797", "pyproject.toml"), ("6cff7afd", "docs/explanation/public-evidence.md"), ("7f7c5b17", "docs/how-to/refresh-the-registry.md"),
    ("6fdfb09b", "CLAUDE.md"),
]
FENCE = "`" * 3


def blob(commit, path):
    return subprocess.run(["git", "show", f"{commit}:{path}"], capture_output=True, text=True, check=True).stdout


def instruction(name, before, after):
    a, b = before.splitlines(), after.splitlines()
    parts = [f"Edit the file {name} as follows and change nothing else in it (keep every other line exactly as it is)."]
    for n, (tag, i1, i2, j1, j2) in enumerate((o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != "equal"), 1):
        anchor = f"the line `{a[i1 - 1].strip()}`" if i1 > 0 else "the start of the file"
        new = "\n".join(b[j1:j2])
        if tag == "insert":
            parts.append(f"{n}. After {anchor}, insert these lines:\n{FENCE}\n{new}\n{FENCE}")
        elif tag == "delete":
            parts.append(f"{n}. Remove the {i2 - i1} line(s) that follow {anchor}, starting with `{a[i1].strip()[:70]}`.")
        else:
            parts.append(f"{n}. Replace the {i2 - i1} line(s) that follow {anchor}, starting with `{a[i1].strip()[:70]}`, with these lines:\n{FENCE}\n{new}\n{FENCE}")
    return "\n\n".join(parts)


def main():
    cases = []
    for commit, path in COMMITS:
        before, after = blob(commit + "^", path), blob(commit, path)
        name = Path(path).name
        cases.append(dict(id=f"edit-{commit}", area=Path(path).suffix.lstrip("."), source=commit, name=name, lines=len(before.splitlines()),
                          instruction=instruction(name, before, after), before=before, after=after))
    Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1) + "\n", encoding="utf-8")
    print(f"{len(cases)} cases written")


if __name__ == "__main__":
    main()
