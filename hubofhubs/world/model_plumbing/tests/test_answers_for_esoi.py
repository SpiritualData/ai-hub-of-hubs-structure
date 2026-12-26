"""The two functions ESOI is given to reach a model. A fake ``claude`` stands in, so no test calls one."""
import json
from pathlib import Path

import pytest

from hubofhubs.world.model_plumbing import answers_for_esoi as model


@pytest.fixture
def claude(tmp_path, monkeypatch):
    """Sets what the fake command does with the prompt on its standard input."""
    monkeypatch.setenv("PATH", str(tmp_path), prepend=":")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "not-a-key")

    def does(script):
        (tmp_path / "claude").write_text(f"#!/bin/sh\n{script}\n", encoding="utf-8")
        (tmp_path / "claude").chmod(0o755)

    def says(text):
        (tmp_path / "said.json").write_text(json.dumps({"type": "result", "result": text}), encoding="utf-8")
        does(f'echo "$@ key=$ANTHROPIC_API_KEY" > {tmp_path}/how.txt; cat > {tmp_path}/seen.txt; cat {tmp_path}/said.json')
    return does, says, tmp_path


def test_a_step_is_answered_with_its_data_on_the_subscription(claude):
    _, says, place = claude
    says("fine \u2014 ok")
    said = model.ask("Say hi.", {"n": 1})
    assert "\u2014" not in said and said.startswith("fine")
    seen, how = ((place / name).read_text(encoding="utf-8") for name in ("seen.txt", "how.txt"))
    assert "Say hi." in seen and '"n": 1' in seen and "Do not use em dashes" in seen
    assert "haiku" in how and "key=\n" in how and model.PAID is False


@pytest.mark.parametrize("said, choice", [("walk", "walk"), ("`Walk`.", "walk"), ("none", None), ("I think walk", None), ("stroll", None)])
def test_only_an_id_from_the_list_counts(claude, said, choice):
    claude[1](said)
    assert model.classify("I want to stroll", [{"id": "walk", "name": "Walk"}, {"id": "run", "name": "Run"}]) == {"choice": choice}


def test_no_candidates_ask_no_model(claude):
    claude[0]("exit 3")
    assert model.classify("anything", [{"name": "no id"}]) == {"choice": None}


def test_a_failure_is_one_plain_line(claude, monkeypatch):
    does, _, tmp_path = claude
    does("cat > /dev/null; echo 'broken\nbadly' >&2; exit 3")
    with pytest.raises(model.NoModelAnswer, match="did not answer: .*broken badly"):
        model.ask("x")
    monkeypatch.setattr(model, "TIMEOUT_SECONDS", 1)
    does(f"echo . >> {tmp_path}/tries.txt; sleep 6")
    with pytest.raises(model.NoModelAnswer, match="within 1 seconds"):
        model.ask("x")
    assert (tmp_path / "tries.txt").read_text(encoding="utf-8").count(".") == 1      # the limit is for the whole answer, so nothing is tried again past it


def test_esoi_reads_it_as_free_of_charge():
    from esoi.optimization.when_metrics_are_run.paid_gating import declares_paid
    assert not declares_paid(Path(model.__file__))
