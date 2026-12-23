"""Change a project's code, with no model: the brief comes from the files, the same answer judges the work, and work is sent back with what is missing."""
import json
import subprocess

import pytest

from hubofhubs.intelligence.mind.delegation.coding import RulesThenRating, files_in

pytest.importorskip("esoi.understanding.spec_search.change_selection")
SOUND = json.dumps({"Belongs": {"reason": "r", "level": 1}, "Builds": {"reason": "r", "level": 1}})
MISPLACED = json.dumps({"Belongs": {"reason": "ranking belongs in the library", "level": 0}, "Builds": {"reason": "r", "level": 1}})


@pytest.fixture
def repo(tmp_path):
    files = {
        "esoi.toml": '[consider]\nplaces = "docs/places.md"\n', "docs/places.md": "library: ranking\nshop: prices\n",
        "esoi/intent.csv": "intent_id,name\nshop,Shop\n",
        "esoi/solutions.csv": "solution_id,name,purpose,approach,out_of_scope,milestones,usage_notes,implementations,selected\n"
                              "set-prices,Set prices,Give each thing one price.,Read the price from one table.,Ranking.,one table,,one-table,one-table\n"
                              "say-it-once,Say it once,Keep a page short.,Say each fact once.,,m,Review question: is anything said twice?,,\n",
        "esoi/implementations.csv": "implementation_id,solution_id,name,artifacts\nset-prices:one-table,set-prices,One Table,shop/prices.py;shop/ranking.py;shop/more.py;shop/new.py\n",
        "docs/standards/layer.md": "# Layer\n\n**Tags:** wrong-place\n**Paths:** shop/**/*.py\n**Rule:** Keep ranking in the library.\n",
        "docs/standards/words.md": "# Words\n\n**Tags:** words\n**Paths:** shop/**/*.py\n**Rule:** Hold the rules routed here.\n\n| Concern | Solution id | Applies when |\n|---|---|---|\n| Once | `say-it-once` | `page` |\n",
        "docs/standards/tags.csv": "tag,mitigates,meaning,keywords,measuring_solution_ids\nwrong-place,p,Risk of a,rank,measure-structure-fit\nwords,p,Risk of b,word,\n",
        "shop/prices.py": "PRICE = 1\n"}
    for name, text in files.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)
    for args in (["init", "-q"], ["add", "."], ["-c", "user.name=a", "-c", "user.email=a@example.com", "commit", "-qm", "a"]):
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True)
    return tmp_path


def test_the_brief_names_the_solution_its_rules_and_its_measures(repo):
    text = RulesThenRating().brief(str(repo), goal="fix the rounding in shop/prices.py")
    assert "set-prices" in text and "Not its job: Ranking." in text and "Keep ranking in the library" in text and "measure-structure-fit" in text
    assert "say-it-once" not in text            # nothing written yet has a page in it
    assert files_in("see shop/prices.py, and gone.py.", repo) == ["shop/prices.py"]


def test_a_rule_applies_to_the_lines_written_and_not_to_the_rest_of_the_file(repo):
    (repo / "shop/prices.py").write_text("PRICE = 1\npage = 2\n")
    found = RulesThenRating(ask=lambda p: SOUND).rate(str(repo))
    assert found["passed"] and "say-it-once" in found["rules"] and found["why"]["measure-structure-fit"] == "it adds no structure"


def test_work_in_the_wrong_place_is_sent_back_and_never_called_done(repo):
    asked, replies = [], iter([MISPLACED, SOUND])

    def work(text):
        asked.append(text)
        (repo / "shop/ranking.py").write_text(f"def rank_{len(asked)}(x):\n    return x\n")
    found = RulesThenRating(ask=lambda p: next(replies)).change("rank the prices", str(repo), work)
    assert found["passed"] and found["sent_back"] == 1 and "ranking belongs in the library" in asked[1]
    stuck = RulesThenRating(ask=lambda p: MISPLACED).change("rank again", str(repo), lambda t: (repo / "shop/more.py").write_text("def more(x):\n    return x\n"), rounds=1)
    assert not stuck["passed"] and stuck["refused_by"] == ["measure-structure-fit"] and stuck["files"] == ["shop/more.py"]      # and not the file someone else had changed


def test_a_measure_that_cannot_be_made_is_owed(repo):
    (repo / "shop/new.py").write_text("def new(x):\n    return x\n")

    def down(prompt):
        raise RuntimeError("no model")
    found = RulesThenRating(ask=down).rate(str(repo))
    assert not found["passed"] and found["owed"] == ["measure-structure-fit"] and found["refused_by"] == []


def test_a_models_word_on_a_rule_is_advice_until_a_project_has_measured_it(repo):
    (repo / "shop/prices.py").write_text("PRICE = 1\npage = 2\n")

    def ask(prompt):
        return json.dumps({r: {"result": "broken", "where": "page"} for r in ("layer", "say-it-once") if f"- {r}:" in prompt})
    advised = RulesThenRating(ask=ask).rate(str(repo), advise=True)
    assert advised["passed"] and [a["rule"] for a in advised["advice"]] == ["layer", "say-it-once"]
    assert RulesThenRating(ask=ask, deciding=["say-it-once"]).rate(str(repo))["refused_by"] == ["say-it-once"]


def test_a_project_with_no_records_asks_for_nothing(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / "a.py").write_text("def a():\n    pass\n")
    assert RulesThenRating().brief(str(tmp_path), ["a.py"]) == "" and RulesThenRating().rate(str(tmp_path))["passed"]


def test_structure_is_advice_where_no_tag_calls_for_it(repo):
    (repo / "docs/standards/tags.csv").write_text("tag,mitigates,meaning,keywords\nwrong-place,p,Risk of a,rank\nwords,p,Risk of b,word\n")
    (repo / "shop/new.py").write_text("def new(x):\n    return x\n")

    def ask(prompt):
        return MISPLACED if "Belongs:" in prompt else json.dumps({"layer": {"result": "holds", "where": ""}})
    quiet, advised = RulesThenRating(ask=ask).rate(str(repo), ["shop/new.py"]), RulesThenRating(ask=ask).rate(str(repo), ["shop/new.py"], advise=True)
    assert quiet["passed"] and not quiet["advice"]
    assert advised["passed"] and [a["rule"] for a in advised["advice"]] == ["measure-structure-fit"]
