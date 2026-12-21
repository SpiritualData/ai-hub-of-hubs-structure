"""The hub's certainty functions run against ESOI's own ``certainty`` scale, not a stand-in: text and number give the same level, the pass level read from
the scale decides what is safe to act on, and what follows is the scale's own meaning. Skipped when the installed ESOI predates the scale."""
import pytest

esoi = pytest.importorskip("esoi")
if not hasattr(esoi, "named_scale"):
    pytest.skip("the installed ESOI has no named_scale yet", allow_module_level=True)

from hubofhubs.api import clarify_first, open_to_experiment, safe_to_act, use_record, what_follows


def record(certainty, by="person"):
    return use_record("match-requests-to-labeled-examples", {"limit": 5}, certainty, by)


def test_text_and_number_name_the_same_level():
    assert record("Leaning")["certainty"] == record(0.75)["certainty"] == record("0.75")["certainty"] == 0.75
    assert record(0.75)["certainty_name"] == "Leaning"


def test_leaning_is_safe_to_act_on_and_still_worth_experimenting():
    assert safe_to_act(record("Leaning")) and open_to_experiment(record("Leaning"))
    assert safe_to_act(record("Decided")) and not open_to_experiment(record("Decided"))
    assert not safe_to_act(record("Between a few"))


def test_what_follows_is_the_meaning_the_scale_states():
    assert "safe to act on" in what_follows(record("Leaning"))


def test_the_least_certain_is_clarified_first_after_any_unseen_draft():
    ordered = clarify_first([record("Decided"), record("not sure"), record(None, by="ai draft"), record("Guessing")])
    assert [item["certainty_name"] for item in ordered] == [None, "Open", "Guessing", "Decided"]
