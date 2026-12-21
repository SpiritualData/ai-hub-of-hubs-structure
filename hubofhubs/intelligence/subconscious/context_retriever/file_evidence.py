"""The capped silent keyword search that orders files by all their evidence: a file whose several units match outranks one with a single strong unit."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped, capped
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus


def by_file_evidence(corpus: Corpus, ranked: Sequence[tuple]) -> List[tuple]:
    """The capped ranking regrouped by file: files in order of the summed scores of their kept units (first appearance breaks a tie), each
    file's units best first. No constant: the units summed are exactly the ones the cap keeps."""
    order: Dict[str, int] = {}
    total: Dict[str, float] = {}
    groups: Dict[str, List[tuple]] = {}
    for index, score in ranked:
        name = corpus.units[index].file
        order.setdefault(name, len(order))
        total[name] = total.get(name, 0.0) + score
        groups.setdefault(name, []).append((index, score))
    return [unit for name in sorted(groups, key=lambda n: (-total[n], order[n])) for unit in groups[name]]


@implementation("retrieve-context-within-a-token-budget", "bm25_file_evidence")
class Bm25FileEvidence(Bm25BodySilentCapped):
    """The selected capped silent search with files ordered by the sum of their kept units' scores instead of by their best unit, so a file the
    request touches in several places comes before one that matches once. Floor, cap and unit scores unchanged; only the order changes."""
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
        return within_budget(self.corpus, by_file_evidence(self.corpus, capped(self.corpus, ranked, self.cap)), budget_tokens)
