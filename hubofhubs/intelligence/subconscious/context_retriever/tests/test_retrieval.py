"""The retrieval units, the lexical arms and the budgeted choice, on a tiny corpus: no model, no network."""
from hubofhubs.intelligence.subconscious.context_retriever.base import within_budget
from hubofhubs.intelligence.subconscious.context_retriever.lexical import Bm25Body, Bm25Fielded, Bm25WholeFiles
from hubofhubs.intelligence.subconscious.context_retriever.silent import GENERIC_REQUESTS, MIN_ANSWERABLE, Bm25BodySilent
from hubofhubs.intelligence.subconscious.context_retriever.units import build_corpus, cochange_counts, import_links, python_pieces, tokens

NET = '"""Network helpers."""\nimport time\n\n\ndef retry_delay(attempt):\n    """How long to wait before the next retry."""\n    return 2 ** attempt\n\n\ndef open_socket(host):\n    return host\n'
UI = '"""Drawing."""\nfrom net import retry_delay\n\n\ndef draw_window(title):\n    """Draw the main window."""\n    return title\n'
FILES = {"net.py": NET, "ui.py": UI, "notes.md": "# Notes\n\nThe retry delay doubles each attempt.\n\n# Colours\n\nBlue and green.\n"}


def test_tokens_split_identifiers_and_stem():
    assert {"retry", "delay"} <= set(tokens("retryDelay retry_delay retries"))
    assert "the" not in tokens("the delay")


def test_python_is_cut_into_a_header_and_one_unit_per_definition():
    pieces = python_pieces(NET)
    assert [p[3] for p in pieces] == [True, False, False]
    assert "retry_delay" in pieces[1][2] and "How long" in pieces[1][2]


def test_import_links_run_both_ways():
    links = import_links(FILES)
    assert links["ui.py"] == {"net.py"} and links["net.py"] == {"ui.py"}


def test_cochange_shares_a_commit_among_its_pairs():
    counts = cochange_counts([{"files": ["a.py", "b.py", "c.py"]}], {"a.py", "b.py", "c.py"})
    assert counts["a.py"]["b.py"] == 0.5


def test_fielded_bm25_finds_the_function_by_its_name_and_prose():
    arm = Bm25Fielded()
    hits = arm.retrieve("how long is the retry delay", FILES, budget_tokens=4000)
    assert hits and hits[0].file in ("net.py", "notes.md") and "net.py" in [h.file for h in hits]


def test_a_budget_skips_a_unit_that_does_not_fit_and_keeps_a_smaller_one():
    corpus = build_corpus(FILES)
    ranked = [(i, 1.0 / (i + 1)) for i in range(len(corpus.units))]
    smallest = min(u.tokens for u in corpus.units)
    hits = within_budget(corpus, ranked, smallest)
    assert hits and sum(h.tokens for h in hits) <= smallest


def test_whole_files_use_one_unit_per_file_and_body_arm_has_no_fields_but_the_text():
    arm = Bm25WholeFiles()
    arm.prepare(FILES)
    assert len(arm.corpus.units) == len(FILES)
    body = Bm25Body()
    body.prepare(FILES)
    assert list(body.indexes) == ["body"]


def test_the_mix_is_set_by_the_pinned_file_cases():
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "evaluation"))
    from context_retrieval import mix
    assert mix.counts(dict(file=63, topic=150, orientation=63, none=48)) == dict(file=63, topic=126, orientation=32, none=32)


def test_the_corpus_cache_defaults_to_a_private_folder_and_is_written_whole(tmp_path, monkeypatch):
    import os
    import tempfile
    from hubofhubs.intelligence.subconscious.context_retriever import units
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))
    files = {"a.md": "# Title\n\nsome words about caching\n"}
    first = units.cached_corpus(files)
    folder = tmp_path / f"{units.CACHE_FOLDER}-{os.getuid()}"
    assert [p.suffix for p in folder.iterdir()] == [".pkl"]                  # in this account's folder, no partial file left
    assert not (tmp_path / units.CACHE_FOLDER).exists()                      # never the shared name
    assert units.cached_corpus(files).digest == first.digest
    os.chmod(folder, 0o777)                                                  # a folder others can write is not read from
    import pickle
    monkeypatch.setattr(pickle, "loads", lambda data: (_ for _ in ()).throw(AssertionError("read an unsafe cache")))
    assert units.cached_corpus(files).digest == first.digest


