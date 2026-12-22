"""docs/tutorials/assemble-and-run-your-first-seat.md is run, so it cannot rot."""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from support import ROOT  # noqa: E402


def test_the_tutorial_runs_and_prints_what_it_says(monkeypatch):
    for name in ("GEMINI_API_KEY", "GOOGLE_API_KEY", "GOOGLE_AI_API_KEY"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("PATH", "")      # no Claude CLI on the path: the default search arm (claude_login) needs the CLI, so the first line lists what is pending
    text = (ROOT / "docs" / "tutorials" / "assemble-and-run-your-first-seat.md").read_text()
    code = "\n".join(re.findall(r"```python\n(.*?)```", text, re.S))
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(code, "tutorial", "exec"), {"__name__": "tutorial"})
    lines = out.getvalue().splitlines()
    assert "search-the-web" in lines[0] and "edit-files-as-asked" in lines[0] and "call-a-vendors-model" in lines[0]
    assert lines[1].startswith("[Card(id='first'") and lines[2] == "1"
    assert " -> " in lines[3] and "(layer: hubofhubs default" in lines[3]      # the first reason: a seat, its arm and the layer that chose it
    assert lines[4].startswith("[Card(id='first'")
    assert "install Claude Code" in lines[5] and lines[5].startswith("(")
