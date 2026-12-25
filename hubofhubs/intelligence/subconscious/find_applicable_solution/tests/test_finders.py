"""The hub's finders of applicable solutions, run for real: the lexical ranking and, where the embedding model is on this machine, the dense one are fused as in the Context
Retriever; nothing is mocked except the model, which a test replaces with a function that answers in the judge's JSON. The Model Judge's reading of a reply, the judged finder's
order, ESOI's hook resolving to the hub's finder once the hub is imported, and the scoring weights of the evaluation."""
import json
import sys
from pathlib import Path

from esoi.understanding.find_applicable_solution import find_applicable

import hubofhubs
from hubofhubs.intelligence.subconscious.find_applicable_solution import applicability, fused, judged

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT))


def entry(ident, kind, title, summary, refs=(), **more):
    return {"id": ident, "kind": kind, "intent": "esoi", "title": title, "summary": summary, "refs": list(refs), "digest": ident, **more}


ENTRIES = [
    entry("prob-cannot-find-existing", "problem", "Existing solutions go unfound", "A writer cannot tell which existing solution already covers the need they are specifying.", ["search-specifications"]),
    entry("ideal-need-met-once", "ideal", "Each need is met once", "Every need is met by the solution that already exists, never by a copy.", ["search-specifications"]),
    entry("search-specifications", "solution", "Search specifications", "Bring each reader the specifications that bear on their task.", ["prob-cannot-find-existing", "ideal-need-met-once"],
          purpose="Bring each reader the specifications that bear on their task.", approach="Rank specifications by their bearing on a task.", parameters="result_count (How many are returned)"),
    entry("keep-specifications-beside-code", "solution", "Keep specifications beside the code", "Store each specification in the folder of the code it describes.", [],
          purpose="Store each specification in the folder of the code it describes.", approach="Place records next to code.", parameters=""),
    entry("provide-measuring-solutions", "solution", "Provide measuring solutions", "Keep measures in one hierarchy that every metric reuses.", [],
          purpose="Keep measures in one hierarchy that every metric reuses.", approach="Hold every measure once.", parameters=""),
]
SOLUTIONS = [e for e in ENTRIES if e["kind"] == "solution"]


def test_the_plain_finder_returns_the_solution_that_shares_the_purpose_first_with_a_relative_likelihood():
    found = fused.find(SOLUTIONS, "bring the reader the specifications that bear on the task", count=3)
    assert found[0]["id"] == "search-specifications" and found[0]["likelihood"] == 1.0
    assert [c["likelihood"] for c in found] == sorted((c["likelihood"] for c in found), reverse=True) and all(c["adapting_parameter"] == "" for c in found)


def test_given_problems_and_ideals_count_through_the_specifications_they_link_to():
    found = fused.find(ENTRIES, "store things", ideals="every need is met by the solution that already exists", count=5)
    assert [c["id"] for c in found if c["id"] in {s["id"] for s in SOLUTIONS}][0] == "search-specifications"


def test_an_empty_purpose_or_no_entries_returns_nothing():
    assert fused.find(SOLUTIONS, "  ", count=3) == [] and fused.find([], "anything", count=3) == []


def reply(**by_id):
    return json.dumps({"judgements": [{"candidate": i, "likelihood": v[0], "reason": "because.", "adapting_parameter": v[1]} for i, v in by_id.items()]})


def test_the_judge_reads_only_valid_levels_and_drops_parameters_the_candidate_lacks():
    got = applicability.read_reply(reply(**{"search-specifications": (0.75, "result_count=3"), "keep-specifications-beside-code": (0.6, ""), "provide-measuring-solutions": (0.5, "nothing=1")}), SOLUTIONS)
    assert got["search-specifications"] == {"likelihood": 0.75, "reason": "because.", "adapting_parameter": "result_count=3"}
    assert "keep-specifications-beside-code" not in got                              # 0.6 is not a level: unjudged, never guessed
    assert got["provide-measuring-solutions"]["adapting_parameter"] == ""            # a parameter the candidate does not have is dropped
    assert applicability.read_reply("not json", SOLUTIONS) == {}


def test_the_prompt_carries_the_origin_problems_and_ideals_of_each_candidate_and_no_em_dash():
    text = applicability.prompt_for("find the existing solution", SOLUTIONS, {e["id"]: e for e in ENTRIES})
    assert "Existing solutions go unfound" in text and "Each need is met once" in text and "result_count" in text and "—" not in text