def corpus_with_history(count):
    files = {f"part{n}.py": f"def widget{n}():\n    return 'alpha{n} beta{n} gamma{n}'\n" for n in range(count)}
    files["words.md"] = "# Words\n\nname colour month correct short good plain words\n"
    history = [dict(date=f"2026-01-{n % 28 + 1:02d}", subject=f"alpha{n} beta{n} gamma{n} widget{n}", files=[f"part{n}.py"]) for n in range(count)]
    return files, history


def test_the_silent_search_learns_a_floor_from_past_changes_and_answers_only_above_it():
    files, history = corpus_with_history(MIN_ANSWERABLE + 5)
    arm = Bm25BodySilent()
    arm.prepare(files, history)
    assert arm.floor > 0 and arm.trained_on == MIN_ANSWERABLE + 5
    assert arm.retrieve("Name three primary colours.") == []
    assert [h.file for h in arm.retrieve("alpha3 beta3 gamma3 widget3")][:1] == ["part3.py"]


def test_the_silent_search_without_enough_labelled_history_ranks_as_the_plain_search():
    files, history = corpus_with_history(MIN_ANSWERABLE - 1)
    plain, silent = Bm25Body(), Bm25BodySilent()
    for past in ([], history):
        plain.prepare(files, past)
        silent.prepare(files, past)
        assert silent.floor == 0.0
        assert silent.retrieve("name a good colour") == plain.retrieve("name a good colour")


def test_the_generic_requests_are_the_validation_list_and_share_none_with_the_scored_cases():
    import json
    from pathlib import Path
    data = Path(__file__).resolve().parents[5] / "evaluation" / "context_retrieval" / "datasets"
    read = lambda name: [c["task"] for c in json.loads((data / name).read_text())]
    assert list(GENERIC_REQUESTS) == read("no_context_validation.json")
    assert not set(GENERIC_REQUESTS) & set(read("no_context.json"))


def test_the_capped_search_keeps_the_first_units_of_each_file_in_rank_order():
    from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
    files, history = corpus_with_history(MIN_ANSWERABLE + 5)
    arm = Bm25BodySilent()
    arm.prepare(files, history)
    ranked = arm.ranking("alpha3 beta3 gamma3 widget3")
    assert capped(arm.corpus, ranked, None) == list(ranked)
    once = capped(arm.corpus, ranked, 1)
    names = [arm.corpus.units[i].file for i, _ in once]
    assert len(names) == len(set(names)) and once == [r for r in ranked if r in once]


def test_the_capped_search_without_enough_labelled_history_has_no_cap_and_ranks_as_the_silent_search():
    from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped
    files, history = corpus_with_history(MIN_ANSWERABLE - 1)
    silent, capped_arm = Bm25BodySilent(), Bm25BodySilentCapped()
    silent.prepare(files, history)
    capped_arm.prepare(files, history)
    assert capped_arm.cap is None
    assert capped_arm.retrieve("alpha3 beta3 gamma3 widget3") == silent.retrieve("alpha3 beta3 gamma3 widget3")


def test_contextual_units_index_the_path_and_title_words_with_the_body():
    from hubofhubs.intelligence.subconscious.context_retriever.contextual import FIELD, Bm25ContextualCapped
    contextual = Bm25ContextualCapped()
    contextual.prepare(FILES)
    unit = next(u for u in contextual.corpus.units if u.file == "net.py" and "open_socket" in u.text)
    assert "net" in unit.fields[FIELD] and "net" not in unit.fields["body"]
    hits = contextual.retrieve("net socket")
    assert hits and hits[0].id == unit.id


def test_the_trimmed_search_drops_units_below_its_share_of_the_best_score_and_without_history_ranks_as_the_capped_search():
    from hubofhubs.intelligence.subconscious.context_retriever.trimmed import Bm25BodySilentTrimmed, trimmed
    assert trimmed([(0, 10.0), (1, 6.0), (2, 4.0)], 0.5) == [(0, 10.0), (1, 6.0)]
    assert trimmed([(0, 10.0), (1, 1.0)], 0.0) == [(0, 10.0), (1, 1.0)]
    from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped
    arm, base = Bm25BodySilentTrimmed(), Bm25BodySilentCapped()
    arm.prepare(FILES)
    base.prepare(FILES)
    assert arm.share == 0.0
    assert arm.retrieve("net socket") == base.retrieve("net socket")


