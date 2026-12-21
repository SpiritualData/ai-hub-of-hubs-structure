"""The rare named file floor outline search that, on a corpus with too little labelled history to learn a silence floor (memory sessions, new
folders), ranks each file by its best unit and keeps only the files above the largest drop between those file scores, so a memory request
keeps every session its clear matches sit in instead of stopping after the first strong unit (the gap arm's cut, taken over files)."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus
from hubofhubs.intelligence.subconscious.context_retriever.silent import MIN_ANSWERABLE
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import within_budget_fallback
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare


def before_largest_file_drop(corpus: Corpus, ranked: Sequence[tuple]) -> List[tuple]:
    """The positive ranked units of the files above the largest fall between neighbouring file scores, a file scoring its best unit; rank
    order kept. Derived from the ranking itself, no constant; a ranking whose positive units sit in one file is kept as it is."""
    positive = [pair for pair in ranked if pair[1] > 0]
    best: Dict[str, float] = {}
    for index, score in positive:
        name = corpus.units[index].file
        best[name] = max(best.get(name, score), score)
    order = sorted(best.items(), key=lambda item: -item[1])
    if len(order) < 2:
        return positive
    drops = [order[i][1] - order[i + 1][1] for i in range(len(order) - 1)]
    cut = max(range(len(drops)), key=lambda i: (drops[i], -i))
    kept = {name for name, _ in order[:cut + 1]}
    return [pair for pair in positive if corpus.units[pair[0]].file in kept]


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorpathrare_filegap")
class Bm25CappedOutlineFloorPathRareFileGap(Bm25CappedOutlineFloorPathRare):
    """``bm25_capped_outline_floorpathrare`` (same units, ranking, floor, cap, rare named files, full units and outline fill). Where the corpus
    learned a floor (``MIN_ANSWERABLE`` labelled changes or more) it is unchanged; where it did not, only the files above the largest drop
    between file scores are walked. No new constant."""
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
        kept = before_largest_file_drop(self.corpus, self.ranking(query))
        return within_budget_fallback(self.corpus, capped(self.corpus, kept, self.cap), budget_tokens)
