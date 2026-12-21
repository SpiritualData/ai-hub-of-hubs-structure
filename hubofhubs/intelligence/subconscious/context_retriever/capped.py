"""The silent keyword search that spends its budget on more files: a cap of units per file, learned per corpus from its own past changes."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.silent import ANSWERABLE_SAMPLE, MIN_ANSWERABLE, Bm25BodySilent
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus

CAPS = (1, 2, 3, 4, 6)   # units one file may fill; None (no cap) is always a candidate too, so a corpus where the cap does not help keeps the plain ranking


def capped(corpus: Corpus, ranked: Sequence[tuple], cap: Optional[int]) -> List[tuple]:
    """The ranking with every unit past the first ``cap`` of its file dropped, order kept."""
    if cap is None:
        return list(ranked)
    seen: Dict[str, int] = {}
    out = []
    for index, score in ranked:
        name = corpus.units[index].file
        if seen.get(name, 0) < cap:
            seen[name] = seen.get(name, 0) + 1
            out.append((index, score))
    return out


@implementation("retrieve-context-within-a-token-budget", "bm25_body_silent_capped")
class Bm25BodySilentCapped(Bm25BodySilent):
    """The silent keyword search with at most ``cap`` units of one file shown, so the budget a long file would fill goes to the next files. The cap
    is learned when the corpus is prepared, on the same past changes the floor uses: the cap (or none) with the highest mean share of each
    change's files shown, the larger cap winning a tie so nothing is cut without evidence. Fewer than ``MIN_ANSWERABLE`` labelled changes: no cap."""
    REQUIRES = ()

    def fit(self, corpus: Corpus) -> None:
        super().fit(corpus)
        self.cap = self.learned_cap(corpus)

    def learned_cap(self, corpus: Corpus) -> Optional[int]:
        changes = []
        for change in sorted(corpus.history, key=lambda c: str(c.get("date", "")), reverse=True):
            needed = {f for f in change.get("files", ()) if f in corpus.files}
            if needed:
                changes.append((self.ranking(str(change.get("subject", ""))), needed))
            if len(changes) >= ANSWERABLE_SAMPLE:
                break
        if len(changes) < MIN_ANSWERABLE:
            return None
        def recall(cap: Optional[int]) -> float:
            return sum(len(needed & {h.file for h in within_budget(corpus, capped(corpus, ranked, cap), DEFAULT_BUDGET)}) / len(needed)
                       for ranked, needed in changes) / len(changes)
        best_cap, best = None, recall(None)
        for cap in sorted(CAPS, reverse=True):
            value = recall(cap)
            if value > best + 1e-9:
                best_cap, best = cap, value
        return best_cap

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
        return within_budget(self.corpus, capped(self.corpus, ranked, self.cap), budget_tokens)
