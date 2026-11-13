"""A request that names a term defined in the files around the work: intake places it, the planner answers from the sources, Delegation writes the reply from them
with one model call that carries the meaning, and Goal Completion is met; a name nothing defines is not met. The last test runs the real front door with a real
model and is skipped unless AHOHS_LIVE=1."""
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.the_intelligence.critical_thinking.goal_completion.goal_completion import EvidenceStandard  # noqa: E402
from hubofhubs.the_intelligence.mind.context_intake.intake import OneView  # noqa: E402
from hubofhubs.the_intelligence.mind.delegation.delegation import ToTools  # noqa: E402
from hubofhubs.the_intelligence.mind.planner.planning import CueRouter  # noqa: E402
from hubofhubs.the_self.role_understanding.term_grounding import ground_terms  # noqa: E402


class Plumbing:
    def __init__(self):
        self.prompts = []

    def ask(self, prompt, tier):
        self.prompts.append((prompt, tier))
        return "ZQE is the Zonal Queue Exchange; it moves jobs between zones in order."


def run_flow(request, folder):
    terms = ground_terms(request, folder)
    context = OneView().take(request, prepared={"terms": terms})
    pieces = CueRouter().plan(request, context)
    plumbing = Plumbing()
    results = ToTools(tools=None, science=None, plumbing=plumbing).delegate(pieces, context=context)
    return terms, results, plumbing


def test_a_name_defined_beside_the_work_is_answered_from_its_sources_and_the_goal_is_met(tmp_path):
    (tmp_path / "tools" / "zonal").mkdir(parents=True)
    (tmp_path / "tools" / "zonal" / "README.md").write_text("Zonal Queue Exchange (ZQE) is the broker that moves jobs between zones in order.\n", encoding="utf-8")
    (tmp_path / "work").mkdir()
    terms, results, plumbing = run_flow("In what ways is ZQE more capable than a cron job?", str(tmp_path / "work"))
    prompt, tier = plumbing.prompts[0]
    assert "ZQE stands for: Zonal Queue Exchange" in prompt and tier == "balanced"
    assert results[0]["met"] and "Zonal Queue Exchange" in results[0]["text"]
    assert EvidenceStandard().check("goal", "", {"text": results[0]["text"], "terms": terms})["met"] is True


def test_a_name_nothing_defines_is_not_a_met_goal_even_when_the_reply_reads_well(tmp_path):
    (tmp_path / "work").mkdir()
    terms, results, plumbing = run_flow("What does WVTQ stand for?", str(tmp_path / "work"))
    assert terms[0]["grounded"] is False
    verdict = EvidenceStandard().check("goal", "", {"text": "WVTQ stands for something I will explain.", "terms": terms})
    assert verdict["met"] is False and "WVTQ" in verdict["reason"]


@pytest.mark.skipif("live" not in " ".join(sys.argv), reason="live: a real model call through the front door; run with -k live")
def test_live_front_door_places_the_hubs_own_names(tmp_path):
    for name, expected in (("AHOHS", "AI Hub of Hubs Structure"), ("ESOI", "Evolvable Structure that Optimizes Intent")):
        done = subprocess.run([sys.executable, "-m", "hubofhubs.the_self.assembler.cli", "run", "--json", f"What does {name} stand for?"], cwd=tmp_path, capture_output=True,
                              text=True, timeout=300, env={"PATH": "/usr/local/bin:/usr/bin:/bin", "HOME": str(Path.home()), "PYTHONPATH": str(Path(__file__).resolve().parents[4])})
        assert expected in done.stdout, done.stdout[-400:]
