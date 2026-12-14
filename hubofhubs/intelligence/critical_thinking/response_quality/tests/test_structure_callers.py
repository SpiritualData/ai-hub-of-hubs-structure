"""Structure Callers (hubofhubs/intelligence/critical_thinking/response_quality/structure_callers.py): the adapters' shapes, checked
against the real ESOI seams they are built for, and ``rate_specification`` end to end on the smallest project ``esoi init`` can build.
Every model call in these tests is scripted; nothing here reaches a real model or the network."""
import json
from pathlib import Path

import pytest

from hubofhubs.intelligence.critical_thinking.response_quality.levelled_rating import LevelledRating
from hubofhubs.intelligence.critical_thinking.response_quality.structure_callers import (
    ask_callable, model_provider, rate_specification, scale_mapping, search_judge)


# --- the adapters' shapes against the real ESOI functions -------------------------------------

def test_ask_callable_matches_solution_relevance_model_arm():
    from esoi.understanding.solution_relevance import relevance
    seen = []

    def fake_ask(prompt):
        seen.append(prompt)
        return json.dumps({"ids": []})
    classify = relevance.model_arm(ask_callable(fake_ask, tier="fast"))
    assert callable(classify)
    index = {"entries": [{"id": "sol-a", "kind": "solution", "title": "Solution A", "summary": "does a thing"}]}
    classify(index, "a request")
    assert seen and "a request" in seen[0]


def test_ask_callable_prefers_a_model_plumbing_shaped_object_over_calling_it_directly():
    class FakePlumbing:
        def __init__(self):
            self.calls = []

        def ask(self, prompt, tier=""):
            self.calls.append((prompt, tier))
            return "the answer"
    plumbing = FakePlumbing()
    ask = ask_callable(plumbing, tier="quality")
    assert ask("hello") == "the answer"
    assert plumbing.calls == [("hello", "quality")]


def test_ask_callable_falls_back_to_a_plain_callable():
    ask = ask_callable(lambda prompt: f"echo: {prompt}", tier="fast")
    assert ask("hi") == "echo: hi"


def test_model_provider_matches_command_provider_answer_shape_and_feeds_the_behaviour_judge():
    from esoi.understanding.esoi_for_ai.esoi_behaviour_judge import behaviour_judge
    seen = {}

    def fake_ask(prompt):
        seen["prompt"] = prompt
        return 'noise before {"verdict": "pass", "reason": "did the thing"}'
    provider = model_provider(fake_ask, tier="balanced")
    assert hasattr(provider, "answer")
    judge = behaviour_judge.build_judge(provider, model="any")
    passed, reason = judge({"scenario": "s", "expected_behavior": "e", "failure_mode": "f"}, "a reply")
    assert passed is True and reason == "did the thing"
    assert "SCENARIO" in seen["prompt"] or "scenario" in seen["prompt"].lower()


def test_model_provider_joins_only_user_turns_and_puts_system_first():
    seen = {}
    provider = model_provider(lambda p: (seen.__setitem__("prompt", p), "ok")[1])
    provider.answer([{"role": "system", "content": "ignored"}, {"role": "user", "content": "first"}, {"role": "user", "content": "second"}],
                     system="rules")
    assert seen["prompt"].startswith("rules")
    assert "first" in seen["prompt"] and "second" in seen["prompt"] and "ignored" not in seen["prompt"]


def test_search_judge_returns_text_holding_ids_that_spec_search_parse_ids_reads():
    from esoi.understanding.spec_search.spec_search import parse_ids
    seen = {}

    def fake_ask(prompt):
        seen["prompt"] = prompt
        return '{"ids": ["x", "y"]}'
    judge = search_judge(fake_ask, tier="fast")
    text = judge("find the right spec", ["x | candidate one", "y | candidate two"], 2)
    assert parse_ids(text, {"x", "y"}) == ["x", "y"]
    assert "find the right spec" in seen["prompt"] and "candidate one" in seen["prompt"]


# --- rate_specification, end to end on a scaffolded project -----------------------------------

