"""The capped silent keyword search that picks, inside each shown file, the unit holding the most of the request's distinct words."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, query_terms, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus


def by_coverage(corpus: Corpus, ranked: Sequence[tuple], terms: Sequence[str], cap: Optional[int]) -> List[tuple]:
    """The ranking with files kept in the order of their best unit, and inside each file the ``cap`` units that hold the most distinct
    request terms in their title and body (the unit score breaks a tie, then the ranking order). No constant: the cap is the learned one.
    With no cap every unit of a file is kept, so the ranking is returned unchanged."""
    if cap is None:
        return list(ranked)
    wanted = set(terms)
    order: Dict[str, int] = {}
    groups: Dict[str, List[tuple]] = {}
    for position, (index, score) in enumerate(ranked):
        unit = corpus.units[index]
        order.setdefault(unit.file, len(order))
        covered = len(wanted & (set(unit.fields.get("title", ())) | set(unit.fields.get("body", ()))))
        groups.setdefault(unit.file, []).append((covered, score, -position, index))
    out: List[tuple] = []
    for name in sorted(groups, key=order.get):
        best = sorted(groups[name], reverse=True)
        out.extend((index, score) for _, score, _, index in best[:cap])
    return out


@implementation("retrieve-context-within-a-token-budget", "bm25_unit_coverage")
class Bm25UnitCoverage(Bm25BodySilentCapped):
    """The selected capped silent search with the same floor, cap and file order, whose kept units of a file are the ones that hold the most
    of the request's distinct words rather than the highest scores, so a unit matched on one repeated name gives way to the part of the file
    the whole request is about."""
    REQUIRES = ()

    def retrieve(self, query: str, files: Optional[Mapping[str, str]] = None, budget_tokens: int = DEFAULT_BUDGET,
                 history: Sequence[Mapping[str, Any]] = (), meta: Optional[Mapping[str, Mapping[str, Any]]] = None,
                 request: Optional[Mapping[str, Any]] = None) -> List[Hit]:
        if files is not None:
            self.prepare(files, history, meta)
        self.begin(request)
        if self.corpus is None:
            raise ValueError("retrieve needs files the first time (or prepare(files) beforehand)")
        ranked = self.ranking(query)
        if self.best(ranked) < self.floor:
            return []
        return within_budget(self.corpus, by_coverage(self.corpus, ranked, query_terms(query), self.cap), budget_tokens)
