"""The floor outline search that keeps a unit under the learned silence floor only when its file's path names a word of the request that is
rare among the corpus's paths, so a request naming a specific file still sees it while a common folder word no longer readmits noise."""
from __future__ import annotations

from collections import Counter
from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, query_terms
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import within_budget_fallback
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floor import Bm25CappedOutlineFloor


def rare_path_words(paths: Sequence[str]) -> Dict[str, int]:
    """Each path word with the number of paths holding it, kept only when that number is under the mean over all path words (the inverse path
    frequency above its own average): derived from the corpus, no constant."""
    counts: Counter = Counter()
    for path in paths:
        counts.update(set(tokens(path)))
    if not counts:
        return {}
    mean = sum(counts.values()) / len(counts)
    return {word: n for word, n in counts.items() if n < mean}


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorpathrare")
class Bm25CappedOutlineFloorPathRare(Bm25CappedOutlineFloor):
    """``bm25_capped_outline_floor`` (same units, ranking, floor, cap, full units and outline fill) walked over the units at or over the learned
    floor plus every unit of a file whose path shares a rare path word with the request (fewer paths hold it than the mean path word). A
    corpus with no floor ranks exactly as the fallback. No new constant."""
    REQUIRES = ()

    def fit(self, corpus: Corpus) -> None:
        super().fit(corpus)
        self.rare = rare_path_words(sorted(corpus.files))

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
        return within_budget_fallback(self.corpus, capped(self.corpus, kept, self.cap), budget_tokens)