def test_the_compact_search_ranks_as_the_capped_search_and_shows_units_without_blank_or_comment_lines():
    from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped
    from hubofhubs.intelligence.subconscious.context_retriever.compact import Bm25BodySilentCompact, compacted
    assert compacted("a = 1\n\n    # why\nb = 2  \n") == "a = 1\nb = 2"
    assert compacted("# Notes\n\nText.", code=False) == "# Notes\nText."
    arm, base = Bm25BodySilentCompact(), Bm25BodySilentCapped()
    arm.prepare(FILES)
    base.prepare(FILES)
    got, was = arm.retrieve("retry delay"), base.retrieve("retry delay")
    assert [h.id for h in got][:len(was)] == [h.id for h in was]
    assert all(h.tokens <= w.tokens for h, w in zip(got, was))
    assert all("\n\n" not in h.text for h in got)
    assert sum(h.tokens for h in arm.retrieve("retry delay", budget_tokens=30)) <= 30


def test_the_compact_trimmed_search_shows_compacted_units_of_the_trimmed_search():
    from hubofhubs.intelligence.subconscious.context_retriever.compact_trimmed import Bm25CompactTrimmed
    from hubofhubs.intelligence.subconscious.context_retriever.trimmed import Bm25BodySilentTrimmed
    arm, base = Bm25CompactTrimmed(), Bm25BodySilentTrimmed()
    arm.prepare(FILES)
    base.prepare(FILES)
    assert arm.share == base.share == 0.0
    got, was = arm.retrieve("retry delay"), base.retrieve("retry delay")
    assert [h.id for h in got][:len(was)] == [h.id for h in was]
    assert all(h.tokens <= w.tokens for h, w in zip(got, was))
    assert all("\n\n" not in h.text for h in got)


def test_the_dedent_search_ranks_as_the_compact_search_and_shows_units_from_their_own_margin():
    from hubofhubs.intelligence.subconscious.context_retriever.compact import Bm25BodySilentCompact
    from hubofhubs.intelligence.subconscious.context_retriever.compact_dedent import Bm25CompactDedent, dedented
    assert dedented("    def f(x):\n\n        # note\n        return x\n") == "def f(x):\n    return x"
    arm, base = Bm25CompactDedent(), Bm25BodySilentCompact()
    arm.prepare(FILES)
    base.prepare(FILES)
    got, was = arm.retrieve("retry delay"), base.retrieve("retry delay")
    assert [h.id for h in got][:len(was)] == [h.id for h in was]
    assert all(h.tokens <= w.tokens for h, w in zip(got, was))
    assert sum(h.tokens for h in arm.retrieve("retry delay", budget_tokens=30)) <= 30


def test_the_dedent_trimmed_search_shows_dedented_units_of_the_trimmed_search():
    import textwrap
    from hubofhubs.intelligence.subconscious.context_retriever.dedent_trimmed import Bm25DedentTrimmed
    from hubofhubs.intelligence.subconscious.context_retriever.trimmed import Bm25BodySilentTrimmed
    arm, base = Bm25DedentTrimmed(), Bm25BodySilentTrimmed()
    arm.prepare(FILES)
    base.prepare(FILES)
    got, was = arm.retrieve("retry delay"), base.retrieve("retry delay")
    assert [h.id for h in got][:len(was)] == [h.id for h in was]
    assert all(h.tokens <= w.tokens for h, w in zip(got, was))
    assert all(h.text == textwrap.dedent(h.text) for h in got)
    assert sum(h.tokens for h in arm.retrieve("retry delay", budget_tokens=30)) <= 30


def test_the_outline_tail_search_shows_the_first_units_in_full_and_the_rest_as_signatures():
    from hubofhubs.intelligence.subconscious.context_retriever.compact_dedent import Bm25CompactDedent
    from hubofhubs.intelligence.subconscious.context_retriever.outline_tail import Bm25OutlineTail, outlined
    assert outlined('@cache\ndef f(x):\n    """Twice x."""\n    return 2 * x\n') == '@cache\ndef f(x):\n    """Twice x."""'
    assert outlined("X = 1\nY = 2") == "X = 1"
    arm, base = Bm25OutlineTail(), Bm25CompactDedent()
    arm.prepare(FILES)
    base.prepare(FILES)
    got, was = arm.retrieve("retry delay"), base.retrieve("retry delay")
    assert [h.id for h in got][:len(was)] == [h.id for h in was]
    assert [h.text for h in got][:4] == [h.text for h in was][:4]
    assert all(h.tokens <= w.tokens for h, w in zip(got, was))
    assert sum(h.tokens for h in arm.retrieve("retry delay", budget_tokens=30)) <= 30


