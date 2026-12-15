"""Example Matching: the arms, the embedded search, the report and the example-set builders, with a scripted ``ask`` and a tiny deterministic ``embed``."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.api import (Matching, NearestExample, VotedExamples, copies_of, embedded_search, example_plan, label_requests,  # noqa: E402
                           matching_report, neutral_wordings)

EXAMPLES = [
    {"label": "schedule", "example": "what is on my schedule tomorrow"}, {"label": "schedule", "example": "list the meetings for friday"},
    {"label": "schedule", "example": "show my calendar for next week"},
    {"label": "task", "example": "add a task to book the dentist"}, {"label": "task", "example": "remind me to renew the passport"},
]
WORDS = ["schedule", "meetings", "calendar", "tomorrow", "task", "dentist", "remind", "passport", "weather", "sing"]


def embed(texts):
    """Bag of a few words: deterministic, and the same text gives the same vector."""
    return [[float(word in text.lower()) for word in WORDS] for text in texts]


def fixed(hits):
    return lambda request, k: hits


def test_the_arms_satisfy_the_interface():
    assert isinstance(NearestExample(EXAMPLES, search=fixed([])), Matching)
    assert isinstance(VotedExamples(EXAMPLES, search=fixed([])), Matching)


def test_embedded_search_finds_the_label_and_one_row_per_label():
    arm = NearestExample(EXAMPLES, embed=embed)
    rows = arm.nearest("what meetings are on my calendar", limit=5)
    assert rows[0]["label"] == "schedule" and [r["label"] for r in rows].count("schedule") == 1
    assert len({r["label"] for r in rows}) == len(rows) and 0 <= rows[0]["score"] <= 1


def test_the_same_embed_is_used_for_examples_and_request():
    seen = []

    def spy(texts):
        seen.append(list(texts))
        return embed(texts)

    search = embedded_search(EXAMPLES, spy)
    assert seen == []                       # lazy: nothing embedded before the first search
    search("a task for the dentist", 3)
    search("another request", 3)
    assert seen[0] == [e["example"] for e in EXAMPLES] and seen[1] == ["a task for the dentist"] and seen[2] == ["another request"]


def test_a_failed_search_or_no_search_returns_nothing():
    def boom(request, k):
        raise RuntimeError("down")
    assert NearestExample(EXAMPLES, search=boom).nearest("anything") == []
    assert NearestExample(EXAMPLES).nearest("anything") == []
    assert VotedExamples(EXAMPLES, search=boom).nearest("anything") == []


def test_labels_not_declared_and_scores_below_the_floor_are_dropped():
    hits = [{"label": "ghost", "example": "x", "score": 0.99}, {"label": "task", "example": "y", "score": 0.2}, {"label": "schedule", "example": "z", "score": 0.6}]
    assert [r["label"] for r in NearestExample(EXAMPLES, search=fixed(hits), floor=0.3).nearest("q")] == ["schedule"]


def test_search_is_asked_for_a_multiple_of_the_limit():
    asked = []
    NearestExample(EXAMPLES, search=lambda request, k: asked.append(k) or []).nearest("q", limit=2)
    assert asked == [8]


def test_voted_and_nearest_rank_differently_on_a_constructed_case():
    hits = [{"label": "task", "example": "a", "score": 0.9}, {"label": "task", "example": "b", "score": 0.1}, {"label": "task", "example": "c", "score": 0.1},
            {"label": "schedule", "example": "d", "score": 0.7}, {"label": "schedule", "example": "e", "score": 0.7}, {"label": "schedule", "example": "f", "score": 0.7}]
    assert NearestExample(EXAMPLES, search=fixed(hits)).nearest("q")[0]["label"] == "task"
    assert VotedExamples(EXAMPLES, search=fixed(hits)).nearest("q")[0]["label"] == "schedule"
    few = [{"label": "task", "example": "a", "score": 0.8}, {"label": "task", "example": "b", "score": 0.6}]
    assert VotedExamples(EXAMPLES, search=fixed(few)).nearest("q")[0]["score"] == 0.7      # fewer than three: the mean of what it has


def test_copies_are_found_whatever_the_case_and_spacing():
    cases = [{"request": "What is  on my schedule tomorrow", "expect": "schedule"}, {"request": "a fresh wording", "expect": "task"}]
    assert copies_of(cases, EXAMPLES) == [cases[0]]


def test_the_report_excludes_and_reports_copies():
    cases = [{"request": "what is on my schedule tomorrow", "expect": "schedule"}, {"request": "which meetings are on my calendar", "expect": "schedule"},
             {"request": "a task about the dentist", "expect": "task"}, {"request": "sing me a song", "expect": ""}]
    report = matching_report(cases, NearestExample(EXAMPLES, embed=embed), k=2)
    assert report["copies"] == 1 and report["supported"] == 2 and report["unsupported"] == 1
    assert report["first"] == 2 and report["among"] == 2 and report["share_among"] == 1.0 and report["separation"] == 1.0
    assert report["thin"] == ["schedule", "task"] and report["misses"] == [] and report["seconds_median"] >= 0


def test_the_report_names_misses_confusions_and_a_missing_separation():
    hits = [{"label": "schedule", "example": "list the meetings for friday", "score": 0.8}, {"label": "task", "example": "add a task", "score": 0.3}]
    cases = [{"request": "add the dentist task", "expect": "task"}, {"request": "book the passport task", "expect": "task"}]
    report = matching_report(cases, NearestExample(EXAMPLES, search=fixed(hits)), k=1)
    assert report["first"] == 0 and report["among"] == 0 and report["separation"] is None
    assert report["confused"] == [("task", "schedule", 2)] and report["misses"][0]["example"] == "list the meetings for friday"


def labels():
    return [{"label": "schedule", "what": "shows the calendar"}, {"label": "task", "what": "adds a task"}, {"label": "notes", "what": "finds notes"}]


def test_label_requests_reads_a_reply_and_fails_closed():
    replies = iter(['{"label": "task", "confidence": 0.9}', "not json at all", '{"label": "invented", "confidence": 0.9}', raise_it])

    def ask(prompt):
        reply = next(replies)
        if callable(reply):
            reply()
        return reply
    out = label_requests(["add a task", "hmm", "what", "boom"], labels(), ask)
    assert [row["label"] for row in out] == ["task", "", "", ""] and out[0]["confidence"] == 0.9 and out[1]["confidence"] == 0.0


def raise_it():
    raise RuntimeError("model down")


def test_a_shortlist_limits_what_the_model_is_shown():
    prompts = []

    def ask(prompt):
        prompts.append(prompt)
        return '{"label": "notes", "confidence": 0.8}'
    out = label_requests(["find my notes"], labels(), ask, shortlist=lambda request: ["notes", "task"])
    assert "- notes:" in prompts[0] and "- task:" in prompts[0] and "- schedule:" not in prompts[0] and out[0]["label"] == "notes"
    assert label_requests(["x"], labels(), ask, shortlist=lambda request: ["schedule"])[0]["label"] == ""      # notes was not shown, so it is not accepted
    assert label_requests(["x"], labels(), ask, shortlist=lambda request: [])[0]["label"] == "" and len(prompts) == 2      # nothing shortlisted: no call


def test_the_label_and_wording_prompts_forbid_em_dashes():
    prompts = []
    label_requests(["x"], labels(), lambda p: prompts.append(p) or "{}")
    neutral_wordings("x", "adds a task", lambda p: prompts.append(p) or "{}")
    assert len(prompts) == 2 and all("no em dashes" in p.lower() for p in prompts)


def test_neutral_wordings_returns_the_count_and_nothing_for_an_unreadable_reply():
    reply = '{"wordings": ["add a task for Tuesday", "please add a task for Sunday", "task for Monday", "extra"]}'
    assert len(neutral_wordings("add a task for the 4th", "adds a task", lambda p: reply, count=3)) == 3
    assert neutral_wordings("x", "y", lambda p: "sorry") == []
    assert neutral_wordings("x", "y", lambda p: raise_it()) == []
    assert neutral_wordings("x", "y", lambda p: '{"wordings": ["a ' + chr(0x2014) + ' b"]}') == ["a, b"]


def test_example_plan_counts_requests_examples_and_thin_labels():
    labelled = [{"request": "a", "label": "task"}, {"request": "b", "label": "task"}, {"request": "c", "label": "notes"}, {"request": "d", "label": ""}]
    plan = example_plan(labelled, EXAMPLES, minimum=3)
    by_label = {row["label"]: row for row in plan["labels"]}
    assert plan["unserved"] == 1 and plan["labels"][0]["label"] == "task"
    assert by_label["task"] == {"label": "task", "requests": 2, "examples": 2, "thin": True}
    assert by_label["schedule"]["thin"] is False and by_label["notes"]["examples"] == 0
