"""The rare named file floor outline search whose units are shown and charged without blank lines and Python comment-only lines, so the same
pick costs the reader fewer tokens and the room it frees goes to more outlines (the token lever on the seat's highest passing arm)."""
from __future__ import annotations

from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, query_terms
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.compact import within_budget_compact
from hubofhubs.intelligence.subconscious.context_retriever.outline_tail import outlined
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens, tokens_of
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare


def within_budget_fallback_compact(corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int) -> List[Hit]:
    """As ``capped_outline_fallback.within_budget_fallback``, with the cap's own pick shown and charged compacted
    (``compact.within_budget_compact``); the outlines of the code units it passed over then fill the room left, in rank order, with the same
    25-miss stop. The hits come back in rank order."""
    full = within_budget_compact(corpus, ranked, budget_tokens)
    taken = {hit.id for hit in full}
    order = {corpus.units[index].id: position for position, (index, _) in enumerate(ranked)}
    hits, spent, misses = list(full), sum(hit.tokens for hit in full), 0
    for index, score in ranked:
        unit = corpus.units[index]
        if unit.id in taken or not unit.file.endswith(".py"):
            continue
        text = outlined(unit.text) or unit.text
        cost = tokens_of(text)
        if spent + cost > budget_tokens:
            misses += 1
            if misses >= 25:
                break
            continue
        hits.append(Hit(unit.id, unit.file, unit.start, float(score), cost, text))
        spent += cost
    return sorted(hits, key=lambda hit: order[hit.id])


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorpathrare_compact")
class Bm25CappedOutlineFloorPathRareCompact(Bm25CappedOutlineFloorPathRare):
    """``bm25_capped_outline_floorpathrare`` (same units, ranking, floor, rare named files, cap and outline fill) whose full units are shown
    without blank and comment-only lines. Ranking and the kept set are unchanged; only what each unit costs the reader changes. No new constant."""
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
        words = set(query_terms(query)) & set(self.rare)
        named = {path for path in self.corpus.files if words & set(tokens(path))}
        kept = [(index, score) for index, score in ranked if score >= self.floor or self.corpus.units[index].file in named]
        return within_budget_fallback_compact(self.corpus, capped(self.corpus, kept, self.cap), budget_tokens)
