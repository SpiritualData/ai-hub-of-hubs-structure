"""The rare named file floor outline search that shows full units only for the leading file, the files linked to it and the files the request names;
every other file the cap would show in full is outlined instead (the token lever on the seat's highest passing arm: full units on files nothing
needs hold the largest share of its shown tokens)."""
from __future__ import annotations

from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, query_terms, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare
from hubofhubs.intelligence.subconscious.context_retriever.outline_tail import outlined
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens, tokens_of


def within_budget_focus(corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int, focus: set) -> List[Hit]:
    """Full units, in rank order, only of files in ``focus``; then the room left filled with the outlines of the code units passed over (those of
    files outside the focus included), with the same 25-miss stop. The hits come back in rank order."""
    full = within_budget(corpus, [pair for pair in ranked if corpus.units[pair[0]].file in focus], budget_tokens)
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


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorpathrare_focus")
class Bm25CappedOutlineFloorPathRareFocus(Bm25CappedOutlineFloorPathRare):
    """``bm25_capped_outline_floorpathrare`` (same units, ranking, floor, rare named files and cap) whose full units belong to the leading file, its
    import neighbours and the files the request names by a rare path word; the rest of the cap's pick is outlined. No new constant."""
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
        picked = capped(self.corpus, kept, self.cap)
        if not picked:
            return []
        lead = self.corpus.units[picked[0][0]].file
        focus = {lead} | set(self.corpus.neighbours(lead)) | named
        return within_budget_focus(self.corpus, picked, budget_tokens, focus)
