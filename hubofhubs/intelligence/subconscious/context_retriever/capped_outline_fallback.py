"""The selected capped silent search that shows every unit the cap shows, in full, and spends the room the cap leaves on the outlines of the
code units it passed over, so the changed lines the cap shows stay visible and more files are named."""
from __future__ import annotations

from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped, capped
from hubofhubs.intelligence.subconscious.context_retriever.outline_tail import outlined
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens_of


def within_budget_fallback(corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int) -> List[Hit]:
    """The cap's own pick (``base.within_budget``), then the room it leaves filled with the outlines of the code units it passed over, walked in
    rank order with the same 25-miss stop; the hits come back in rank order. Every unit the cap shows is shown, in full."""
    full = within_budget(corpus, ranked, budget_tokens)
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


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_fallback")
class Bm25CappedOutlineFallback(Bm25BodySilentCapped):
    """The selected capped silent search (same units, ranking, floor and cap) that shows exactly the cap's units in full, then outlines of the
    code units the cap passed over, in the room the cap leaves. Unlike the outline arms it never outlines a unit the cap shows. No new constant."""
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
        return within_budget_fallback(self.corpus, capped(self.corpus, ranked, self.cap), budget_tokens)
