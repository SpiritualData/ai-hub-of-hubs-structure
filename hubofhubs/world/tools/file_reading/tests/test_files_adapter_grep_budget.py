"""grep stays bounded on a huge tree: a time budget, a file cap, a focus directory, the consumer's skip folders (all given as settings data)."""
from __future__ import annotations

from hubofhubs.world.tools.file_reading.files_adapter import FileReadingSettings, FilesAdapter


def build(tmp_path, **settings):
    (tmp_path / "work").mkdir()
    (tmp_path / "work" / "a.md").write_text("registration deadline\n")
    (tmp_path / "bulk").mkdir()
    for i in range(30):
        (tmp_path / "bulk" / f"f{i}.md").write_text("registration noise\n")
    return FilesAdapter(str(tmp_path), settings=FileReadingSettings(**settings))


def test_zero_budget_returns_partial_with_a_note(tmp_path):
    adapter = build(tmp_path, grep_budget_seconds=0.000001)
    obs = adapter.grep("registration")
    assert obs.kind == "grep" and "stopped early" in obs.text


def test_file_cap_stops_the_walk(tmp_path):
    adapter = build(tmp_path, grep_max_files=5)
    obs = adapter.grep("registration", max_hits=100)
    assert len(obs.hits) <= 5 and "file cap" in obs.text


def test_focus_directory_is_searched_first(tmp_path, monkeypatch):
    adapter = build(tmp_path)
    monkeypatch.chdir(tmp_path / "work")
    obs = adapter.grep("registration")
    assert [h["rel_path"] for h in obs.hits] == ["work/a.md"]
    # Nothing in the focus directory: widen to the whole root.
    obs = adapter.grep("noise", max_hits=3)
    assert len(obs.hits) == 3 and all(h["rel_path"].startswith("bulk/") for h in obs.hits)


def test_the_consumers_skip_dirs_are_never_searched(tmp_path):
    adapter = build(tmp_path, skip_dirs_extra=("bulk",))
    obs = adapter.grep("registration", max_hits=100)
    assert [h["rel_path"] for h in obs.hits] == ["work/a.md"]


def test_a_cut_search_names_what_was_not_searched_and_says_it_is_not_proof_of_absence(tmp_path, caplog):
    adapter = build(tmp_path, grep_max_files=3)
    with caplog.at_level("WARNING"):
        obs = adapter.grep("registration", max_hits=100)
    assert "NOT evidence that the pattern is absent" in obs.text and "Not searched:" in obs.text and "bulk/" in obs.text
    assert all(getattr(r, "in_transcript", True) is False for r in caplog.records if "stopped early" in r.getMessage())      # the log line is for the file, never the screen


def test_non_positive_settings_fall_back_to_the_defaults():
    settings = FileReadingSettings(grep_budget_seconds=0, grep_max_files=-1)
    assert settings.budget() == 20.0 and settings.max_files() == 20000
