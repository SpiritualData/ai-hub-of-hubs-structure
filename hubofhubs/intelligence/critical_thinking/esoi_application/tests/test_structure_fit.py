"""A planted structure mistake is refused, mended and written in one run, and the rating is kept the way ``esoi structure-fit`` keeps it."""
import json

import pytest
from esoi.standards.the_standard.scaffold import init as scaffold_init
from esoi.structure.intent_registry import registry

from hubofhubs.intelligence.critical_thinking.esoi_application.apply import RecordFieldEdit
from hubofhubs.intelligence.critical_thinking.esoi_application.repo_records import RepoRecords

pytest.importorskip("esoi.optimization.provide_measuring_solutions.measuring.structure_fit.interface")
from esoi.optimization.leaderboard import tier_one

MISTAKE = "Keeps its own second copy of the list of greetings."


class Model:
    """Refuses a text holding the planted copy and accepts any other."""

    def __init__(self):
        self.tiers = []

    def ask(self, prompt, tier="", budget=None):
        self.tiers.append(tier)
        if "Mend only" in prompt:
            return json.dumps({"value": "Reads the one list of greetings."})
        level = 0 if "own second copy" in prompt else 1   # the planted words only: the question itself says "second copy"
        return json.dumps({area: {"reason": "the copied list", "level": level} for area in ("Belongs", "Builds")})


def project(tmp_path):
    scaffold_init(tmp_path, "demo", say=lambda *a: None)
    (tmp_path / "places.md").write_text("demo: everything about greeting.\n")
    toml = tmp_path / "esoi.toml"
    toml.write_text(toml.read_text() + '\n[consider]\nplaces = "places.md"\n')
    source = RepoRecords(tmp_path)
    loaded = registry.load(source.config())
    implementation = loaded.implementations[0]
    solution = implementation["solution_id"]
    from esoi.structure.intent_registry import rowedit
    rowedit.set_fields(source.config(), solution, {"milestones_sentence": "Greetings are right."}, by="ai", replace_human=True)
    return source, implementation["implementation_id"]


def test_a_planted_mistake_is_refused_mended_and_the_rating_kept(tmp_path):
    source, target = project(tmp_path)
    model = Model()
    out = RecordFieldEdit(source=source, plumbing=model).apply(
        {"edit": {"kind": "implementation_edit", "target": target, "field": "description", "value": MISTAKE, "replace_human": True}})
    assert out["applied"], out
    assert out["structure_fit"]["mended"] and "copied list" in out["structure_fit"]["refusal"] and out["structure_fit"]["kept"], out
    assert out["after"] == "Reads the one list of greetings." and model.tiers == ["cheap"] * 3
    assert tier_one.structure_rating(source.config(), target, registry.load(source.config())).passed


def test_a_write_still_refused_after_mending_is_not_made_and_a_person_is_not_rated(tmp_path):
    source, target = project(tmp_path)

    class Stubborn(Model):
        def ask(self, prompt, tier="", budget=None):
            return json.dumps({"value": MISTAKE}) if "Mend only" in prompt else super().ask(prompt, tier)

    before = source.read()["implementations"][target]["description"]
    arm = RecordFieldEdit(source=source, plumbing=Stubborn())
    edit = {"kind": "implementation_edit", "target": target, "field": "description", "value": MISTAKE, "replace_human": True}
    assert arm.apply({"edit": edit})["applied"] is False and source.read()["implementations"][target]["description"] == before
    assert arm.apply({"edit": dict(edit, by="person")})["applied"] is True


def test_the_unrated_contenders_of_a_near_tie_are_rated_once(tmp_path, monkeypatch):
    from hubofhubs.intelligence.critical_thinking.esoi_application import structure_fit
    source, target = project(tmp_path)
    assert structure_fit.unrated_ties(source.config()) == []      # nothing is measured here yet
    monkeypatch.setattr(structure_fit, "unrated_ties", lambda config: [target])
    model = Model()
    assert structure_fit.rate_ties(source.config(), model.ask) == {target: "rated"}
    assert structure_fit.rate_ties(source.config(), model.ask) == {target: "already rated"} and len(model.tiers) == 1
