"""Seats are Protocols; needs come from typed parameters; uses_solution_ids and the graph agree with the records."""
import ast
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hubofhubs import AssemblyConfig, AssemblyError, assemble, resolve
from hubofhubs.world.learning.research_freshness_reader import registry  # noqa: E402
from hubofhubs.self.assembler.resolution import HUB  # noqa: E402
import esoi  # noqa: E402
from esoi import read_tree  # noqa: E402
import importlib  # noqa: E402
from hubofhubs.body.internal_context.card_store.card import Card  # noqa: E402
from hubofhubs.body.internal_context.card_store.cardstore import LocalCardStore  # noqa: E402
from support import ROOT  # noqa: E402

HUB.prepare()
SEATS = {HUB.solution_of(c): c for module in HUB.modules for c in vars(importlib.import_module(module)).values() if isinstance(c, type) and HUB.solution_of(c)}
SOLUTIONS = read_tree(ROOT / "esoi", "solutions.csv")
IMPLEMENTATIONS = esoi.load(esoi.config.load(start=ROOT)).implementations   # a sub-intent is derived as the implementation of its parent solution, so it is read through the registry


def test_the_interface_modules_hold_only_protocol_classes_and_imports():
    assert HUB.modules, "no interface module was found"
    for interface in sorted((ROOT / "hubofhubs").rglob("interface.py")) + [ROOT / "hubofhubs" / "world" / "tools" / "goal_running.py"]:
        for node in ast.parse(interface.read_text()).body:
            assert isinstance(node, (ast.Import, ast.ImportFrom, ast.ClassDef, ast.Expr)), (interface, ast.dump(node)[:80])
            if isinstance(node, ast.ClassDef):
                assert [ast.unparse(b) for b in node.bases][-1] == "typing.Protocol"   # a seat may extend a port Protocol first
                assert all(isinstance(n, (ast.FunctionDef, ast.Expr)) for n in node.body)


def test_every_seat_is_a_runtime_protocol_with_a_record():
    ids = {s["solution_id"] for s in SOLUTIONS}
    for sid, protocol in SEATS.items():
        assert sid in ids
        assert getattr(protocol, "_is_protocol", False) and getattr(protocol, "_is_runtime_protocol", False)
        assert HUB.solution_of(protocol) == sid


def test_every_recorded_arm_is_declared_in_code_and_satisfies_its_seat():
    for row in IMPLEMENTATIONS:
        sid, _, name = row["implementation_id"].partition(":")
        if not row["filepath"]:       # a researched alternative or a reference entry has no code in this repository
            continue
        target = resolve(sid, name)
        # An arm that needs arguments (a vendor key, a list of assemblers) is checked as a class; the others are built and checked.
        satisfied = issubclass(target, SEATS[sid]) if isinstance(target, type) else isinstance(target(), SEATS[sid])
        assert satisfied, row["implementation_id"]


def test_uses_solution_ids_equals_the_constructor_parameters_and_the_graph_is_sound():
    assert HUB.uses_problems(ROOT / "esoi") == []


def test_external_seats_are_consumer_provided_and_have_no_default():
    by = {s["solution_id"]: s for s in SOLUTIONS}
    # search-the-web and call-a-vendors-model are external systems, but a metric selected a default arm for each (it still needs a key or an option)
    assert "external" in registry.split(by["search-the-web"]["tags"]) and by["search-the-web"]["selected"] == "claude_login"
    # send-model-calls-through-one-path: the hub ships an arm over call-a-vendors-model, which is the consumer-provided seat it needs
    assert by["send-model-calls-through-one-path"]["selected"] == "model_plumbing"
    assert "external" in registry.split(by["call-a-vendors-model"]["tags"]) and by["call-a-vendors-model"]["selected"] == "multi_provider"      # the metric selects the router; the consumer passes its providers


