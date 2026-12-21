"""The rare named file floor outline search that, on a corpus with too little labelled history to learn a silence floor (memory sessions, new
folders), walks the ranking only down to its largest drop in score, so a memory request stops at its clear matches instead of filling the
whole budget with weak ones (the token lever on the seat's highest passing arm, for the corpora that had no floor)."""
from __future__ import annotations

from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit
from hubofhubs.intelligence.subconscious.context_retriever.silent import MIN_ANSWERABLE
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import within_budget_fallback
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare


def before_largest_drop(ranked: Sequence[tuple]) -> List[tuple]:
    """The ranked units down to the last one before the largest fall in score between neighbours, over the units that score above zero.
    Derived from the ranking itself, no constant; a ranking with one positive unit is kept as it is."""
    positive = [pair for pair in ranked if pair[1] > 0]
    if len(positive) < 2:
        return list(positive)
    drops = [positive[i][1] - positive[i + 1][1] for i in range(len(positive) - 1)]
    cut = max(range(len(drops)), key=lambda i: (drops[i], -i))
    return list(positive[:cut + 1])


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorpathrare_gap")
class Bm25CappedOutlineFloorPathRareGap(Bm25CappedOutlineFloorPathRare):
    """``bm25_capped_outline_floorpathrare`` (same units, ranking, floor, cap, rare named files, full units and outline fill). Where the corpus
    learned a floor (``MIN_ANSWERABLE`` labelled changes or more) it is unchanged; where it did not, the walk stops at the largest drop in the
    ranked scores. No new constant."""
    REQUIRES = ()

    def retrieve(self, query: str, files: Optional[Mapping[str, str]] = None, budget_tokens: int = DEFAULT_BUDGET,
                 history: Sequence[Mapping[str, Any]] = (), meta: Optional[Mapping[str, Mapping[str, Any]]] = None,
                 request: Optional[Mapping[str, Any]] = None) -> List[Hit]:
        if files is not None:
            self.prepare(files, history, meta)
        if getattr(self, "trained_on", 0) >= MIN_ANSWERABLE:
            return super().retrieve(query, budget_tokens=budget_tokens, request=request)
        self.begin(request)
        if self.corpus is None:
            raise ValueError("retrieve needs files the first time (or prepare(files) beforehand)")
        kept = before_largest_drop(self.ranking(query))
        return within_budget_fallback(self.corpus, capped(self.corpus, kept, self.cap), budget_tokens)
