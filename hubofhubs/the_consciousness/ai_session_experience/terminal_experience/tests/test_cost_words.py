"""What the closing says about cost: dollars when measured, flat-plan words when the run is on a subscription with no dollar figure, "cost unknown" only when nothing is known; never zero for unknown."""
from hubofhubs.the_consciousness.ai_session_experience.terminal_experience import hub_lines, present


def test_cost_words_by_what_is_known():
    assert present.cost_text(0.2077) == "$0.21"
    assert present.cost_text(None) == "cost unknown"
    assert present.cost_text(None, "subscription") == "included in subscription"
    assert present.cost_text(0.2077, "subscription") == "$0.21"       # a measured figure is still shown
    assert present.cost_text(None, "something else") == "cost unknown"


def test_the_status_segment_uses_the_same_words():
    assert hub_lines.status_segment(5.0, None, None, None)[1] == "cost unknown"
    assert hub_lines.status_segment(5.0, None, None, None, "subscription")[1] == "included in subscription"
