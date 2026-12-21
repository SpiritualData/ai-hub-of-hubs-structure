"""The selected capped silent keyword search with the outline tail's token cut: the same units, ranking, floor and cap, the first few units
shown in full and every later code unit only by its signature lines and the first line of its docstring."""
from __future__ import annotations

from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit
from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped, capped
from hubofhubs.intelligence.subconscious.context_retriever.outline_tail import within_budget_outline


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline")
class Bm25CappedOutline(Bm25BodySilentCapped):
    """The selected capped silent search whose units past the outline tail's ``FULL_UNITS`` are outlines. Unlike the outline tail it keeps the
    cap's own units (not compact ones), so it tells whether the token cut alone keeps the cap's passes. No new constant."""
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
        return within_budget_outline(self.corpus, capped(self.corpus, ranked, self.cap), budget_tokens)
