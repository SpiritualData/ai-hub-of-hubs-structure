"""A grounded draft takes back only the changed descriptions of known items; an unreadable reply changes nothing."""
import json

from hubofhubs.intelligence.critical_thinking.grounded_draft import keep_to_material


def test_only_changed_fields_of_known_items_come_back():
    reply = json.dumps({"fixes": [{"index": 0, "description": "Tom mentioned a refill.", "other": "x"}, {"index": 5, "description": "y"}]})
    assert keep_to_material(lambda prompt: reply, "Tom: refill", [{"description": "Customers ask for refills."}]) == {0: {"description": "Tom mentioned a refill."}}


def test_an_unreadable_reply_changes_nothing():
    assert keep_to_material(lambda prompt: "no", "m", [{"description": "d"}]) == {}
    assert keep_to_material(lambda prompt: "{}", "m", []) == {}
