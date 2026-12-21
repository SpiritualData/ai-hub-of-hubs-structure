"""StrReplaceEditRunner: the exact string replacement format of Claude Code's Edit tool, one call, through the write boundary.

Covers the rule the format stands on (an old_string that does not occur exactly once refuses the edit and leaves the file byte for byte as it was, then one retry is
shown the count), the allow-list, a long file edited without being sent back whole, and the format being fixed whatever the file size. Offline: a scripted provider.
"""
from __future__ import annotations

import json

import pytest

from act_support import DirectoryWriter, FixedTiers
from hubofhubs.world.tools.file_editing import str_replace_format
from hubofhubs.world.tools.file_editing.str_replace_edit import StrReplaceEditRunner
from test_act_fast_edit import LONG_CODE, SHORT_DOC, ScriptedProvider


@pytest.fixture
def corpus(tmp_path):
    root = tmp_path / "corpus"
    (root / "docs").mkdir(parents=True)
    (root / "docs" / "notes.md").write_text(SHORT_DOC)
    (root / "app.py").write_text(LONG_CODE)
    return root


def make_runner(corpus, tmp_path, replies, **kwargs):
    provider = ScriptedProvider(replies)
    writer = DirectoryWriter(str(corpus), backup_dir=str(tmp_path / "backups"))
    return StrReplaceEditRunner(provider=provider, writer=writer, registry=FixedTiers(), **kwargs), provider


def edits(*pairs, path=None):
    return json.dumps([dict(({"path": path} if path else {}), old_string=o, new_string=n) for o, n in pairs])


def test_a_short_file_is_edited_by_replacement_not_rewritten(corpus, tmp_path):
    runner, provider = make_runner(corpus, tmp_path, [edits(("paused pending review", "active"))])
    res = runner.run_goal(goal="Update docs/notes.md so the status reads active", brief="")
    assert res.met is True
    assert (corpus / "docs" / "notes.md").read_text() == SHORT_DOC.replace("paused pending review", "active")
    assert "old_string" in (provider.systems[0] or "") and "COMPLETE new content" not in (provider.systems[0] or "")


def test_a_long_file_uses_the_same_format(corpus, tmp_path):
    runner, provider = make_runner(corpus, tmp_path, [edits(("wait = 1\n", "wait = 2 ** i\n"))])
    res = runner.run_goal(goal="make the retry backoff in app.py exponential", brief="")
    assert res.met is True and "wait = 2 ** i" in (corpus / "app.py").read_text()


def test_an_old_string_that_is_not_unique_leaves_the_file_unchanged_then_retries_with_the_count(corpus, tmp_path):
    before = (corpus / "app.py").read_text()
    runner, provider = make_runner(corpus, tmp_path, [edits(("# filler line 1", "x")), edits(("wait = 1\n", "wait = 3\n"))])
    res = runner.run_goal(goal="change the wait in app.py", brief="")
    assert "occurs" in provider.prompts[1] and "exactly once" in provider.prompts[1]
    assert res.met is True and (corpus / "app.py").read_text() == before.replace("wait = 1\n", "wait = 3\n")


def test_an_old_string_that_is_missing_changes_nothing(corpus, tmp_path):
    before = (corpus / "docs" / "notes.md").read_text()
    runner, _ = make_runner(corpus, tmp_path, [edits(("not in the file", "x")), edits(("also not there", "y"))])
    res = runner.run_goal(goal="Update docs/notes.md", brief="")
    assert res.met is False and (corpus / "docs" / "notes.md").read_text() == before


def test_a_file_that_was_not_given_is_refused(corpus, tmp_path):
    other = corpus / "docs" / "other.md"
    other.write_text("untouched\n")
    runner, _ = make_runner(corpus, tmp_path, [edits(("untouched", "HIJACKED"), path="docs/other.md")] * 2)
    res = runner.run_goal(goal="Update docs/notes.md", brief="")
    assert res.met is False and other.read_text() == "untouched\n"


def test_apply_edits_composes_several_edits_in_one_file_and_drops_a_broken_chain():
    files = {"a.txt": "one\ntwo\nthree\n"}
    got, failures = str_replace_format.apply_edits(edits(("one", "1"), ("three", "3")), files)
    assert got == {"a.txt": "1\ntwo\n3\n"} and not failures
    got, failures = str_replace_format.apply_edits(edits(("one", "1"), ("four", "4")), files)
    assert got == {} and len(failures) == 1


def test_a_reply_that_is_not_a_list_is_a_failure_not_a_crash():
    got, failures = str_replace_format.apply_edits("I changed it.", {"a.txt": "x"})
    assert got == {} and "JSON list" in failures[0]
