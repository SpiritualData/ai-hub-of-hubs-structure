"""The capped search that fills the room the cap leaves with outlines, but only of code units in files nothing shown names yet, so the room is
spent on naming more files and not on a second view of a file already in front of the reader."""
from __future__ import annotations

from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import Bm25CappedOutlineFallback
from hubofhubs.intelligence.subconscious.context_retriever.outline_tail import outlined
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens_of


def within_budget_newfile(corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int) -> List[Hit]:
    """The cap's own pick (``base.within_budget``), then the room it leaves filled, in rank order with the same 25-miss stop, with the outline
    of the best-ranked passed-over code unit of each file no hit names yet; the hits come back in rank order."""
    full = within_budget(corpus, ranked, budget_tokens)
    taken, named = {hit.id for hit in full}, {hit.file for hit in full}
    order = {corpus.units[index].id: position for position, (index, _) in enumerate(ranked)}
    hits, spent, misses = list(full), sum(hit.tokens for hit in full), 0
    for index, score in ranked:
        unit = corpus.units[index]
        if unit.id in taken or unit.file in named or not unit.file.endswith(".py"):
            continue
        text = outlined(unit.text) or unit.text
        cost = tokens_of(text)
        if spent + cost > budget_tokens:
            misses += 1
            if misses >= 25:
                break
            continue
        hits.append(Hit(unit.id, unit.file, unit.start, float(score), cost, text))
        named.add(unit.file)
        spent += cost
    return sorted(hits, key=lambda hit: order[hit.id])


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_newfile")
class Bm25CappedOutlineNewfile(Bm25CappedOutlineFallback):
    """The fallback outline search (same units, ranking, floor, cap and full pick) whose filled room holds at most one outline per file, and
    none for a file the cap already shows. No new constant."""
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
        return within_budget_newfile(self.corpus, capped(self.corpus, ranked, self.cap), budget_tokens)
