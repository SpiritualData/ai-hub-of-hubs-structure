"""A lesson is made by ESOI's knowledge reader, and a project keeps it as knowledge: it says whom and what it applies to and where it came from, and taking it out of use is one field."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from esoi.structure.intent_registry import config as config_module  # noqa: E402
from esoi.structure.intent_registry.tables import read_csv, write_csv  # noqa: E402
from esoi.understanding.solution_consideration import knowledge  # noqa: E402

from hubofhubs.consciousness.feedback_learning.recognised_correction import lesson  # noqa: E402


def test_the_lesson_is_read_by_esoi_and_kept_and_retired_in_a_project(monkeypatch, tmp_path):
    read = []
    real = knowledge.item_of
    monkeypatch.setattr(knowledge, "item_of", lambda row, on: read.append(row) or real(row, on))
    held = lesson("Readers want brevity.", "p1", "the reply was too long", "say-it-briefly")
    monkeypatch.undo()
    assert read and held["status"] == "active" and held["source_kind"] == "mistake"

    (tmp_path / "esoi.toml").write_text("")
    (tmp_path / "esoi").mkdir()
    write_csv(tmp_path / "esoi" / "intent.csv", ["intent_id", "name"], [{"intent_id": "product", "name": "Product"}])
    write_csv(tmp_path / "esoi" / "solutions.csv", ["solution_id", "name"], [{"solution_id": "say-it-briefly", "name": "Say it briefly"}])
    config = config_module.load(start=tmp_path)
    key, created = knowledge.add(config, held)
    assert created and knowledge.add(config, held) == (key, False)
    kept = next(item for item in knowledge.all_items(config) if item["id"] == key)
    assert (kept["perspective"], kept["context"], kept["solution_ids"]) == ("p1", "the reply was too long", ["say-it-briefly"])
    path = tmp_path / "esoi" / "knowledge.csv"
    write_csv(path, knowledge.COLUMNS, [{**row, "status": "retired"} for row in read_csv(path)])
    assert next(item for item in knowledge.all_items(config) if item["id"] == key)["status"] == "retired"