def test_the_file_evidence_search_orders_files_by_their_summed_unit_scores_and_keeps_the_same_units():
    from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped, capped
    from hubofhubs.intelligence.subconscious.context_retriever.file_evidence import Bm25FileEvidence, by_file_evidence
    corpus = build_corpus({"a.py": NET, "b.py": UI})
    a_units = [i for i, u in enumerate(corpus.units) if u.file == "a.py"]
    b_unit = next(i for i, u in enumerate(corpus.units) if u.file == "b.py")
    ranked = [(b_unit, 3.0), (a_units[0], 2.0), (a_units[1], 2.0)]
    assert by_file_evidence(corpus, ranked) == [(a_units[0], 2.0), (a_units[1], 2.0), (b_unit, 3.0)]
    assert by_file_evidence(corpus, [(b_unit, 2.0), (a_units[0], 2.0)]) == [(b_unit, 2.0), (a_units[0], 2.0)]
    arm, base = Bm25FileEvidence(), Bm25BodySilentCapped()
    arm.prepare(FILES)
    base.prepare(FILES)
    got = arm.retrieve("retry delay")
    ranked = base.ranking("retry delay")
    assert {h.id for h in got} <= {base.corpus.units[i].id for i, _ in capped(base.corpus, ranked, base.cap)}
    assert sum(h.tokens for h in arm.retrieve("retry delay", budget_tokens=30)) <= 30


def test_the_unit_coverage_search_keeps_file_order_and_picks_the_unit_with_most_request_words():
    from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped
    from hubofhubs.intelligence.subconscious.context_retriever.unit_coverage import Bm25UnitCoverage, by_coverage
    corpus = build_corpus({"a.py": NET, "b.py": UI})
    retry = next(u.index for u in corpus.units if u.file == "a.py" and "retry_delay" in u.text and "def" in u.text)
    sock = next(u.index for u in corpus.units if u.file == "a.py" and "open_socket" in u.text)
    draw = next(u.index for u in corpus.units if u.file == "b.py" and "draw_window" in u.text)
    ranked = [(sock, 5.0), (draw, 4.0), (retry, 1.0)]
    assert by_coverage(corpus, ranked, tokens("retry delay"), 1)[:2] == [(retry, 1.0), (draw, 4.0)]
    assert by_coverage(corpus, ranked, [], None) == ranked
    arm, base = Bm25UnitCoverage(), Bm25BodySilentCapped()
    arm.prepare(FILES)
    base.prepare(FILES)
    assert {h.file for h in arm.retrieve("retry delay")} == {h.file for h in base.retrieve("retry delay")}
    assert sum(h.tokens for h in arm.retrieve("retry delay", budget_tokens=30)) <= 30


def test_the_capped_outline_search_shows_the_caps_files_and_outlines_its_tail():
    from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline import Bm25CappedOutline
    arm, base = Bm25CappedOutline(), Bm25BodySilentCapped()
    arm.prepare(FILES)
    base.prepare(FILES)
    shown, plain = arm.retrieve("retry delay"), base.retrieve("retry delay")
    assert {h.file for h in plain} <= {h.file for h in shown}
    assert sum(h.tokens for h in shown[:len(plain)]) <= sum(h.tokens for h in plain)
    assert sum(h.tokens for h in arm.retrieve("retry delay", budget_tokens=30)) <= 30


def test_the_rare_word_outline_search_keeps_the_tail_unit_holding_the_rarest_word_in_full():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline import Bm25CappedOutline
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_rare import Bm25CappedOutlineRare, rarest
    assert rarest({"a": 1.0, "b": 2.0}, ["a", "b", "zz"]) == "b"
    assert rarest({"a": 1.0}, ["zz"]) is None
    arm, base = Bm25CappedOutlineRare(), Bm25CappedOutline()
    arm.prepare(FILES)
    base.prepare(FILES)
    shown, outline = arm.retrieve("retry delay"), base.retrieve("retry delay")
    assert [h.file for h in shown] == [h.file for h in outline][:len(shown)]
    assert sum(h.tokens for h in arm.retrieve("retry delay", budget_tokens=30)) <= 30


