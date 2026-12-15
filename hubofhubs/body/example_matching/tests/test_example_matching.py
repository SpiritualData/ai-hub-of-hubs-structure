"""Example Matching: the arms, the embedded search, the report and the example-set builders, with a scripted ``ask`` and a tiny deterministic ``embed``."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.api import (FusedMaskedExamples, Matching, MaskedExamples, NearestExample, VotedExamples, masked, copies_of, embedded_search, example_plan, grow_examples,  # noqa: E402
                           improve_examples, label_requests, matching_report, neutral_wordings, wordings_for_miss)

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


# ---- leave-one-out ----

def test_a_request_that_equals_an_example_is_not_helped_by_it():
    arm = NearestExample(EXAMPLES, embed=embed)
    request = "what is on my schedule tomorrow"
    assert arm.nearest(request, 5)[0]["example"] == request and arm.nearest(request, 5)[0]["score"] > 0.99
    left = arm.nearest(request, 5, leave_out=["What is  on my schedule tomorrow"])      # case and spacing do not matter
    assert all(row["example"] != request for row in left)
    assert VotedExamples(EXAMPLES, embed=embed).nearest(request, 5, leave_out=[request])[0]["score"] < 0.99


def test_a_product_store_that_cannot_skip_texts_is_asked_for_more_and_filtered():
    asked = []

    def store(request, k):
        asked.append(k)
        return [{"label": "task", "example": "Add a task", "score": 0.99}, {"label": "schedule", "example": "list the meetings", "score": 0.5}]
    rows = NearestExample(EXAMPLES, search=store).nearest("add a task", limit=1, leave_out=["add a task"])
    assert asked == [4 + 3] and [r["label"] for r in rows] == ["schedule"]
    learned = [{"label": "task", "example": "add a task", "score": 0.99, "source": "use"}, {"label": "notes", "example": "other", "score": 0.4}]
    assert NearestExample(EXAMPLES + [{"label": "notes", "example": "other"}], search=fixed(learned)).nearest("add a task", leave_out=["add a task"])[0]["label"] == "notes"


def test_the_report_with_and_without_leave_out_on_a_constructed_set():
    cases = [{"request": "what is on my schedule tomorrow", "expect": "schedule"}, {"request": "remind me to renew the passport", "expect": "task"},
             {"request": "sing me a song", "expect": ""}]
    arm = NearestExample(EXAMPLES, embed=embed)
    plain = matching_report(cases, arm, k=1)
    assert plain["copies"] == 2 and plain["supported"] == 0 and plain["first"] == 0       # both supported cases are copies: set aside
    left = matching_report(cases, arm, k=1, leave_out=True)
    assert left["copies"] == 2 and left["supported"] == 2 and left["unsupported"] == 1      # copies reported, and scored with themselves left out
    assert left["first"] == 1 and left["misses"][0]["want"] == "task" and left["misses"][0]["rank"] == 0     # "remind passport" lost its only close example


def test_leave_out_off_leaves_the_search_call_unchanged():
    seen = []

    class Spy:
        def examples(self):
            return EXAMPLES

        def nearest(self, request, limit=5, **kwargs):
            seen.append(kwargs)
            return []
    matching_report([{"request": "x", "expect": "task"}], Spy())
    matching_report([{"request": "x", "expect": "task"}], Spy(), leave_out=True)
    assert seen == [{}, {"leave_out": ["x"]}]


# ---- growing examples from mistakes ----

MISS = {"request": "any word on the dentist", "want": "task", "got": "schedule", "example": "list the meetings for friday", "score": 0.5}


def test_wordings_for_miss_writes_new_wordings_and_drops_what_is_known():
    prompts = []
    reply = ('{"wordings": ["any word on the dentist", "add a task to book the dentist", "Please put the optician on my to do list", "please  put the optician on my to do list",'
             ' "jot down: call the garage ' + chr(0x2014) + ' friday", "a test request", "keep a note to water the ferns"]}')
    out = wordings_for_miss(MISS, "adds a task", EXAMPLES, lambda p: prompts.append(p) or reply, count=4, protected=["A test request"])
    assert out == ["Please put the optician on my to do list", "jot down: call the garage, friday", "keep a note to water the ferns"]      # copy of the miss, of an example, a repeat and a test case dropped
    assert "any word on the dentist" in prompts[0] and "schedule" in prompts[0] and "list the meetings for friday" in prompts[0]
    assert "add a task to book the dentist" in prompts[0] and "show my calendar for next week" not in prompts[0] and "no em dashes" in prompts[0].lower()
    assert wordings_for_miss(MISS, "x", EXAMPLES, lambda p: "sorry") == [] and wordings_for_miss(MISS, "x", EXAMPLES, lambda p: raise_it()) == []
    assert len(wordings_for_miss(MISS, "x", EXAMPLES, lambda p: '{"wordings": ["a b c", "d e f", "g h i"]}', count=2)) == 2


def test_grow_examples_adds_per_label_never_a_protected_text_and_never_twice():
    report = {"misses": [dict(MISS), dict(MISS, request="another about the dentist"), dict(MISS, want="ghost")]}
    reply = '{"wordings": ["put the optician on my to do list", "a protected request", "make a note to call the bank"]}'
    added = grow_examples(report, labels(), EXAMPLES, lambda p: reply, protected=["A protected request"], count=4)
    assert added == {"task": ["put the optician on my to do list", "make a note to call the bank"]}      # the second miss adds nothing new; "ghost" is no label


def test_improve_examples_grows_from_misses_and_never_adds_a_test_request():
    cases = [{"request": "any word on the dentist", "expect": "task"}, {"request": "which meetings are on my calendar", "expect": "schedule"},
             {"request": "add a task to book the dentist", "expect": "task"}, {"request": "sing me a song", "expect": ""}]
    replies = iter(['{"wordings": ["any word on the dentist", "dentist task please", "a task about the dentist"]}'] * 5)
    result = improve_examples(cases, labels(), EXAMPLES, lambda examples: NearestExample(examples, embed=embed), lambda p: next(replies), rounds=3, target=1.0, k=1)
    first, last = result["rounds"][0], result["rounds"][-1]
    assert first["round"] == 0 and first["examples"] == len(EXAMPLES) and first["share_among"] < 1.0
    assert last["share_among"] > first["share_among"] and result["stopped"] == "target"
    texts = {normalised_text(e["example"]) for e in result["examples"]}
    assert all(normalised_text(case["request"]) not in texts - {normalised_text(e["example"]) for e in EXAMPLES} for case in cases)
    assert [a["example"] for a in result["added"]] == ["dentist task please", "a task about the dentist"] and result["added"][0]["source"] == "from a miss"
    assert last["examples"] == len(EXAMPLES) + 2 and last["per_label"]["max"] >= last["per_label"]["min"]


def test_improve_examples_stops_when_a_round_adds_nothing_or_rounds_run_out():
    cases = [{"request": "any word on the garage", "expect": "task"}]
    make = lambda examples: NearestExample(examples, embed=embed)      # noqa: E731
    nothing = improve_examples(cases, labels(), EXAMPLES, make, lambda p: "{}", rounds=3, target=1.0, k=1)
    assert nothing["stopped"] == "nothing added" and len(nothing["rounds"]) == 1 and nothing["examples"] == EXAMPLES
    counter = iter(range(100))
    limited = improve_examples(cases, labels(), EXAMPLES, make, lambda p: '{"wordings": ["unrelated words ' + str(next(counter)) + '"]}', rounds=2, target=1.0, k=1)
    assert limited["stopped"] == "rounds" and len(limited["rounds"]) == 3 and len(limited["added"]) == 2


def normalised_text(text):
    return " ".join(text.lower().split())


def test_masked_replaces_each_kind_of_content():
    assert masked('send "see you soon" to the team now') == "send <text> to the team now"
    assert masked("add a task titled: buy milk for Sam on Friday") == "add a task titled: <text>"
    assert masked("write to bob@example.org about the plan") == "write to <link> about the plan"
    assert masked("open https://example.org/a/b for the plan") == "open <link> for the plan"
    assert masked("what is on my schedule tomorrow at 3pm") == "what is on my schedule <when>"
    assert masked("move the review to March 4 please") == "move the review to <when> please"
    assert masked("what happened on 2026-01-05 in the team") == "what happened <when> in the team"
    assert masked("show the notes from next week please") == "show the notes from <when> please"
    assert masked("pay $40 for the new task now") == "pay <amount> for the new task now"
    assert masked("set a reminder for 30 minutes before it") == "set a reminder for <amount> before it"
    assert masked("Email Priya Rao that the spec is locked") == "Email <name> that the spec is locked"
    assert masked("Priya is asking, and then Quest Planning is late") == "Priya is asking, and then Quest <name> is late"


def test_masked_keeps_the_verbs_and_the_kinds_of_things():
    assert masked("add a note to my goal about the decision") == "add a note to my goal about the decision"
    assert masked("Show my Google Calendar and the schedule") == "Show my Google Calendar and the schedule"


def test_masked_known_terms_are_masked_longest_first_whole_words_any_case():
    assert masked("update spring launch plan for the launch team", ["launch", "Spring Launch Plan"]) == "update <name> for the <name> team"
    assert masked("email priya about the pricing", ["Priya"]) == "email <name> about the pricing"
    assert masked("email priyanka about the pricing", ["Priya"]) == "email priyanka about the pricing"


def test_masked_is_idempotent_and_never_empty():
    for text in ['send "hi there" to Sam Lee at 3pm tomorrow', "Remind me on March 4 to pay $40 to Acme Corp", "what is a <name> doing", "", "Friday"]:
        once = masked(text, ["acme"])
        assert masked(once, ["acme"]) == once
        assert text == "" or once.strip()


def test_masked_returns_the_original_when_under_three_words_remain():
    assert masked("Friday at 3pm") == "Friday at 3pm"
    assert masked("email Priya") == "email Priya"
    assert masked('"quoted only" please') == '"quoted only" please'


def test_the_masked_arm_embeds_masked_texts_and_returns_the_original_examples():
    seen = []

    def spy(texts):
        seen.extend(texts)
        return embed(texts)
    examples = [{"label": "schedule", "example": "show my calendar for Friday please"}, {"label": "task", "example": "add a task about the dentist"}]
    arm = MaskedExamples(examples, embed=spy, known_terms=["dentist"])
    rows = arm.nearest("show my calendar for Monday please", limit=2, leave_out=["add a task about the dentist"])
    assert rows[0]["label"] == "schedule" and rows[0]["example"] == "show my calendar for Friday please" and [r["label"] for r in rows] == ["schedule"]
    assert "show my calendar for <when> please" in seen and arm.examples() == examples
    assert isinstance(arm, Matching) and arm.masked_examples()[1]["example"] == "add a task about the <name>"


def test_the_masked_arm_ranks_by_form_where_the_plain_one_ranks_by_content():
    words = ["email", "task", "spec", "alpha"]
    embed_words = lambda texts: [[float(w in t.lower()) for w in words] for t in texts]      # noqa: E731
    examples = [{"label": "email", "example": "email Bo that the plan is ready"}, {"label": "task", "example": "add a task for the alpha spec"}]
    request = "email Priya that the Alpha spec is locked"
    assert NearestExample(examples, embed=embed_words).nearest(request)[0]["label"] == "task"
    assert MaskedExamples(examples, embed=embed_words).nearest(request)[0]["label"] == "email"


def test_the_fused_arm_fuses_by_reciprocal_rank_and_supports_leave_out():
    words = ["email", "task", "spec", "alpha"]
    embed_words = lambda texts: [[float(w in t.lower()) for w in words] for t in texts]      # noqa: E731
    examples = [{"label": "email", "example": "email Bo that the plan is ready"}, {"label": "task", "example": "add a task for the alpha spec"},
                {"label": "task", "example": "task: the alpha spec again"}]
    arm = FusedMaskedExamples(examples, embed=embed_words)
    rows = arm.nearest("email Priya that the Alpha spec is locked", limit=2)
    assert isinstance(arm, Matching) and {r["label"] for r in rows} == {"email", "task"} and all(0 <= r["score"] <= 1 for r in rows)
    assert [r["label"] for r in arm.nearest("email Bo that the plan is ready", limit=2, leave_out=["email Bo that the plan is ready"])] == ["task"]
    assert FusedMaskedExamples(examples).nearest("anything") == []