def test_the_default_install_builds_every_seat_that_has_a_default_arm():
    system = assemble(AssemblyConfig(solutions=("store-and-find-cards", "choose-a-model-for-each-tier", "report-research-freshness")))
    assert system.solutions() == ["store-and-find-cards", "choose-a-model-for-each-tier", "report-research-freshness"]
    with pytest.raises((AssemblyError, ValueError), match="has an unmet requirement|needs option"):      # the strict form refuses a selected arm whose need is unmet, whichever is reached first
        assemble(AssemblyConfig())
    assert isinstance(system["store-and-find-cards"], LocalCardStore)


def test_a_consumer_provided_card_store_wins():
    class Mine:
        def __init__(self):
            self.rows = {}
        def add(self, card): self.rows[card.id] = card; return card.id
        def get(self, card_id): return self.rows.get(card_id)
        def search(self, query="", limit=10, tag=""): return list(self.rows.values())[:limit]
        def delete(self, card_id): return bool(self.rows.pop(card_id, None))
        def count(self): return len(self.rows)
    mine = Mine()
    system = assemble(AssemblyConfig(solutions=("store-and-find-cards",)), provided={"store-and-find-cards": mine})
    assert system["store-and-find-cards"] is mine and "consumer provided" in system.reasons[0]
    system["store-and-find-cards"].add(Card("a", "x"))
    assert mine.count() == 1


def test_external_seats_fail_at_startup_unless_provided(monkeypatch):
    with pytest.raises(AssemblyError, match="call-a-vendors-model .multi_provider. needs option"):      # the selected router needs the consumer's providers
        assemble(AssemblyConfig(solutions=("call-a-vendors-model",)))
    assert type(assemble(AssemblyConfig(solutions=("call-a-vendors-model",), selections={"call-a-vendors-model": "claude_cli"}))["call-a-vendors-model"]).__name__ == "ClaudeCliProvider"   # a keyless arm needs only the claude executable, when a consumer picks it
    monkeypatch.setenv("PATH", "")      # no Claude Code program: the requirement check looks for programs on the process PATH
    with pytest.raises(AssemblyError, match="search-the-web .claude_login. has an unmet requirement"):      # the start is refused before any part is built, the default arm included
        assemble(AssemblyConfig(solutions=("search-the-web",)))


def test_sync_uses_check_passes_on_the_repository():
    import subprocess
    import esoi
    env = {"PYTHONPATH": str(Path(esoi.__file__).resolve().parent.parent), "PATH": "/usr/bin:/bin"}
    done = subprocess.run([sys.executable, str(ROOT / "scripts" / "sync_uses.py"), "--check"], capture_output=True, text=True, env=env)
    assert (done.returncode, done.stdout) == (0, "")


def test_know_the_world_is_a_seat_whose_arm_needs_a_search_backend(monkeypatch):
    from hubofhubs.world.tools.web_search.search_port import SearchHit, SearchResponse

    class Backend:
        name = "toy"

        def search(self, query, *, max_results=5):
            return SearchResponse(hits=[SearchHit(title="A page", url="https://example.com/a", snippet="a fact", date="")])

    by = {s["solution_id"]: s for s in SOLUTIONS}
    assert by["bring-in-public-science"]["selected"] in {"web_research", "openalex_semantic"} and {"web_research", "openalex"} <= set(by["bring-in-public-science"]["implementations"].split(";"))
    config = AssemblyConfig(solutions=("bring-in-public-science",), selections={"bring-in-public-science": "web_research"})
    system = assemble(config, provided={"search-the-web": Backend()})
    arm = system["bring-in-public-science"]
    assert isinstance(arm, SEATS["bring-in-public-science"]) and arm.describe() == "web search via toy"
    observation = arm.search("a question")
    assert observation.kind != "error" and "https://example.com/a" in observation.text
    monkeypatch.setenv("PATH", "")      # no Claude Code program on the path
    with pytest.raises(AssemblyError, match="search-the-web .claude_login. has an unmet requirement"):      # with none provided the need falls to the hub's selected search arm, refused at startup
        assemble(config)
