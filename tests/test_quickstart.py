"""docs/how-to/register-a-second-consumer.md is run, so it cannot rot."""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from support import ROOT  # noqa: E402


def test_the_quickstart_runs_and_prints_the_reasons():
    code = re.search(r"```python\n(.*?)```", (ROOT / "docs" / "how-to" / "register-a-second-consumer.md").read_text(), re.S).group(1)
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(code, "quickstart", "exec"), {"__name__": "quickstart"})
    lines = out.getvalue().splitlines()
    assert lines[0].startswith("[Card(id='a'") and "second consumer" in lines[0]
    assert lines[1].startswith("store-and-find-cards -> my-list-store (layer: consumer selections, package version ")
    assert lines[2].startswith("store-and-find-cards -> local_card_store (layer: hubofhubs default, package version ")
    assert not re.search(r"quest|qar", code, re.I)


def test_the_one_line_section_is_true(tmp_path):
    import hubofhubs
    text = (ROOT / "docs" / "how-to" / "register-a-second-consumer.md").read_text()
    assert "hubofhubs.assemble()" in text and "arms=" in text and "environ=os.environ" not in text
    system = hubofhubs.assemble(environ={})
    assert "store-and-find-cards" in system and "call-a-vendors-model" in system.pending and "send-model-calls-through-one-path" in system.pending      # the selected router waits for the consumer's providers
    from evaluation.plain_install import fake_claude
    assert "send-model-calls-through-one-path" in hubofhubs.assemble(arms={"call-a-vendors-model": "claude_cli"}, environ={"PATH": str(fake_claude.install(tmp_path / "bin"))})      # the program is found on the PATH of the environment given
    keyed = hubofhubs.assemble(arms={"call-a-vendors-model": "anthropic"}, environ={"ANTHROPIC_API_KEY": "not-a-real-key"})
    assert "send-model-calls-through-one-path" in keyed and "ANTHROPIC_API_KEY" in hubofhubs.assemble(arms={"call-a-vendors-model": "anthropic"}, environ={}).pending["call-a-vendors-model"]
