"""The public score refresh: what it reads from a model page and what it leaves alone. No network."""
import importlib.util
import json
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("refresh_public_scores", Path(__file__).resolve().parents[4] / "scripts" / "refresh_public_scores.py")
refresh = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(refresh)

ENTRY = {"release": {"slug": "model-2-1", "defaultEffort": {"slug": "medium"}}, "effort": {"slug": "medium"}, "intelligenceIndex": 49.0657,
         "omniscienceHallucinationRate": 0.4268, "gdpval": 1612.44, "headline": {"outputSpeed": 157.25}, "price1mInputTokens": 2}
PAGE = 'self.push("' + json.dumps({"initialModels": [ENTRY, dict(ENTRY, effort={"slug": "max"}, intelligenceIndex=None)]},
                                   separators=(",", ":")).replace('"', '\\"') + '")'


def row(**over):
    base = dict.fromkeys(["provider", "model", "effort", "is_default", "default_source", "source", "intelligence_index", "aa_briefcase", "automationbench_aa",
                          "frontiercode_2", "terminal_bench_4", "critpt_v2_hard", "terminal_bench_science", "omniscience_accuracy",
                          "omniscience_non_hallucination", "hle_diamond", "gdpval_aa", "cost_per_task_usd", "time_per_task_s", "output_speed_tps",
                          "time_to_first_answer_token_s", "list_input_per_mtok", "list_output_per_mtok", "source_url", "source_date", "checked_on"], "")
    return dict(base, **over)


def test_a_page_gives_each_scored_effort_and_leaves_out_one_with_no_index():
    assert list(refresh.page_models(PAGE)) == [("model-2-1", "medium")]


def test_a_refresh_replaces_the_row_in_place_and_keeps_other_models_and_sources():
    old = [row(provider="p", model="model-2.1", effort="medium", source="artificial_analysis", intelligence_index="40", checked_on="2026-01-01"),
           row(provider="p", model="gone", effort="medium", source="artificial_analysis", checked_on="2026-01-01"),
           row(provider="p", model="model-2.1", effort="medium", source="other", checked_on="2026-01-01")]
    new, changed = refresh.merge(old, [("p", "model-2.1"), ("p", "gone")], refresh.page_models(PAGE), "2026-02-01")
    assert changed == ["model-2.1@medium"] and new[1:] == old[1:]
    got = new[0]
    assert (got["intelligence_index"], got["omniscience_non_hallucination"], got["gdpval_aa"], got["output_speed_tps"], got["list_input_per_mtok"]) \
        == ("49.1", "0.573", "1612.44", "157", "2")
    assert got["is_default"] == "yes" and got["checked_on"] == "2026-02-01" and got["aa_briefcase"] == ""
