"""Asks and Answers against a real esoi, with no consumer code: a fixture project is made with ``esoi init``, an act is fetched, answered once with --apply, a second answer is a no-op, a stale
or foreign answer is refused, and free text is routed through an injected classifier. Everything is reached through ``hubofhubs.api`` names."""
import subprocess
import sys
from pathlib import Path

import pytest

import esoi
from hubofhubs.api import AskCarrying, EsoiQueue, FileAnswers, route_reply

ESOI_PATH = str(Path(esoi.__file__).resolve().parent.parent)


def esoi_run(root, *args):
    return subprocess.run(["env", f"PYTHONPATH={ESOI_PATH}", sys.executable, "-m", "esoi", "--config", str(root), *args], capture_output=True, text=True, timeout=120, cwd=str(root))


@pytest.fixture(scope="module")
def project(tmp_path_factory):
    root = tmp_path_factory.mktemp("proj")
    made = subprocess.run(["env", f"PYTHONPATH={ESOI_PATH}", sys.executable, "-m", "esoi", "init", str(root), "--package", "fixture"], capture_output=True, text=True, timeout=120)
    if made.returncode != 0:
        pytest.skip("esoi init is not available here: " + made.stderr[-200:])
    top = esoi_run(root, "intent", "add", "Whole project", "--vision", "A whole project exists to hold the other.", "--owner", "alice", "--apply")      # the first intent is the top one, so it is placed nowhere
    assert top.returncode == 0, top.stdout + top.stderr
    held = root / "esoi" / "solutions.csv"      # one solution of the top intent, for the sub project to be placed under
    columns = held.read_text().splitlines()[0].split(",")
    held.write_text(",".join(columns) + "\n" + ",".join({"solution_id": "try-the-parts", "name": "Try the parts"}.get(c, "") for c in columns) + "\n")
    (root / "esoi" / "sub").mkdir()
    added = esoi_run(root, "intent", "add", "Sub project", "--vision", "A sub project exists to test placing.", "--owner", "alice", "--under", "esoi/sub", "--apply")
    assert added.returncode == 0, added.stdout + added.stderr
    return root


def arm(project, tmp_path, classifier=None, calls=None):
    def counting(argv, base_env, timeout):
        if calls is not None:
            calls.append(list(argv))
        from hubofhubs.consciousness.asks_and_answers.esoi_queue import subprocess_runner
        return subprocess_runner(argv, base_env, timeout)
    return EsoiQueue(command=(sys.executable, "-m", "esoi"), pythonpath=ESOI_PATH, folder=str(project), answers=FileAnswers(str(tmp_path / "answers.json")), runner=counting, classifier=classifier)


def test_a_real_act_is_offered_answered_once_and_a_repeat_runs_nothing(project, tmp_path):
    calls = []
    queue = arm(project, tmp_path, calls=calls)
    offered = queue.offer("alice", "sub-project")
    assert offered["ok"] and offered["asks"], offered
    ask = offered["asks"][0]
    assert ask["buttons"][-1]["choice_id"] == "different-topic" and all(set(b) <= {"choice_id", "label", "later"} for b in ask["buttons"])
    first = ask["buttons"][0]
    result = queue.answer("alice", ask["id"], first["choice_id"])
    assert result["ok"] and result["status"] == "applied", result
    assert (project / "esoi" / "sub" / "sub-project" / "intent.csv").read_text().count(first["choice_id"]) >= 1
    before = len(calls)
    again = queue.answer("alice", ask["id"], first["choice_id"])
    assert again["repeat"] is True and len(calls) == before
    assert len([c for c in calls if "--apply" in c]) == 1


def test_a_stale_or_foreign_answer_is_refused_against_real_esoi(project, tmp_path):
    queue = arm(project, tmp_path)
    assert queue.answer("alice", "no-such-act", "one")["ok"] is False
    assert queue.answer("", "x", "one")["ok"] is False and queue.answer("alice; rm -rf", "x", "one")["ok"] is False
    assert queue.answer("alice", "x", "different-topic")["status"] == "different-topic"


def test_free_text_is_routed_by_the_injected_classifier(project, tmp_path):
    queue = arm(project, tmp_path)
    assert isinstance(queue, AskCarrying)
    asks = [{"id": "a-1", "kind": "recover", "text": "?", "buttons": [{"choice_id": "one", "label": "First"}, {"choice_id": "different-topic", "label": "Other"}]}]
    seen = []
    picked = EsoiQueue(classifier=lambda text, candidates: (seen.append([c["id"] for c in candidates]), "a-1:one")[1]).route("the first", open_asks=asks)
    assert picked["route"] == "classified-choice" and picked["choice_id"] == "one" and seen == [["a-1:one"]]
    assert route_reply("hmm", open_asks=asks)["route"] == "ask"
