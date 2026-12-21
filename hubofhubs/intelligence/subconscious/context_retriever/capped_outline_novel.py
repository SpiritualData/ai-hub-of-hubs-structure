"""The capped outline search whose tail unit is shown in full when it holds a request word that no unit already shown in full holds, so each
request word gets at least one full view before the outline hides it."""
from __future__ import annotations

from typing import Any, Iterable, List, Mapping, Optional, Sequence, Set

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, query_terms
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline import Bm25CappedOutline
from hubofhubs.intelligence.subconscious.context_retriever.compact_dedent import dedented
from hubofhubs.intelligence.subconscious.context_retriever.outline_tail import FULL_UNITS, outlined
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens_of


def within_budget_outline_novel(corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int, terms: Iterable[str]) -> List[Hit]:
    """As ``outline_tail.within_budget_outline``, except a tail code unit holding a request word not yet held by a unit shown in full is shown
    in full. Only units that fit the budget count as shown. Kept in this file so the arms on the shared outline module stay current."""
    wanted: Set[str] = set(terms)
    seen: Set[str] = set()
    hits: List[Hit] = []
    spent, misses = 0, 0
    for index, score in ranked:
        unit = corpus.units[index]
        code = unit.file.endswith(".py")
        held = wanted.intersection(unit.fields.get("body") or ())
        text = dedented(unit.text, code) or unit.text
        full = not code or len(hits) < FULL_UNITS or bool(held - seen)
        if not full:
            text = outlined(text) or text
        cost = tokens_of(text)
        if spent + cost > budget_tokens:
            misses += 1
            if misses >= 25:
                break
            continue
        hits.append(Hit(unit.id, unit.file, unit.start, float(score), cost, text))
        spent += cost
        if full:
            seen |= held
    return hits


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_novel")
class Bm25CappedOutlineNovel(Bm25CappedOutline):
    """``bm25_capped_outline`` (same units, ranking, floor, cap and outline tail) except that a tail unit holding a request word that no unit
    shown in full holds yet is shown in full. No new constant."""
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
        terms = [t for t in query_terms(query) if t in self.indexes["body"].idf]
        return within_budget_outline_novel(self.corpus, capped(self.corpus, ranked, self.cap), budget_tokens, terms)