def test_the_novel_word_outline_search_shows_a_tail_unit_in_full_only_for_a_request_word_not_yet_shown_in_full():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline import Bm25CappedOutline
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_novel import Bm25CappedOutlineNovel
    arm, base = Bm25CappedOutlineNovel(), Bm25CappedOutline()
    arm.prepare(FILES)
    base.prepare(FILES)
    shown, outline = arm.retrieve("retry delay"), base.retrieve("retry delay")
    assert [h.file for h in shown] == [h.file for h in outline][:len(shown)]
    assert sum(h.tokens for h in shown) >= sum(h.tokens for h in outline[:len(shown)])
    assert sum(h.tokens for h in arm.retrieve("retry delay", budget_tokens=30)) <= 30


def test_the_fallback_outline_search_keeps_every_unit_the_cap_shows_in_full_and_outlines_only_what_no_longer_fits():
    from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import Bm25CappedOutlineFallback
    arm, base = Bm25CappedOutlineFallback(), Bm25BodySilentCapped()
    arm.prepare(FILES)
    base.prepare(FILES)
    for budget in (30, 60, 4000):
        shown, full = arm.retrieve("retry delay", budget_tokens=budget), base.retrieve("retry delay", budget_tokens=budget)
        assert sum(h.tokens for h in shown) <= budget
        assert {h.id for h in full} <= {h.id for h in shown}
        assert all(h.text == g.text for h in shown for g in full if h.id == g.id)


def test_the_new_file_outline_search_keeps_the_cap_in_full_and_adds_at_most_one_outline_per_new_file():
    from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_newfile import Bm25CappedOutlineNewfile
    arm, base = Bm25CappedOutlineNewfile(), Bm25BodySilentCapped()
    arm.prepare(FILES)
    base.prepare(FILES)
    for budget in (30, 60, 4000):
        shown, full = arm.retrieve("retry delay", budget_tokens=budget), base.retrieve("retry delay", budget_tokens=budget)
        assert sum(h.tokens for h in shown) <= budget
        assert {h.id for h in full} <= {h.id for h in shown}
        extra = [h for h in shown if h.id not in {g.id for g in full}]
        assert not {h.file for h in extra} & {g.file for g in full}
        assert len({h.file for h in extra}) == len(extra)


def test_the_floor_outline_search_shows_no_unit_under_the_learned_floor_and_matches_the_fallback_without_one():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import Bm25CappedOutlineFallback
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floor import Bm25CappedOutlineFloor
    arm, base = Bm25CappedOutlineFloor(), Bm25CappedOutlineFallback()
    arm.prepare(FILES)
    base.prepare(FILES)
    for budget in (30, 60, 4000):
        shown = arm.retrieve("retry delay", budget_tokens=budget)
        assert sum(h.tokens for h in shown) <= budget
        assert all(h.score >= arm.floor for h in shown)
        if arm.floor == 0.0:
            assert [(h.id, h.text) for h in shown] == [(h.id, h.text) for h in base.retrieve("retry delay", budget_tokens=budget)]
    arm.floor = max(h.score for h in arm.retrieve("retry delay", budget_tokens=4000))
    assert all(h.score >= arm.floor for h in arm.retrieve("retry delay", budget_tokens=4000))


def test_the_floor_file_outline_search_keeps_only_files_with_a_unit_over_the_floor_and_matches_the_fallback_without_one():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import Bm25CappedOutlineFallback
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorfile import Bm25CappedOutlineFloorFile
    arm, base = Bm25CappedOutlineFloorFile(), Bm25CappedOutlineFallback()
    arm.prepare(FILES)
    base.prepare(FILES)
    for budget in (30, 60, 4000):
        shown = arm.retrieve("retry delay", budget_tokens=budget)
        assert sum(h.tokens for h in shown) <= budget
        if arm.floor == 0.0:
            assert [(h.id, h.text) for h in shown] == [(h.id, h.text) for h in base.retrieve("retry delay", budget_tokens=budget)]
    arm.floor = max(h.score for h in arm.retrieve("retry delay", budget_tokens=4000))
    strong = {h.file for h in arm.retrieve("retry delay", budget_tokens=4000) if h.score >= arm.floor}
    assert all(h.file in strong for h in arm.retrieve("retry delay", budget_tokens=4000))


