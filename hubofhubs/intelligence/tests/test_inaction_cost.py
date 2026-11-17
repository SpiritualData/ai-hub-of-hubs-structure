"""The cost of leaving waiting work waiting reaches Prioritization through the autopilot flow: the Nervous System's ``inaction_cost`` becomes the item's ``risk_severity`` before the items are ordered."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from hubofhubs.consciousness.prioritization.ordering import StatedFields  # noqa: E402
from hubofhubs.intelligence.flow import IntelligenceComposition  # noqa: E402
from hubofhubs.intelligence.nervous_system.consent_gate import ConsentGate  # noqa: E402
from hubofhubs.intelligence.nervous_system.ranked_report import RankedReport  # noqa: E402
from hubofhubs.intelligence.proactivity.triggers import CalendarAndEvents  # noqa: E402

NOW = "2026-07-12T09:00:00Z"
SOON = {"id": "soon", "kind": "ask", "request": "answer soon", "deadline": "2026-07-12T20:00:00Z"}      # due within a day: medium
LATE = {"id": "late", "kind": "ask", "request": "answer late", "overdue": True}                         # marked overdue, no deadline: high
OWN = {"id": "own", "kind": "ask", "request": "own severity", "deadline": "2026-07-01T00:00:00Z", "risk_severity": "low"}


def flow(watch):
    return IntelligenceComposition(None, None, None, None, None, CalendarAndEvents(), StatedFields(), watch)


def test_the_cost_of_waiting_is_set_as_the_items_risk_severity_and_orders_the_work():
    assert [t["schedule"] for t in flow(None).proactive([], NOW, "p", [SOON, LATE])] == ["soon", "late"]       # no Nervous System: the earlier deadline first
    ranked = flow(RankedReport()).proactive([], NOW, "p", [SOON, LATE])
    assert [t["schedule"] for t in ranked] == ["late", "soon"]      # past due outranks due today
    assert [t["priority_reason"] for t in ranked][0].count("risk severity high") == 1


def test_an_item_that_carries_no_due_field_or_its_own_severity_is_left_as_it_is_and_the_gate_adds_nothing():
    part = flow(RankedReport())
    plain = {"id": "plain", "kind": "ask", "request": "no deadline"}
    assert part.with_inaction_cost([plain, OWN], NOW) == [plain, OWN]                 # nothing is invented; the item's own severity is kept
    assert part.with_inaction_cost([SOON], NOW)[0]["risk_severity"] == "medium"
    assert flow(ConsentGate()).with_inaction_cost([SOON, LATE], NOW) == [SOON, LATE]      # one signal with no class: no inaction_cost to read
    assert flow(None).with_inaction_cost([SOON], NOW) == [SOON]
