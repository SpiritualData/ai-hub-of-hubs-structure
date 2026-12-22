"""Watermarks keep what each source last delivered for a card, per source, and survive a restart (offline)."""
from datetime import datetime, timezone

from hubofhubs.body.intake_sources.context_update_state import CollectRequest, Watermarks, label_of_card


def test_a_watermark_is_per_source_and_persists(tmp_path):
    path = str(tmp_path / "marks.json")
    marks = Watermarks(path)
    when = datetime(2026, 12, 1, 8, 0, tzinfo=timezone.utc)
    marks.set("card-1", "notes", when)
    assert marks.get("card-1", "notes") == when
    assert marks.get("card-1", "comments") is None
    assert Watermarks(path).get("card-1", "notes") == when


def test_a_card_is_named_by_its_name_never_its_outcome():
    assert label_of_card({"name": "Launch", "outcome": "a long sentence about the future"}) == "Launch"
    assert label_of_card({"outcome": "only an outcome"}) == ""
    assert CollectRequest.__name__ == "CollectRequest"