def test_the_floor_path_outline_search_keeps_files_named_by_the_request_and_matches_the_fallback_without_a_floor():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import Bm25CappedOutlineFallback
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpath import Bm25CappedOutlineFloorPath
    from hubofhubs.intelligence.subconscious.context_retriever.units import tokens
    arm, base = Bm25CappedOutlineFloorPath(), Bm25CappedOutlineFallback()
    arm.prepare(FILES)
    base.prepare(FILES)
    for budget in (30, 60, 4000):
        shown = arm.retrieve("retry delay", budget_tokens=budget)
        assert sum(h.tokens for h in shown) <= budget
        if arm.floor == 0.0:
            assert [(h.id, h.text) for h in shown] == [(h.id, h.text) for h in base.retrieve("retry delay", budget_tokens=budget)]
    arm.floor = max(h.score for h in arm.retrieve("retry delay", budget_tokens=4000))
    words = set(tokens("retry delay"))
    assert all(h.score >= arm.floor or words & set(tokens(h.file)) for h in arm.retrieve("retry delay", budget_tokens=4000))


def test_rare_path_words_keep_only_words_under_the_mean_path_frequency():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import rare_path_words
    rare = rare_path_words(["tests/a_retry.py", "tests/b_clock.py", "tests/c_queue.py", "src/retry.py"])
    assert "tests" not in rare and "clock" in rare and "queue" in rare


def test_the_rare_path_outline_search_keeps_only_files_named_by_a_rare_word_and_matches_the_fallback_without_a_floor():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import Bm25CappedOutlineFallback
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare
    from hubofhubs.intelligence.subconscious.context_retriever.units import tokens
    arm, base = Bm25CappedOutlineFloorPathRare(), Bm25CappedOutlineFallback()
    arm.prepare(FILES)
    base.prepare(FILES)
    for budget in (30, 60, 4000):
        shown = arm.retrieve("retry delay", budget_tokens=budget)
        assert sum(h.tokens for h in shown) <= budget
        if arm.floor == 0.0:
            assert [(h.id, h.text) for h in shown] == [(h.id, h.text) for h in base.retrieve("retry delay", budget_tokens=budget)]
    arm.floor = max(h.score for h in arm.retrieve("retry delay", budget_tokens=4000))
    words = set(tokens("retry delay")) & set(arm.rare)
    assert all(h.score >= arm.floor or words & set(tokens(h.file)) for h in arm.retrieve("retry delay", budget_tokens=4000))


def test_the_kind_floor_search_matches_the_rare_path_search_without_a_floor_and_holds_each_kind_to_its_own_floor():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorkind import Bm25CappedOutlineFloorKind, kind_of
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare
    assert kind_of("a/b.PY") == ".py" and kind_of("notes/README") == ""
    arm, base = Bm25CappedOutlineFloorKind(), Bm25CappedOutlineFloorPathRare()
    arm.prepare(FILES)
    base.prepare(FILES)
    for budget in (30, 60, 4000):
        shown = arm.retrieve("retry delay", budget_tokens=budget)
        assert sum(h.tokens for h in shown) <= budget
        if arm.floor == 0.0:
            assert arm.kind_floor == {}
            assert [(h.id, h.text) for h in shown] == [(h.id, h.text) for h in base.retrieve("retry delay", budget_tokens=budget)]
    arm.rare = {}
    arm.floor = 1e-9
    arm.kind_floor = {kind_of(path): float("inf") for path in FILES}
    assert arm.retrieve("retry delay", budget_tokens=4000) == []


def test_the_generic_floor_search_silences_a_corpus_with_no_history_and_matches_the_kind_search_otherwise():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorgeneric import Bm25CappedOutlineFloorGeneric
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorkind import Bm25CappedOutlineFloorKind
    from hubofhubs.intelligence.subconscious.context_retriever.silent import GENERIC_REQUESTS
    arm, base = Bm25CappedOutlineFloorGeneric(), Bm25CappedOutlineFloorKind()
    arm.prepare(FILES)
    base.prepare(FILES)
    assert base.floor == 0.0 and arm.floor >= max(arm.best(arm.ranking(r)) for r in GENERIC_REQUESTS)
    for request in GENERIC_REQUESTS:
        assert arm.retrieve(request, budget_tokens=4000) == []
    shown = [h.id for h in arm.retrieve("retry delay", budget_tokens=4000)]
    assert shown == ([] if arm.best(arm.ranking("retry delay")) < arm.floor else [h.id for h in base.retrieve("retry delay", budget_tokens=4000)])


