"""Next Milestone: with no objectives given it reads the chain from a real ESOI project's own structure (one keyed milestone, built by ``esoi init``), and
with objectives given it behaves exactly as the rolled-up arm."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5]))
from esoi.structure.intent_registry import config as config_module, milestones as ms, rowedit  # noqa: E402
from esoi.understanding.the_standard.scaffold import init as scaffold_init  # noqa: E402

from hubofhubs.intelligence.higher_mind.objectives.next_milestone import NextMilestone  # noqa: E402

TREE = [{"id": "trip", "title": "Walk the coastal path", "done_when": [{"text": "the walk is finished", "met": False}]}]


def project(tmp_path):
    scaffold_init(tmp_path, "demo", say=lambda *a: None)
    config = config_module.load(tmp_path)
    milestone = ms.Milestone("ships", "Ship the first greeting", (ms.MetricRef("greeting-pass-rate", "tier", "2"),), "", "2026-06-01", "", "")
    found = rowedit.locate(config, "greet-a-person")
    rowedit.edit_row(found.folder, found.name, found.key, "greet-a-person", ms.columns_of([milestone]))
    return tmp_path


def test_with_no_objectives_it_reads_the_next_milestone_from_the_structure(tmp_path):
    arm = NextMilestone(root=project(tmp_path))
    rows = arm.current()
    assert rows and rows[0]["id"] == "greet-a-person#ships"
    assert rows[0]["title"] == "Ship the first greeting"
    assert rows[0]["next_target"] == "2026-06-01"
    assert rows[0]["state"] == "in progress" and rows[0]["latest_work"] == ""


def test_latest_work_and_artifacts_are_carried_once_logged(tmp_path):
    root = project(tmp_path)
    config = config_module.load(root)
    from esoi.structure.intent_registry import milestone_work
    found = rowedit.locate(config, "greet-a-person")
    milestone_work.write(found.folder, "greet-a-person#ships", "ai", "Wrote the greeting function.", "demo/greet.py")
    rows = NextMilestone(root=root).current()
    assert rows[0]["latest_work"] == "Wrote the greeting function." and rows[0]["latest_artifacts"] == "demo/greet.py"


def test_a_met_milestone_is_not_the_next_one(tmp_path):
    root = project(tmp_path)
    config = config_module.load(root)
    met = ms.Milestone("ships", "Ship the first greeting", (ms.MetricRef("greeting-pass-rate", "tier", "2"),), "2026-01-01", "2026-06-01", "", "")
    found = rowedit.locate(config, "greet-a-person")
    rowedit.edit_row(found.folder, found.name, found.key, "greet-a-person", ms.columns_of([met]))
    assert "greet-a-person#ships" not in [r["id"] for r in NextMilestone(root=root).current()]


def test_a_bad_subject_reads_as_no_chain(tmp_path):
    root = project(tmp_path)
    assert NextMilestone(root=root, subject="not-a-real-solution-id").current() == []


def test_with_objectives_given_it_behaves_as_the_rolled_up_arm(tmp_path):
    arm = NextMilestone(root=project(tmp_path))
    assert [r["id"] for r in arm.current(objectives=TREE)] == ["trip"]
    assert arm.place("Where do I walk?", objectives=TREE)["objective"] == "trip"
