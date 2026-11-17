"""Every solution's metric weighs cost and time against accuracy: a component under evaluation/ that has a score carries a
`[balance.<component>]` section in esoi.toml (esoi/balance.py) or a waiver row in esoi/waivers.csv (rule B1) that names it, so a
new component inherits the requirement. The balance is fixed before an arm is scored (CLAUDE.md, Rules)."""
import csv
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def scored_components():
    return sorted(p.name for p in (ROOT / "evaluation").iterdir() if p.is_dir() and (p / "score.py").is_file())


def balanced():
    config = tomllib.loads((ROOT / "esoi.toml").read_text(encoding="utf-8"))
    return set(config.get("balance", {}))


def waived():
    with open(ROOT / "esoi" / "waivers.csv", newline="", encoding="utf-8") as handle:
        return {row["path"] for row in csv.DictReader(handle) if row["rule"] == "B1"}


def test_every_scored_component_has_a_balance_or_a_waiver():
    missing = [c for c in scored_components() if c not in balanced() and c not in waived()]
    assert not missing, (
        f"add [balance.<component>] to esoi.toml (library default weights, budgets fixed before any arm is scored) "
        f"or a B1 row in esoi/waivers.csv with the reason and what ends it: {missing}")


def test_a_component_is_not_both_balanced_and_waived():
    both = sorted(balanced() & waived())
    assert not both, f"a balanced component needs no waiver, remove the row: {both}"
