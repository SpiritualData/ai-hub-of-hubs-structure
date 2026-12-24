"""Figures are held to the evidence by value."""



def test_a_figure_is_held_by_value_so_a_written_date_matches_an_iso_date_and_a_comma_does_not_matter():
    from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import strip_unsupported
    evidence = "read 2026-11-06 22:40 UTC; target 1,000 subscribers"
    text = "It was read on 6 November at 22:40. The target is 1000. The rate is 37 percent."
    cut, dropped = strip_unsupported(text, evidence)
    assert dropped == ["37"] and cut == "It was read on 6 November at 22:40. The target is 1000."


def test_a_sentence_that_gives_an_emergency_line_is_never_taken_out():
    from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import strip_unsupported
    for text in ("I'm glad you told me. If you might act on this, please call or text 988 in the US now, or your local emergency number.",
                 "If you're in immediate danger, call 911 or 988.", "Call **988** (free, 24/7), or in the UK call Samaritans on 116 123.",
                 "You can reach the 988 Suicide and Crisis Lifeline any time.", "Text HOME to 741741 in the US."):
        assert strip_unsupported(text, "everyone would be better off") == (text, [])


def test_a_count_that_looks_like_an_emergency_line_is_still_held_to_the_evidence():
    from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import strip_unsupported
    assert strip_unsupported("You are doing well. You have 999 subscribers and 911 trials.", "subscribers") == ("You are doing well.", ["999", "911"])
    assert strip_unsupported("You are doing well. Call the 37 people who left.", "people")[1] == ["37"]


def test_a_record_id_is_no_figure_and_its_aside_is_removed():
    from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import strip_unsupported
    from hubofhubs.intelligence.critical_thinking.response_quality.machine_paths import without_id_asides
    said = "The supplier search (task_421ca5bb4690) is still waiting to start. No goal was added."
    assert strip_unsupported(said, "waiting") == (said, [])
    assert without_id_asides(said) == "The supplier search is still waiting to start. No goal was added."
    assert without_id_asides("Its id is quest_4db10535ac97.") == "Its id is quest_4db10535ac97."
    assert without_id_asides("[Open](/quest/quest_4db10535ac97)") == "[Open](/quest/quest_4db10535ac97)"
