"""The capped silent search that stops early: units scoring below a share of the request's best score are not shown, the share learned per
corpus from its own past changes so tokens are cut only where the history shows the needed files are not lost."""
from __future__ import annotations

from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped, capped
from hubofhubs.intelligence.subconscious.context_retriever.silent import ANSWERABLE_SAMPLE, MIN_ANSWERABLE
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus

SHARES = (0.6, 0.5, 0.4, 0.3, 0.2)   # candidate shares of the best score a unit must reach; 0 (no trim) is always a candidate
RECALL_SLACK = 0.01                  # mean recall of past changes' files a trim may give up; fixed before any scored case was run


def trimmed(ranked: Sequence[tuple], share: float) -> List[tuple]:
    """The ranking without the units scoring below ``share`` of the best score, order kept."""
    if not ranked or share <= 0:
        return list(ranked)
    bar = ranked[0][1] * share
    return [(index, score) for index, score in ranked if score >= bar]


@implementation("retrieve-context-within-a-token-budget", "bm25_body_silent_trimmed")
class Bm25BodySilentTrimmed(Bm25BodySilentCapped):
    """The capped silent keyword search that shows only units scoring at least ``share`` of the request's best score. The share is learned when
    the corpus is prepared, on the same past changes as the floor and the cap: the largest candidate whose mean share of each change's files shown
    stays within ``RECALL_SLACK`` of no trim. Fewer than ``MIN_ANSWERABLE`` labelled changes: no trim, so it ranks exactly as the capped search."""
    REQUIRES = ()

    def fit(self, corpus: Corpus) -> None:
        super().fit(corpus)
        self.share = self.learned_share(corpus)

    def learned_share(self, corpus: Corpus) -> float:
        changes = []
        for change in sorted(corpus.history, key=lambda c: str(c.get("date", "")), reverse=True):
            needed = {f for f in change.get("files", ()) if f in corpus.files}
            if needed:
                changes.append((capped(corpus, self.ranking(str(change.get("subject", ""))), self.cap), needed))
            if len(changes) >= ANSWERABLE_SAMPLE:
                break
        if len(changes) < MIN_ANSWERABLE:
            return 0.0
        def recall(share: float) -> float:
            return sum(len(needed & {h.file for h in self.shown(corpus, trimmed(ranked, share), DEFAULT_BUDGET)}) / len(needed)
                       for ranked, needed in changes) / len(changes)
        full = recall(0.0)
        for share in sorted(SHARES, reverse=True):
            if recall(share) >= full - RECALL_SLACK - 1e-9:
                return share
        return 0.0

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
        return self.shown(self.corpus, trimmed(capped(self.corpus, ranked, self.cap), self.share), budget_tokens)

    def shown(self, corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int) -> List[Hit]:
        """The units the reader sees from ``ranked`` within the budget; a subclass may change how each unit is shown and charged."""
        return within_budget(corpus, ranked, budget_tokens)
