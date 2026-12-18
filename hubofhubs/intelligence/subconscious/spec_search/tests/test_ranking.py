"""The hub's ranking of specifications, run for real: the lexical ranking and, where the embedding model is on this machine, the dense one are fused as in the
Context Retriever; nothing is mocked. A few ESOI-style specifications are ranked for requests, ESOI's hook resolves to the ranking once the hub is imported, and a
search through ESOI's own index finds the hub's specifications."""
from pathlib import Path

from esoi.understanding.spec_search import ranking_hook, spec_index

import hubofhubs
from hubofhubs.intelligence.subconscious.spec_search import ranking as hub_ranking

ROOT = Path(__file__).resolve().parents[5]


def entry(ident, kind, title, summary, refs=()):
    return {"id": ident, "kind": kind, "intent": "esoi", "title": title, "summary": summary, "refs": list(refs), "digest": ident}


# Specifications in the shape of ESOI's own: a problem and an ideal linked to the solutions that answer them.
ENTRIES = [
    entry("prob-cannot-find-existing", "problem", "Existing solutions go unfound", "A writer cannot tell which existing solution already covers the need they are specifying.",
          ["search-specifications", "search-by-name"]),
    entry("ideal-need-met-once", "ideal", "Each need is met once", "Every need is met by the solution that already exists, never by a copy.", ["search-specifications"]),
    entry("ideal-names-are-short", "ideal", "Names are short", "Every name is one short phrase a person can say.", ["search-by-name"]),
    entry("search-specifications", "solution", "Search specifications", "Bring each reader the specifications that bear on their task.",
          ["prob-cannot-find-existing", "ideal-need-met-once"]),
    entry("search-by-name", "solution", "Search by name", "Return the solution whose name was typed.", ["prob-cannot-find-existing", "ideal-names-are-short"]),
    entry("prob-metric-cost", "problem", "Measuring costs too much", "Every solution gets its own metric, which doubles the number of solutions and the cost of running them.", ["provide-measuring-solutions"]),
    entry("ideal-measure-once", "ideal", "Measures are written once", "A measure is written once and reused by every solution that needs it.", ["provide-measuring-solutions"]),
    entry("provide-measuring-solutions", "solution", "Provide measuring solutions", "Keep measures in one hierarchy that every metric reuses.", ["prob-metric-cost", "ideal-measure-once"]),
    entry("prob-specs-drift", "problem", "Specifications drift from the code", "When code changes the specification that describes it is left out of date.", ["keep-specifications-beside-code"]),
    entry("keep-specifications-beside-code", "solution", "Keep specifications beside the code", "Store each specification in the folder of the code it describes.", ["prob-specs-drift"]),
]


def order(request, k=10):
    return [i for i, _ in hub_ranking.ranking(ENTRIES, request, k)]


def test_a_request_is_ranked_by_the_problem_it_states_before_anything_else():
    found = order("a writer cannot tell which existing solution already covers the need they are specifying")
    solutions = [i for i in found if i in {"search-specifications", "search-by-name", "provide-measuring-solutions", "keep-specifications-beside-code"}]
    assert found[0] in {"prob-cannot-find-existing", "search-specifications", "search-by-name"}
    assert solutions[0] in {"search-specifications", "search-by-name"}
    assert solutions.index("provide-measuring-solutions") > solutions.index("search-specifications")


def test_ideals_settle_the_order_among_solutions_of_one_problem():
    found = order("existing solution not found: every need should be met by the solution that already exists, never by a copy")
    assert found.index("search-specifications") < found.index("search-by-name")


def test_each_problem_brings_its_own_solution_first():
    assert order("every solution gets its own metric and running them all costs too much")[0] in {"prob-metric-cost", "provide-measuring-solutions", "ideal-measure-once"}
    first_solution = [i for i in order("the specification is left out of date when the code changes") if i.endswith("code") or i.startswith("provide") or i.startswith("search")][0]
    assert first_solution == "keep-specifications-beside-code"


def test_scores_are_best_first_and_nothing_bears_on_an_unrelated_request():
    scored = hub_ranking.ranking(ENTRIES, "a writer cannot tell which existing solution covers the need", 5)
    assert [s for _, s in scored] == sorted((s for _, s in scored), reverse=True) and len(scored) <= 5
    assert hub_ranking.ranking(ENTRIES, "zebra quantum bakery", 5) == []
    assert hub_ranking.ranking([], "anything", 5) == [] and hub_ranking.ranking(ENTRIES, "   ", 5) == []


def test_esoi_resolves_its_adopted_ranking_to_the_hub_once_the_hub_is_imported():
    assert hubofhubs.run is not None
    assert ranking_hook.adopted() is hub_ranking.ranking
    assert ranking_hook.rank(ENTRIES, "a writer cannot tell which existing solution covers the need", 3)


def test_esoi_specification_search_over_the_hubs_own_records_no_longer_raises_not_adopted():
    from esoi.structure.intent_registry import config
    index = spec_index.build(config.load(ROOT))
    found = spec_index.find_specs(index, "answers claim sources that nobody can check", k=5)
    assert found and all(f["id"] in {e["id"] for e in index["entries"]} for f in found)
