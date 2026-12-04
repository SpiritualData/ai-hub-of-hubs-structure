"""The requested-figures check reads fields of a judgment, never wording; the total is summed in code."""
from hubofhubs.api import figures_prompt, figures_verdict, parse_figures_judgment, sum_figure_rows


def item(status, usable=False, name="a figure"):
    return {"requirement": name, "status": status, "reads_hold_usable_numbers": usable}


def test_a_met_judgment_has_no_issue():
    j = {"items": [item("number_with_basis"), item("unknown_with_reason", False)], "rows": [], "total": None, "contradicts_reads": []}
    assert figures_verdict(j)["met"] is True


def test_an_unknown_figure_while_the_reads_hold_numbers_is_unmet_and_a_missing_one_too():
    assert not figures_verdict({"items": [item("unknown_with_reason", True)]})["met"]
    assert not figures_verdict({"items": [item("missing")]})["met"]


def test_a_contradiction_of_the_reads_is_unmet():
    v = figures_verdict({"items": [], "contradicts_reads": ["minimum 200, the data says 300"]})
    assert not v["met"] and "300" in v["next_action"]


def test_the_total_is_summed_in_code_and_a_wrong_one_is_unmet_with_the_right_sum():
    rows = [{"label": "a", "low": 10, "high": 20}, {"label": "b", "low": 5, "high": "7"}]
    assert sum_figure_rows(rows) == {"low": 15.0, "high": 27.0}
    wrong = figures_verdict({"items": [], "rows": rows, "total": {"low": 15, "high": 40}})
    assert not wrong["met"] and wrong["sum"] == {"low": 15.0, "high": 27.0} and "15 to 27" in wrong["next_action"]
    assert figures_verdict({"items": [], "rows": rows, "total": {"low": 15, "high": 27}})["met"]


def test_one_row_has_no_total_to_check_and_no_judgment_never_blocks():
    assert sum_figure_rows([{"low": 1, "high": 2}]) is None
    assert figures_verdict(None)["met"] and figures_verdict({})["met"]


def test_the_json_is_read_from_a_wrapped_answer_and_a_bad_one_is_none():
    assert parse_figures_judgment('Here:\n{"items": []}\nDone') == {"items": []}
    assert parse_figures_judgment("no json") is None
    assert "REPLY" in figures_prompt("g", [], "r", "reads")
