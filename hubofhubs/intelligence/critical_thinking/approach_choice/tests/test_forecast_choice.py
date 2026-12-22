"""A design is chosen by the likelihood stated for it: a settled rule is a gate that needs the candidate's own words, ratings are read alone, ties and unread candidates are said."""
import json

from hubofhubs.intelligence.critical_thinking.approach_choice.forecast_choice import ForecastChoice

DECISION = {"question": "Where should the notes live?", "ideals": ["A note is found again"], "settled": ["A note is kept in one place"], "facts": ["Twelve people write notes"],
            "candidates": [{"name": "Shared folder", "how": "Every note is a file in one folder."}, {"name": "Two copies", "how": "Each note is kept in a folder and copied to a board."}]}


def rater(levels, breaks=(), confirms=True, prefers=""):
    seen = []

    def ask(prompt):
        seen.append(prompt)
        if "were rated alike" in prompt:
            first = prompt.index("Shared folder:") < prompt.index("Two copies:")
            better = "same" if not prefers else "A" if (prefers == "Shared folder") == first else "B"
            return json.dumps({"ideals": [{"ideal": 1, "better": better}]})
        if "about to be ruled out" in prompt:
            return json.dumps({"breaks": confirms, "why": "It says so."})
        name = "Shared folder" if "Shared folder:" in prompt else "Two copies" if "Two copies:" in prompt else "Other"
        parts = {area: {"level": level, "reason": "Because a fact says so."} for area, level in zip(("Effectiveness", "Perspectives", "Carrier"), levels[name])}
        return json.dumps({"breaks": [{"rule": b["rule"], "quote": b["quote"]} for b in breaks if b["on"] == name], "parts": parts})
    ask.seen = seen
    return ask


GOOD, WEAK = ("Shown", "Converging", "Running"), ("Stated only", "One view", "Described")


def test_the_highest_forecast_wins_and_each_candidate_is_read_alone():
    ask = rater({"Shared folder": GOOD, "Two copies": WEAK})
    got = ForecastChoice([ask]).choose(DECISION)
    assert got["chosen"] == "Shared folder" and got["settled_by"] == "forecast" and [r["likelihood"] for r in got["ranked"]] == [0.7, 0.3] and got["calls"] == 2
    assert all(("Shared folder:" in p) != ("Two copies:" in p) for p in ask.seen)


def test_a_candidate_that_breaks_a_settled_rule_is_out_however_well_it_rates_and_only_on_its_own_words():
    levels = {"Shared folder": WEAK, "Two copies": GOOD}
    got = ForecastChoice([rater(levels, [{"on": "Two copies", "rule": 1, "quote": "copied to a board"}])]).choose(DECISION)
    assert got["chosen"] == "Shared folder" and got["out"][0]["breaks"][0]["rule"] == "A note is kept in one place"
    made_up = ForecastChoice([rater(levels, [{"on": "Two copies", "rule": 1, "quote": "stored in three places"}])]).choose(DECISION)
    assert made_up["chosen"] == "Two copies" and not made_up["out"]
    unconfirmed = ForecastChoice([rater(levels, [{"on": "Two copies", "rule": 1, "quote": "copied to a board"}], confirms=False)]).choose(DECISION)
    assert unconfirmed["chosen"] == "Two copies" and not unconfirmed["out"]


def test_the_same_level_is_a_tie_and_raters_far_apart_are_a_dispute():
    got = ForecastChoice([rater({"Shared folder": GOOD, "Two copies": ("Shown", "Robust", "Running")})]).choose(DECISION)
    assert got["settled_by"] == "tied" and got["chosen"] == "Two copies" and got["calls"] == 4
    met = ForecastChoice([rater({"Shared folder": GOOD, "Two copies": ("Shown", "Robust", "Running")}, prefers="Shared folder")]).choose(DECISION)
    assert met["settled_by"] == "head to head" and met["chosen"] == "Shared folder" and [r["ideals_won"] for r in met["ranked"]] == [1, 0]
    two = ForecastChoice([rater({"Shared folder": GOOD, "Two copies": WEAK}), rater({"Shared folder": ("Stated only", "Converging", "Running"), "Two copies": WEAK})]).choose(DECISION)
    assert two["ranked"][0]["disputed"] == ["Effectiveness"] and len(two["ranked"][0]["parts"]["Effectiveness"]) == 2


def test_recorded_outcomes_move_the_forecast_and_an_unread_candidate_is_never_chosen():
    ask = rater({"Shared folder": GOOD, "Two copies": ("Shown", "Converging", "Nothing yet")})
    got = ForecastChoice([ask]).choose(dict(DECISION, outcomes={"0.75": [0, 16]}))
    assert got["chosen"] == "Two copies" and got["ranked"][1]["likelihood"] == 0.14 and "16 recorded" in got["ranked"][1]["basis"]
    none = ForecastChoice([lambda prompt: "no idea"]).choose(DECISION)
    assert none["chosen"] is None and len(none["unrated"]) == 2


def test_fewer_than_two_candidates_are_added_to_by_proposing():
    names = iter(("One way", "Another way", "One way"))
    got = ForecastChoice([lambda prompt: "{}"], propose=lambda prompt: json.dumps({"name": next(names), "how": "By doing it."})).choose({"question": "How?"})
    assert got["unrated"] == ["One way", "Another way"] and got["calls"] == 5


def test_a_part_one_candidate_could_not_be_rated_on_puts_nobody_ahead():
    unknown = ("Partly shown", "n/a", "Built")
    got = ForecastChoice([rater({"Shared folder": unknown, "Two copies": ("Partly shown", "One view", "Built")})]).choose(DECISION)
    assert got["compared_on"] == ["Effectiveness", "Carrier"] and got["ranked"][0]["number"] == got["ranked"][1]["number"] == 0.5


def test_a_rater_that_always_says_the_first_shown_decides_nothing():
    def ask(prompt):
        return json.dumps({"ideals": [{"ideal": 1, "better": "A"}]}) if "were rated alike" in prompt else rater({"Shared folder": GOOD, "Two copies": GOOD})(prompt)
    assert ForecastChoice([ask]).choose(DECISION)["settled_by"] == "tied"