@pytest.fixture
def spec_project(tmp_path):
    """The smallest real ESOI project (``esoi init``) with one metric added on the specification-quality scale, so
    ``rate_specification`` has a real config, a real scale and a real specification to rate."""
    from esoi.structure.intent_registry import config, tables
    from esoi.understanding.the_standard import scaffold
    root = tmp_path / "demo"
    scaffold.init(root, "demo", say=lambda text: None)
    path = root / "esoi" / "metrics.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    rows.append({**{c: "" for c in cols}, "metric_id": "metric-specification-quality", "name": "Specification quality",
                 "purpose": "how well a specification represents its owner", "record": "a level and reason per area",
                 "limitations": "a judgement, not a measurement",
                 "cascading_conditionals": "idea [kind=idea | scale=specification-quality | tier=1]",
                 "solution_ids": "greet-a-person"})
    tables.write_csv(path, cols, rows)
    return config.load(root)


class ScriptedRater:
    """A ResponseJudging-shaped rater whose model call is scripted: the real ``LevelledRating`` logic runs, only the reply is canned."""

    def __init__(self, ask):
        self.inner, self.ask = LevelledRating(None), ask

    def rate(self, work, questions, scale, context="", perspective=None, blind=True, ask=None):
        return self.inner.rate(work, questions, scale, context=context, perspective=perspective, blind=blind, ask=self.ask)


SOUND_REPLY = json.dumps({"ratings": [
    {"area": "Precision", "level": 1.0, "reason": "exact throughout"},
    {"area": "Efficiency", "level": 0.75, "reason": "dense, quoting \"Greet one person by name in plain text.\" as the one loose word"},
    {"area": "Clarity", "level": 1.0, "reason": "readily clear"},
]})


def test_rate_specification_records_a_blind_raters_row(spec_project):
    representative = {"name": "Ada", "background": "a careful editor", "feedback": ["wants precision"]}
    row = rate_specification(spec_project, "greet-a-person", ScriptedRater(lambda p: SOUND_REPLY), representative, by="a-tester")
    assert row is not None
    assert row["metric_id"] == "metric-specification-quality" and row["impl"] == "greet-a-person"
    assert row["judge"] == "ai" and row["role"] == "rater" and row["by"] == "a-tester" and row["blind"] == "yes"
    assert float(row["score"]) == pytest.approx(1.0 * 0.5 + 0.75 * 0.25 + 1.0 * 0.25)


def test_rate_specification_shows_the_perspective_and_the_library_scale_to_the_rater(spec_project):
    seen = {}

    def capture(prompt):
        seen["prompt"] = prompt
        return SOUND_REPLY
    representative = {"name": "Ada", "background": "a careful editor", "feedback": ["wants precision"]}
    rate_specification(spec_project, "greet-a-person", ScriptedRater(capture), representative, by="a-tester")
    assert "Ada" in seen["prompt"] and "a careful editor" in seen["prompt"] and "wants precision" in seen["prompt"]
    assert "blind rating" in seen["prompt"]            # ResponseJudging.rate's own blind line
    assert "Precision" in seen["prompt"] and "Efficiency" in seen["prompt"] and "Clarity" in seen["prompt"]


def test_rate_specification_records_nothing_when_the_rater_is_unreadable(spec_project):
    row = rate_specification(spec_project, "greet-a-person", ScriptedRater(lambda p: "not json at all"), {"name": "Ada"}, by="a-tester")
    assert row is None
    assert not (Path(spec_project.results_path).with_name("ratings.csv")).exists()


def test_rate_specification_records_nothing_when_an_area_is_left_out(spec_project):
    partial = json.dumps({"ratings": [{"area": "Precision", "level": 1.0, "reason": "exact"}]})
    row = rate_specification(spec_project, "greet-a-person", ScriptedRater(lambda p: partial), {"name": "Ada"}, by="a-tester")
    assert row is None


def test_scale_mapping_reads_the_librarys_own_scale_with_no_text_copied_into_this_module(spec_project):
    from esoi.optimization.leaderboard import tier_one
    from esoi.structure.intent_registry import registry as registry_module
    from esoi.understanding.specification_writing.interface import METRIC_ID
    loaded = registry_module.load(spec_project)
    metric = tier_one.metric_row(loaded, METRIC_ID)
    scale = tier_one.scale_of(spec_project, metric)
    mapping = scale_mapping(scale, list(scale.areas))
    values = {level["value"] for level in mapping["levels"]}
    assert values == {0.0, 0.25, 0.5, 0.75, 1.0}
    assert mapping["pass"] == 0.75
    # Precision, Efficiency and Clarity each give the base values their own, area-specific meaning in the library's own scale.
    assert set(mapping["areas"]) == {"Precision", "Efficiency", "Clarity"}
    assert mapping["areas"]["Precision"][1.0] != mapping["areas"]["Efficiency"][1.0]
