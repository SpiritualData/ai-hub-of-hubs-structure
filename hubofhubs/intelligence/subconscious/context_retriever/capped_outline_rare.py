"""The capped outline search whose tail unit is shown in full when it holds the request's rarest word, so a changed line the outline would
hide stays visible where the request names it."""
from __future__ import annotations

from typing import Any, Callable, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, query_terms
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline import Bm25CappedOutline
from hubofhubs.intelligence.subconscious.context_retriever.compact_dedent import dedented
from hubofhubs.intelligence.subconscious.context_retriever.outline_tail import FULL_UNITS, outlined
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens_of


def rarest(idf: Mapping[str, float], terms: Sequence[str]) -> Optional[str]:
    """The request word found in the corpus with the highest inverse document frequency; none when no request word is in the corpus."""
    known = [t for t in terms if t in idf]
    return max(known, key=lambda t: idf[t]) if known else None


def within_budget_outline_keep(corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int, keep: Callable[[int], bool]) -> List[Hit]:
    """As ``outline_tail.within_budget_outline``, except a tail unit ``keep`` (given the unit's index) says to show is shown in full. Kept in
    this file so the arms on the shared outline module stay current."""
    hits: List[Hit] = []
    spent, misses = 0, 0
    for index, score in ranked:
        unit = corpus.units[index]
        code = unit.file.endswith(".py")
        text = dedented(unit.text, code) or unit.text
        if code and len(hits) >= FULL_UNITS and not keep(index):
            text = outlined(text) or text
        cost = tokens_of(text)
        if spent + cost > budget_tokens:
            misses += 1
            if misses >= 25:
                break
            continue
        hits.append(Hit(unit.id, unit.file, unit.start, float(score), cost, text))
        spent += cost
    return hits


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_rare")
class Bm25CappedOutlineRare(Bm25CappedOutline):
    """``bm25_capped_outline`` (same units, ranking, floor, cap and outline tail) except that a tail unit holding the request's rarest word is
    shown in full. No new constant: the rarest word is the one with the highest inverse document frequency in the body index."""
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
        word = rarest(self.indexes["body"].idf, query_terms(query))
        units = self.corpus.units
        return within_budget_outline_keep(self.corpus, capped(self.corpus, ranked, self.cap), budget_tokens,
                                          lambda index: bool(word) and word in units[index].fields["body"])