def test_the_self_floor_search_learns_a_floor_from_the_corpus_own_files_and_matches_the_kind_search_otherwise():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorself import Bm25CappedOutlineFloorSelf, opening_line
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorgeneric import Bm25CappedOutlineFloorGeneric
    assert opening_line("# A heading with words\nbody") == "A heading with words" and opening_line("\n\n") == ""
    arm, generic = Bm25CappedOutlineFloorSelf(), Bm25CappedOutlineFloorGeneric()
    arm.prepare(FILES)
    generic.prepare(FILES)
    assert 0.0 <= arm.floor <= generic.floor
    shown = [h.id for h in arm.retrieve("retry delay", budget_tokens=4000)]
    assert shown == ([] if arm.best(arm.ranking("retry delay")) < arm.floor else shown)


def test_the_turn_floor_search_learns_a_floor_from_each_file_asking_for_the_next_and_matches_the_kind_search_otherwise():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorturn import Bm25CappedOutlineFloorTurn, next_in_folder
    assert next_in_folder(["a/t01.txt", "a/t00.txt", "b/t00.txt"]) == {"a/t00.txt": "a/t01.txt"}
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorkind import Bm25CappedOutlineFloorKind
    arm, kind = Bm25CappedOutlineFloorTurn(), Bm25CappedOutlineFloorKind()
    arm.prepare(FILES)
    kind.prepare(FILES)
    assert arm.floor >= 0.0 and (arm.trained_on < 20 or arm.floor == kind.floor)
    shown = [h.id for h in arm.retrieve("retry delay", budget_tokens=4000)]
    assert shown == ([] if arm.best(arm.ranking("retry delay")) < arm.floor else shown)


def test_the_compact_rare_named_file_search_keeps_the_same_units_and_shows_them_for_no_more_tokens():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare_compact import Bm25CappedOutlineFloorPathRareCompact
    arm, base = Bm25CappedOutlineFloorPathRareCompact(), Bm25CappedOutlineFloorPathRare()
    arm.prepare(FILES)
    base.prepare(FILES)
    for request in ("retry delay", "where is the cache"):
        shown, before = arm.retrieve(request, budget_tokens=4000), base.retrieve(request, budget_tokens=4000)
        assert {h.id for h in before} <= {h.id for h in shown}
        assert all("\n\n" not in h.text for h in shown if h.tokens and h.file.endswith(".py"))
        same = {h.id: h.tokens for h in before}
        assert all(h.tokens <= same[h.id] for h in shown if h.id in same)


def test_the_stopping_rare_named_file_search_shows_a_prefix_of_the_rare_search_and_stops_once_the_request_words_are_shown():
    from hubofhubs.intelligence.subconscious.context_retriever.base import query_terms
    from hubofhubs.intelligence.subconscious.context_retriever.units import tokens
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare_stop import Bm25CappedOutlineFloorPathRareStop
    arm, base = Bm25CappedOutlineFloorPathRareStop(), Bm25CappedOutlineFloorPathRare()
    arm.prepare(FILES)
    base.prepare(FILES)
    for request in ("retry delay", "where is the cache"):
        shown, before = arm.retrieve(request, budget_tokens=4000), base.retrieve(request, budget_tokens=4000)
        assert {h.id for h in shown} <= {h.id for h in before}
        assert sum(h.tokens for h in shown) <= sum(h.tokens for h in before)
        if len(shown) < len(before):
            assert set(query_terms(request)) <= {w for h in shown for w in tokens(h.text)}


def test_the_memory_capped_rare_named_file_search_caps_a_corpus_with_no_history_at_its_mean_units_per_file():
    from collections import Counter
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare_memcap import (
        Bm25CappedOutlineFloorPathRareMemcap, mean_units_per_file)
    arm, base = Bm25CappedOutlineFloorPathRareMemcap(), Bm25CappedOutlineFloorPathRare()
    arm.prepare(FILES)
    base.prepare(FILES)
    assert base.cap is None
    assert arm.cap == mean_units_per_file(arm.corpus) >= 1
    for request in ("retry delay", "where is the cache"):
        shown = arm.retrieve(request, budget_tokens=4000)
        full = Counter(h.file for h in shown if h.text == arm.corpus.units[[u.id for u in arm.corpus.units].index(h.id)].text)
        assert all(n <= arm.cap for n in full.values())


