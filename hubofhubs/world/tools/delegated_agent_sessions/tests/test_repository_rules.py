"""A repository's own rules around a session: given before it writes, and what is owed named before it reports."""
import json
import subprocess

import pytest

from hubofhubs.world.tools.delegated_agent_sessions import repository_rules

pytest.importorskip("esoi.optimization.provide_measuring_solutions.measuring.screen_quality.records")


@pytest.fixture
def repo(tmp_path):
    files = {"screens/settings.json": json.dumps({"draws": "<"}), "src/Card.tsx": "<Card>\n",
             "docs/standards/rated.md": "# Rated\n\n**Tags:** design\n**Paths:** src/**/*.tsx\n**Rule:** Rate every sheet before it is done.\n**Check:** rated:screens => Rate the screen.\n",
             "docs/standards/tags.csv": "tag,mitigates,meaning,keywords\ndesign,p,Risk of a sheet nobody understands,sheet;screen\n"}
    for name, text in files.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)
    for args in (["init", "-q"], ["add", "."], ["-c", "user.name=a", "-c", "user.email=a@example.com", "commit", "-qm", "a"]):
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True)
    return tmp_path


def test_the_rules_of_the_task_are_given_and_a_new_screen_owes_a_rating(repo):
    assert "Rate every sheet" in repository_rules.rules_before("add a settings sheet to the screen", str(repo))
    (repo / "src/Sheet.tsx").write_text("<Sheet>\n")
    assert "is new and draws" in repository_rules.owed_after(str(repo), ["src/Sheet.tsx"])[0]


def test_a_folder_with_no_standards_gives_nothing(tmp_path):
    (tmp_path / "a.md").write_text("text")
    assert repository_rules.rules_before("add a sheet", str(tmp_path)) == "" and repository_rules.owed_after(str(tmp_path), ["a.md", "gone.md"]) == []


def test_every_session_type_reads_the_rules_in_the_one_frame_they_build(repo):
    from hubofhubs.world.tools.delegated_agent_sessions.hub_frame import build_frame
    assert "Standards this task is likely to meet" in build_frame("add a settings sheet to the screen", "", str(repo)).text
    assert "Standards this task is likely to meet" in build_frame("add a settings sheet to the screen", "", str(repo), stable=True).text
    assert "Standards this task is likely to meet" not in build_frame("fix the invoice total", "", str(repo)).text
