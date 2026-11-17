"""Judgment Calls takes one signal as before, or a risk report it works down, most important first, skipping classes already handled."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.consciousness.judgment_calls.judgment import AskEveryTime, SeverityPolicy  # noqa: E402
from hubofhubs.intelligence.nervous_system.signals import RiskReport, RiskSignal  # noqa: E402

REPORT = [{"severity": "high", "reason": "pays", "risk_class": "payment"}, {"severity": "medium", "reason": "sends", "risk_class": "sending"}]


def test_one_signal_decides_exactly_as_before_and_adds_no_keys():
    out = SeverityPolicy().decide({"severity": "high", "reason": "x"}, "p1")
    assert out["decision"] == "ask" and "handled" not in out and "risk_class" not in out


def test_a_report_is_worked_down_and_the_first_decision_that_is_not_proceed_is_returned_with_its_class():
    out = SeverityPolicy().decide(REPORT, "p1")
    assert (out["decision"], out["risk_class"], out["handled"]) == ("ask", "payment", ["payment"])
    assert SeverityPolicy().decide(RiskReport((RiskSignal("high", "pays", risk_class="payment"),)), "p1")["decision"] == "ask"


def test_a_handled_class_is_skipped_and_the_next_is_decided_on():
    out = SeverityPolicy().decide(REPORT, "p1", {"handled": ["payment"]})
    assert (out["risk_class"], out["reason"], out["handled"]) == ("sending", "sends", ["payment", "sending"])


def test_a_person_who_proceeds_on_the_first_is_decided_on_the_next_and_all_proceed_is_proceed():
    policy = SeverityPolicy({"p1": {"proceed_up_to": "high"}})
    assert policy.decide(REPORT, "p1")["decision"] == "proceed"
    mixed = SeverityPolicy({"p1": {"proceed_up_to": "high", "decline_from": "medium"}}).decide([REPORT[0], {"severity": "none", "risk_class": "x"}], "p1")
    assert mixed["decision"] == "decline"
    done = SeverityPolicy().decide(REPORT, "p1", {"handled": ["payment", "sending"]})
    assert done["decision"] == "proceed" and done["severity"] == "none"


def test_ask_every_time_works_down_a_report_too():
    assert AskEveryTime().decide(REPORT, "p1", {"handled": ["payment"]})["risk_class"] == "sending"


def test_a_threshold_set_for_one_risk_class_replaces_the_general_one_for_that_class_only():
    policy = SeverityPolicy({"p1": {"proceed_up_to": "low", "proceed_up_to:sending": "high"}})
    assert policy.decide(REPORT[1], "p1")["decision"] == "proceed" and policy.decide(REPORT[0], "p1")["decision"] == "ask"
    assert policy.decide(REPORT, "p1")["risk_class"] == "payment"       # in a report each signal is decided on its own class
    assert SeverityPolicy({"p1": {"decline_from": "high", "decline_from:payment": "none"}}).decide({"severity": "high", "risk_class": "sending"}, "p1")["decision"] == "decline"