def applied(text):
    """What the model answers when asked through Apply philosophy: the judgement (the hub's JSON as text) and the assumptions it applied."""
    return json.dumps({"judgement": text, "assumptions_applied": [{"id": "epistemology-diverse-coverage", "how": "each candidate is read through its own problems and ideals"}]})


def test_the_judged_finder_orders_by_the_judges_likelihood_and_returns_the_adapting_parameter(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path))
    seen = []
    ask = lambda prompt: seen.append(prompt) or applied(reply(**{"keep-specifications-beside-code": (0.25, ""), "search-specifications": (1.0, "result_count=3"), "provide-measuring-solutions": (0.0, "")}))
    found = judged.find(ask, ENTRIES, "bring the reader the specifications", count=2, pool=3)
    assert [c["id"] for c in found][0] == "search-specifications" and len(found) == 2
    assert found[0]["adapting_parameter"] == "result_count=3"
    assert "Interpretive framework" in seen[0] and "ontology-structure" in seen[0]      # the judge judges inside the framework the call carries, through Apply philosophy


def test_esoi_calls_the_hubs_finder_once_the_hub_is_imported():
    assert find_applicable.adopted_by_call["finder"] is not None
    found = find_applicable.find(ENTRIES, "bring each reader the specifications that bear on their task", count=3, finder=None)
    assert found and found[0]["id"] in {"search-specifications", "prob-cannot-find-existing"}


def test_the_rank_weights_follow_d4_and_sum_to_one():
    from evaluation.find_applicable_solution.run import score_job, weights
    assert weights(5) == [0.5, 0.25, 0.125, 0.0625, 0.0625] and abs(sum(weights(7)) - 1) < 1e-12
    assert score_job(["a", "b"], {"a": 1.0, "b": 0.0}) == 1.0 and score_job(["b", "a"], {"a": 1.0, "b": 0.0}) < 1.0 and score_job([], {"a": 0.0}) == 1.0


def test_a_reply_that_cannot_be_read_is_asked_again_and_not_answered_from_what_was_kept(tmp_path, monkeypatch):
    """A kept unreadable judgement answered every retry, and every later request, with itself."""
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path))
    by_id = {e["id"]: e for e in ENTRIES}
    judged_well = reply(**{"search-specifications": (1.0, "")})
    applicability.judge_once(lambda prompt: applied("not json"), "seed", "bring the reader the specifications", SOLUTIONS[:1], by_id)
    one = [by_id["search-specifications"]]
    applicability.judge_once(lambda prompt: applied("not json"), "seed", "a purpose asked before", one, by_id)
    got = applicability.judge_once(lambda prompt: applied(judged_well if "could not be read" in prompt else "not json"), "seed", "a purpose asked before", one, by_id)
    assert got["search-specifications"]["likelihood"] == 1.0


def test_a_failed_call_the_next_one_makes_good_does_not_fail_the_judge(tmp_path, monkeypatch):
    """One reply in about ten without a judgement failed a whole match, though the second ask had judged every candidate."""
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path))
    one = [next(e for e in ENTRIES if e["id"] == "search-specifications")]
    replies = iter(["no judgement here", applied(reply(**{"search-specifications": (1.0, "")}))])
    got = applicability.judge_once(lambda prompt: next(replies), "seed", "one that fails once", one, {e["id"]: e for e in ENTRIES})
    assert "__error__" not in got and got["search-specifications"]["likelihood"] == 1.0


def test_the_hubs_own_form_given_alone_is_the_judgement(tmp_path, monkeypatch):
    """The model at times answers with the inner object only, which was thrown away as a failed call."""
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path))
    one = [next(e for e in ENTRIES if e["id"] == "search-specifications")]
    alone = "```json\n" + reply(**{"search-specifications": (0.75, "")}) + "\n```"
    got = applicability.judge_once(lambda prompt: alone, "seed", "one that answers with the inner form", one, {e["id"]: e for e in ENTRIES}, attempts=1)
    assert "__error__" not in got and got["search-specifications"]["likelihood"] == 0.75
    assert applicability.in_its_place("no object") == "no object" and applicability.in_its_place(applied("x")) == applied("x")