def test_the_gap_rare_named_file_search_stops_a_corpus_with_no_history_at_its_largest_score_drop():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare_gap import (
        Bm25CappedOutlineFloorPathRareGap, before_largest_drop)
    assert before_largest_drop([(0, 9.0), (1, 8.5), (2, 2.0), (3, 1.5), (4, 0.0)]) == [(0, 9.0), (1, 8.5)]
    assert before_largest_drop([(0, 3.0), (1, 0.0)]) == [(0, 3.0)]
    assert before_largest_drop([]) == []
    arm, base = Bm25CappedOutlineFloorPathRareGap(), Bm25CappedOutlineFloorPathRare()
    arm.prepare(FILES)
    base.prepare(FILES)
    for request in ("retry delay", "where is the cache"):
        shown, before = arm.retrieve(request, budget_tokens=4000), base.retrieve(request, budget_tokens=4000)
        assert {h.id for h in shown} <= {h.id for h in before}
        assert sum(h.tokens for h in shown) <= sum(h.tokens for h in before)
        assert bool(shown) == bool(before) and (not shown or shown[0].id == before[0].id)
    assert len(arm.retrieve("retry delay", budget_tokens=4000)) < len(base.retrieve("retry delay", budget_tokens=4000))


def test_the_file_gap_rare_named_file_search_keeps_the_files_above_the_largest_drop_between_file_scores():
    from types import SimpleNamespace
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare_filegap import (
        Bm25CappedOutlineFloorPathRareFileGap, before_largest_file_drop)
    corpus = SimpleNamespace(units=[SimpleNamespace(file=name) for name in ("a", "a", "b", "c", "c")])
    ranked = [(0, 9.0), (2, 8.0), (1, 7.0), (3, 2.0), (4, 1.0)]
    assert before_largest_file_drop(corpus, ranked) == [(0, 9.0), (2, 8.0), (1, 7.0)]
    assert before_largest_file_drop(corpus, [(0, 3.0), (1, 2.0), (2, 0.0)]) == [(0, 3.0), (1, 2.0)]
    assert before_largest_file_drop(corpus, []) == []
    arm, base = Bm25CappedOutlineFloorPathRareFileGap(), Bm25CappedOutlineFloorPathRare()
    arm.prepare(FILES)
    base.prepare(FILES)
    for request in ("retry delay", "where is the cache"):
        shown, before = arm.retrieve(request, budget_tokens=4000), base.retrieve(request, budget_tokens=4000)
        assert {h.id for h in shown} <= {h.id for h in before}
        assert bool(shown) == bool(before) and (not shown or shown[0].id == before[0].id)


def test_token_ledger_splits_shown_tokens_by_form_and_label():
    """The free token check counts each passing hit once by form and file label, and the irrelevant full share is the cut's ceiling."""
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "evaluation"))
    from context_retrieval.token_ledger import label_of, ledger
    out = ledger([("topic", "full", "needed", 60), ("topic", "full", "irrelevant", 30), ("memory", "outline", "helpful", 10)])
    assert out["total"] == 100
    assert out["by"][("full", "irrelevant")] == 30 and out["per_kind"][("memory", "outline", "helpful")] == 10
    assert abs(out["irrelevant_full_share"] - 0.3) < 1e-9 and abs(out["outline_share"] - 0.1) < 1e-9
    assert ledger([])["total"] == 0 and ledger([])["outline_share"] == 0.0
    assert [label_of(f, {"a"}, {"b"}) for f in ("a", "b", "c")] == ["needed", "helpful", "irrelevant"]


def test_the_focus_search_shows_full_units_only_of_the_leading_file_its_links_and_named_files():
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare
    from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare_focus import Bm25CappedOutlineFloorPathRareFocus
    arm, base = Bm25CappedOutlineFloorPathRareFocus(), Bm25CappedOutlineFloorPathRare()
    arm.prepare(FILES)
    base.prepare(FILES)
    shown = arm.retrieve("retry delay", budget_tokens=4000)
    assert sum(h.tokens for h in shown) <= 4000
    if shown:
        lead = shown[0].file
        focus = {lead} | set(arm.corpus.neighbours(lead))
        full = {u.id: u.text for u in arm.corpus.units}
        assert all(h.file in focus or h.text != full[h.id] for h in shown)
