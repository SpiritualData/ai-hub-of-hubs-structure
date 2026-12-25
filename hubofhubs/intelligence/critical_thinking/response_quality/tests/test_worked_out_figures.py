"""A total or a remainder the reply works out from supported figures it states is supported; a figure reached no such way is still cut.
Found on a real run: a correct total of four listed expenses was cut, and the reply then said it had no total to give."""
from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import strip_unsupported

EVIDENCE = "Expense log: wax 210; jars and lids 380; domain and email 45; ads 120. Spending cap 2,000."


def test_a_sum_and_a_remainder_of_stated_supported_figures_are_kept():
    reply = "Your expenses are wax 210, jars 380, domain 45 and ads 120, which is 755 in all. That leaves 1,245 of the 2,000 cap."
    assert strip_unsupported(reply, EVIDENCE) == (reply, [])


def test_a_total_of_figures_the_evidence_lists_together_is_kept_without_restating_them():
    reply = "You are fine.\nYour expenses come to 755 in all, which leaves 1,245 of the 2,000 cap."
    assert strip_unsupported(reply, EVIDENCE) == (reply, [])


def test_a_total_of_figures_from_different_lines_that_the_reply_does_not_state_is_cut():
    evidence = "Wax 210\nJars and lids 380\nDomain and email 45\nAds 120"
    kept, dropped = strip_unsupported("You are fine.\nYour expenses come to 755 in all.", evidence)
    assert "755" not in kept and dropped == ["755"]


def test_a_wrong_total_is_cut():
    reply = "Fine so far.\nWax 210, jars 380, domain 45 and ads 120 make 790 in all."
    kept, dropped = strip_unsupported(reply, EVIDENCE)
    assert "790" not in kept and "790" in dropped


def test_a_difference_is_recognised_in_a_reply_that_states_many_figures():
    from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import cut_unsupported
    amounts = [901, 422, 383, 195, 307, 46, 111, 58, 77, 83, 94, 129, 136, 142, 158]
    evidence = "\n".join(f"item {n}: {amount}" for n, amount in enumerate(amounts)) + "\nin all: 3042"
    reply = "\n".join(f"- {amount}" for amount in amounts) + "\nAll in all 3042. Without the second you would be at 2620. Without the third at 2999."
    assert cut_unsupported(reply, evidence)[1] == ["2999"]
