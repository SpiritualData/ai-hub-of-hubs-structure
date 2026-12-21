"""The floor outline search that also keeps a unit scoring under the learned silence floor when its file's path names a word of the request,
so a needed file whose units all match weakly is still shown when the request names it, while weak matches in unnamed files stay cut."""
from __future__ import annotations

from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, query_terms
from hubofhubs.intelligence.subconscious.context_retriever.units import tokens
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import within_budget_fallback
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floor import Bm25CappedOutlineFloor


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorpath")
class Bm25CappedOutlineFloorPath(Bm25CappedOutlineFloor):
    """``bm25_capped_outline_floor`` (same units, ranking, floor, cap, full units and outline fill) walked over the units at or over the learned
    floor plus every unit of a file whose path shares a word with the request: the request's own words admit a file the floor would drop. A
    corpus with no floor ranks exactly as the fallback. No new constant."""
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
        words = set(query_terms(query))
        named = {unit.file for unit in self.corpus.units if words & set(tokens(unit.file))}
        kept = [(index, score) for index, score in ranked if score >= self.floor or self.corpus.units[index].file in named]
        return within_budget_fallback(self.corpus, capped(self.corpus, kept, self.cap), budget_tokens)
