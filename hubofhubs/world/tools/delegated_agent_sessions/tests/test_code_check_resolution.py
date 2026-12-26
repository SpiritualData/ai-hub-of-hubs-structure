"""The after-run code check calls a file missing or a figure unsupported only when it cannot account for it: it looks where the goal and the text point, and it does not
resume a session for a total it cannot check. Each test fails on the check as it was before (a path judged only against the working folder, every figure absent from a source
listed as certain). Free: no model call."""
from pathlib import Path

from hubofhubs.world.tools.delegated_agent_sessions.native_runner import worth_resuming
from hubofhubs.world.tools.delegated_agent_sessions.code_check import COULD_NOT_VERIFY, NO_SOURCE, NOT_IN_FOLDER, unsupported


def make(root: Path, files):
    for name, text in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")
    return str(root)


def test_a_path_relative_to_a_folder_the_goal_names_is_found(tmp_path):
    root = make(tmp_path, {"corpus/logs/ship/2025-01.md": "voyage 12 carried 40 t", "answers.md": "Source: logs/ship/2025-01.md"})
    goal = "Paths are relative to the corpus folder."
    assert unsupported(root, ["answers.md"], goal=goal) == []
    assert unsupported(root, ["answers.md"]) != []                    # with no word about where paths start, the check cannot know and says so


def test_a_base_folder_the_deliverable_itself_states_is_used(tmp_path):
    root = make(tmp_path, {"data/ports/a/q1.md": "tally 15", "report.md": "All paths below are under data/ports.\nSee a/q1.md"})
    assert unsupported(root, ["report.md"]) == []


def test_a_file_that_exists_nowhere_is_still_a_finding(tmp_path):
    root = make(tmp_path, {"corpus/real.md": "text", "answers.md": "See logs/ghost/2025-01.md and corpus/real.md"})
    assert unsupported(root, ["answers.md"], goal="Paths are relative to corpus.") == [f"answers.md: names the file logs/ghost/2025-01.md, which {NOT_IN_FOLDER}"]


def test_a_path_under_another_root_the_goal_names_is_not_missing(tmp_path):
    other = tmp_path / "other"
    make(other, {"pkg/records/solutions.csv": "id\n1\n"})
    work = tmp_path / "work"
    work.mkdir()
    root = make(work, {"diag.txt": "read pkg/records/solutions.csv and " + str(other / "pkg/records/solutions.csv")})
    assert unsupported(root, ["diag.txt"]) != []                                                  # without the goal the places are unknown
    assert unsupported(root, ["diag.txt"], goal=f"Check the records under {other}. Change nothing there.") == []
    assert unsupported(root, ["diag.txt"], roots=[str(other)]) == []                              # a caller that gave the session the folder says so as well


def test_a_file_past_the_walk_cap_is_found_from_the_root_or_the_writing_file_folder(tmp_path, monkeypatch):
    from hubofhubs.world.tools.delegated_agent_sessions import solution_loop
    root = make(tmp_path, {"a.md": "x", "b.md": "x", "content/news/issues/12a.md": "draft", "growth/launch/ai_driven/nudges.py": "pass",
                           "growth/GOALS.md": "Draft file: content/news/issues/12a.md", "growth/launch/SYNC.md": "script ai_driven/nudges.py",
                           "growth/OTHER.md": "see ghost/never.md"})
    real_walk = solution_loop.walk
    monkeypatch.setattr(solution_loop, "walk", lambda r, limit=2, skip=(): real_walk(r, limit=2, skip=skip))   # a large corpus: deep files are cut off
    assert unsupported(root, ["growth/GOALS.md", "growth/launch/SYNC.md"]) == []
    assert unsupported(root, ["growth/OTHER.md"]) == [f"growth/OTHER.md: names the file ghost/never.md, which {NOT_IN_FOLDER}"]


def test_a_pattern_fragment_is_not_a_file(tmp_path):
    root = make(tmp_path, {"a.md": "x", "r.md": "The files match `*-tally.md` in each port."})
    assert unsupported(root, ["r.md"]) == []


def test_a_total_that_shows_its_working_is_not_listed(tmp_path):
    root = make(tmp_path, {"src.md": "voyage 11: 4400\nvoyage 12: 5500", "out.md": "Total timber: 4400 + 5500 + 7700 = 17600"})
    assert unsupported(root, ["out.md"]) == []


def test_a_total_with_no_working_says_could_not_verify_and_the_session_is_not_resumed(tmp_path):
    root = make(tmp_path, {"src.md": "voyage 11: 4400", "out.md": "Q1 answer: 19950"})
    found = unsupported(root, ["out.md"], goal="What is the total tonnage of all voyages?")
    assert found and all(COULD_NOT_VERIFY in x and NO_SOURCE not in x for x in found)
    assert worth_resuming(root, found) == [] and worth_resuming(root, found, "named_files") == []
    assert worth_resuming(root, found, "always") == found                                         # a caller may still ask for every finding


def test_a_plain_figure_in_no_source_is_still_certain_when_nothing_asked_for_a_calculation(tmp_path):
    root = make(tmp_path, {"src.md": "the gate opens at 0800", "out.md": "The gate code is 7731."})
    found = unsupported(root, ["out.md"], goal="Write the gate details.")
    assert found == [f"out.md: the figure 7731 {NO_SOURCE}"] and worth_resuming(root, found) == found


def test_a_dot_folder_and_a_parent_relative_path_are_found(tmp_path):
    """``.github/x.md`` under a root the text names keeps its leading dot (the check used to strip it and look for ``github/x.md``), and ``../repo/x.md`` is read from the
    written file's own folder (quest_app_downloads/QUEST_SYNC.md, 2026-12-01: both real files were called missing)."""
    repo = tmp_path / "product" / "repo"
    make(repo, {".github/EAS_CI_CD_SETUP.md": "runbook", ".maestro/flow.yaml": "flow"})
    root = make(tmp_path, {"downloads/SYNC.md": f"App repo: {repo}\nSee .github/EAS_CI_CD_SETUP.md and .maestro/flow.yaml, also ../product/repo/.github/EAS_CI_CD_SETUP.md"})
    assert unsupported(root, ["downloads/SYNC.md"]) == []


def test_a_pulled_block_is_not_the_sessions_text(tmp_path):
    """A synced managed block is overwritten from the remote record on every pull and no session can edit it, so its names and figures are no finding; the same name outside it still is."""
    pulled = "<!-- SYNC:MANAGED:notes START -->\n- note: see .eas/workflows/e2e-android.yml, 4,321 runs\n<!-- SYNC:MANAGED:notes END -->\n"
    root = make(tmp_path, {"SYNC.md": pulled})
    assert unsupported(root, ["SYNC.md"]) == []
    root = make(tmp_path, {"SYNC.md": pulled + "My line: see .eas/workflows/e2e-android.yml\n"})
    assert unsupported(root, ["SYNC.md"]) == [f"SYNC.md: names the file .eas/workflows/e2e-android.yml, which {NOT_IN_FOLDER}"]


def test_a_figure_the_person_gave_is_no_unsourced_figure(tmp_path):
    from hubofhubs.world.tools.delegated_agent_sessions.code_check import unsupported
    (tmp_path / "notice.md").write_text("The boiler is serviced on Tuesday 12 January, 9:00 to 11:00. The water is 58 degrees.\n", encoding="utf-8")
    found = unsupported(str(tmp_path), ["notice.md"], goal="Write notice.md: the boiler is serviced on Tuesday 12 January, 9 to 11.")
    assert len(found) == 1 and "58" in found[0]
