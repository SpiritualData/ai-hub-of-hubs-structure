"""The fallback outline search that shows no unit, in full or as an outline, scoring under the silence floor the arm already learned for the
whole request, so the room a weak match would fill stays empty."""
from __future__ import annotations

from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import Bm25CappedOutlineFallback, within_budget_fallback


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floor")
class Bm25CappedOutlineFloor(Bm25CappedOutlineFallback):
    """``bm25_capped_outline_fallback`` (same units, ranking, floor, cap, full units and outline fill) walked only over the units that score at
    least the learned silence floor: the floor that decides whether a request is answered also decides which units are worth showing. A corpus
    with no floor (too little history) ranks exactly as the fallback. No new constant."""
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
        strong = [(index, score) for index, score in ranked if score >= self.floor]
        return within_budget_fallback(self.corpus, capped(self.corpus, strong, self.cap), budget_tokens)
