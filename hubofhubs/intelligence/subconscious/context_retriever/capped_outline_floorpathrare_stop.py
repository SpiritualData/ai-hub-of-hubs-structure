"""The rare named file floor outline search whose outline fill stops once the units already shown hold every word of the request, so room the
answer never uses is not spent on more outlines (the token lever on the seat's highest passing arm, a cut that does not refill)."""
from __future__ import annotations

from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, query_terms, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.outline_tail import outlined
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens, tokens_of
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare


def within_budget_fallback_stop(corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int, terms: Sequence[str]) -> List[Hit]:
    """As ``capped_outline_fallback.within_budget_fallback``, except that the outline fill is skipped or stopped as soon as the shown text
    (the cap's full units, then each outline added) holds every request term. The cap's own pick is unchanged; the hits come back in rank order."""
    full = within_budget(corpus, ranked, budget_tokens)
    taken = {hit.id for hit in full}
    order = {corpus.units[index].id: position for position, (index, _) in enumerate(ranked)}
    wanted = set(terms)
    for hit in full:
        wanted -= set(tokens(hit.text))
    hits, spent, misses = list(full), sum(hit.tokens for hit in full), 0
    for index, score in ranked:
        if not wanted:
            break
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
        wanted -= set(tokens(text))
    return sorted(hits, key=lambda hit: order[hit.id])


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorpathrare_stop")
class Bm25CappedOutlineFloorPathRareStop(Bm25CappedOutlineFloorPathRare):
    """``bm25_capped_outline_floorpathrare`` (same units, ranking, floor, rare named files and cap, full units unchanged) whose outline fill
    stops once the shown units hold every request term. What it shows is always a prefix of what the rare arm shows. No new constant."""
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
        terms = query_terms(query)
        words = set(terms) & set(self.rare)
        named = {path for path in self.corpus.files if words & set(tokens(path))}
        kept = [(index, score) for index, score in ranked if score >= self.floor or self.corpus.units[index].file in named]
        return within_budget_fallback_stop(self.corpus, capped(self.corpus, kept, self.cap), budget_tokens, terms)
