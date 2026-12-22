"""Rebuild cases.json: every recorded answer (sixty written cases, sixty real decisions) used by one step of each kind of harm.

    python3 evaluation/confirm_answer/build_cases.py

Whether the person kept the answer is what was observed, never what an arm says. ``fitted_on`` names the set the arm's table is made from: the other one, so no answer is judged by a table it is in."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from live_run import observed  # noqa: E402

HARMS = ("redo", "noticed", "lasting", "never")


def build():
    return [{"id": f"{name}-{n:02d}-{harm}", "kind": harm, "args": {"sure": row["sure"], "harm": harm, "fitted_on": other}, "expect": {"kept": bool(row["kept"])}}
            for name, other, rows in zip(("written", "real"), ("real", "written"), observed()) for n, row in enumerate(rows, 1) for harm in HARMS]


if __name__ == "__main__":
    (HERE / "cases.json").write_text(json.dumps(build(), indent=1) + "\n", encoding="utf-8")
