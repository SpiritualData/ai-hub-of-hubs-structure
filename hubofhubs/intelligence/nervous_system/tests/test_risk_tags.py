"""The arms find and apply the risk classes through ESOI's Find the risk tags and Apply the risk tags: both are called, and what they return is what is reported."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.intelligence.nervous_system import risk_tags  # noqa: E402
from hubofhubs.intelligence.nervous_system.consent_gate import ConsentGate  # noqa: E402
from hubofhubs.intelligence.nervous_system.digest import build_digest  # noqa: E402
from hubofhubs.intelligence.nervous_system.ranked_report import RankedReport  # noqa: E402


def digest(action, goal):
    return build_digest(user_message="x", step=1, max_steps=3, plan_action=action, plan_goal=goal, plan_rationale="", operations=[], operations_total=0)


def spied(monkeypatch):
    calls = []
    for name in ("find_tags", "apply_tags"):
        real = getattr(risk_tags, name)
        monkeypatch.setattr(risk_tags, name, lambda *a, real=real, name=name: calls.append(name) or real(*a))
    return calls


def test_the_gate_finds_the_classes_with_esoi(monkeypatch):
    calls = spied(monkeypatch)
    signal = ConsentGate().watch(digest("execute", "Delete the customer rows"))
    assert "find_tags" in calls and signal.reason == "the step names deletion (the step has delete)"


def test_the_report_takes_severity_order_and_reason_from_what_esoi_applies(monkeypatch):
    calls = spied(monkeypatch)
    report = RankedReport(prior={"payment": ("medium", 2.0), "sending": ("high", 1.0)}).watch(digest("execute", "Pay the invoice and email the receipt"))
    assert {"find_tags", "apply_tags"} <= set(calls)
    assert [(s.risk_class, s.severity) for s in report] == [("payment", "medium"), ("sending", "high")]
    assert report.reason == "the step spends or moves money (the step has pay)"


def test_a_tag_the_steps_specification_states_is_reported_though_no_word_shows_it():
    report = RankedReport().watch(digest("read", "Open the notes"), evidence={"specifications": [{"solution_id": "share-the-notes", "tags": "exposes_private_data"}]})
    assert [s.risk_class for s in report] == ["exposes_private_data"] and "its specification says so" in report.reason
