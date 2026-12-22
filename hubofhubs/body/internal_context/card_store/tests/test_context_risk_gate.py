"""The risk gate reads no environment: the store folder's name and the review switch arrive as data (offline)."""
from pathlib import Path

from hubofhubs.body.internal_context.card_store.context_risk_gate import GateSettings, folder_gate


def make_store(folder: Path, name: str) -> None:
    (folder / name).mkdir(parents=True)
    (folder / name / "bootstrap_meta.json").write_text("{}")


def test_three_stores_under_one_folder_are_a_risk_and_not_indexed_without_a_review(tmp_path):
    for sub in ("a", "b", "c"):
        make_store(tmp_path / "backups" / sub, ".cards")
    (tmp_path / "keep").mkdir()
    gate = folder_gate(tmp_path, set(), None, None, tmp_path / "own_cards", GateSettings(store_dir_name=".cards", review_enabled=False), persist=False)
    assert gate.excludes_rel("backups")


def test_another_store_folder_name_is_not_seen(tmp_path):
    for sub in ("a", "b", "c"):
        make_store(tmp_path / "backups" / sub, ".cards")
    gate = folder_gate(tmp_path, set(), None, None, tmp_path / "own_cards", GateSettings(store_dir_name=".other", review_enabled=False), persist=False)
    assert not gate.excludes_rel("backups")
