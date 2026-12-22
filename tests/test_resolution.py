"""The hub's binding of esoi.runtime.assemble_by_name.assemble: its default arm, its name for the default layer, its refusal to be shadowed.
The generic behaviour (names, cascade, build order, cycles, safe loading) is tested in the esoi library."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from hubofhubs import AssemblyConfig, AssemblyError, assemble, choice, names, register, resolve  # noqa: E402

SEAT = "choose-a-model-for-each-tier"


def test_replacing_or_shadowing_a_hub_declared_name_raises():
    class Mine:
        pass
    for replace in (False, True):
        with pytest.raises(AssemblyError, match="declared by the hubofhubs"):
            register(SEAT, "tier_selector", Mine, replace=replace)
    assert resolve(SEAT).__name__ == "TierSelector"


def test_a_consumer_selection_beats_the_hub_default_and_two_consumers_do_not_see_each_other():
    register(SEAT, "first-selector", type("First", (), {}))
    register(SEAT, "second-selector", type("Second", (), {}))
    assert choice(SEAT).layer == "hubofhubs default" and names(SEAT) == ["first-selector", "model_registry", "second-selector", "tier_selector", "usage_limit"]
    built = [assemble(AssemblyConfig(solutions=(SEAT,), selections=sel))[SEAT] for sel in
             ({SEAT: "first-selector"}, {SEAT: "second-selector"}, {})]
    assert [type(obj).__name__ for obj in built] == ["First", "Second", "TierSelector"]


def test_the_hub_default_builds_without_a_consumer():
    system = assemble(AssemblyConfig(solutions=(SEAT,)))
    assert type(system[SEAT]).__name__ == "TierSelector" and "layer: hubofhubs default" in system.reasons[0]


def test_assemble_with_no_arguments_builds_the_selected_arms_and_reports_the_rest(monkeypatch, tmp_path):
    with monkeypatch.context() as no_claude:
        no_claude.setenv("PATH", "")      # no Claude Code program on the path: the keyless default search arm waits for it
        system = assemble(environ={})
    built = set(system.solutions())
    assert {"store-and-find-cards", "propose-cards-from-files", "choose-a-model-for-each-tier", "report-research-freshness", "plan-and-respond-to-a-request", "prepare-information-for-the-mind", "think-critically-about-a-request"} <= built
    assert built.isdisjoint(system.pending)
    assert all(line.startswith(seat + ":") or line.startswith(seat + " (") for seat, line in system.pending.items())
    assert "install Claude Code" in system.pending["search-the-web"] and "HUBOFHUBS_WRITE_ROOT" in system.pending["edit-files-as-asked"]
    assert "call-a-vendors-model (multi_provider)" in system.pending["call-a-vendors-model"] and "send-model-calls-through-one-path" in system.pending      # the selected router waits for the consumer's providers
    from evaluation.plain_install import fake_claude
    assert "call-a-vendors-model" in assemble(arms={"call-a-vendors-model": "claude_cli"}, environ={"PATH": str(fake_claude.install(tmp_path / "bin"))}).solutions()      # the keyless arm runs claude -p on the subscription when a consumer picks it


def test_assemble_overrides_name_only_what_differs():
    register("store-and-find-cards", "other-store", type("OtherStore", (), {"__init__": lambda self, repository: None}))
    system = assemble(arms={"store-and-find-cards": "other-store"}, options={"store-and-find-cards": {"repository": 1}})
    assert type(system["store-and-find-cards"]).__name__ == "OtherStore" and "store-and-find-cards" not in system.pending
    assert "store-and-find-cards" in assemble(arms={"store-and-find-cards": "other-store"}).pending
    mine = object.__new__(type("Mine", (), {"add": 0, "get": 0, "search": 0, "delete": 0, "count": 0}))
    assert assemble(provided={"store-and-find-cards": mine})["store-and-find-cards"] is mine
    with pytest.raises(TypeError):
        assemble(AssemblyConfig(), arms={"store-and-find-cards": "x"})


def test_a_child_assembler_builds_on_the_hub_and_the_hub_is_unchanged_by_it(tmp_path):
    from esoi import Assembler
    from hubofhubs import assembler
    child = Assembler("childpkg", tmp_path, parent=assembler())
    assert child.choice("store-and-find-cards").layer == "hubofhubs default" and assembler().choice("store-and-find-cards").name == "local_card_store"
    child.register("store-and-find-cards", "child-store", type("ChildStore", (), {}))
    system = child.assemble(AssemblyConfig(solutions=("store-and-find-cards",), selections={"store-and-find-cards": "child-store"},
                                           reasons={"store-and-find-cards": ["unconfirmed: a test."]}))
    assert type(system["store-and-find-cards"]).__name__ == "ChildStore" and "child-store" not in names("store-and-find-cards")
    assert child.overrides(AssemblyConfig(selections={"store-and-find-cards": "child-store"}))[0].parent_default == "local_card_store"
    assert assemble(AssemblyConfig(solutions=("store-and-find-cards",)))["store-and-find-cards"] is not None
