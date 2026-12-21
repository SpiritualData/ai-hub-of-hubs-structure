"""The per-kind floor outline search whose silence floor in a corpus with no labelled history uses the corpus's own files as recall evidence."""
from __future__ import annotations

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorkind import Bm25CappedOutlineFloorKind
from hubofhubs.intelligence.subconscious.context_retriever.silent import ANSWERABLE_SAMPLE, GENERIC_REQUESTS, MIN_ANSWERABLE, best_floor
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus


def opening_line(text: str) -> str:
    """The first line of a file that holds words (a heading or a first turn), stripped of markup marks."""
    for line in text.splitlines():
        line = line.strip().lstrip("#>*-| ").strip()
        if len(line.split()) >= 3:
            return line[:200]
    return ""


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorself")
class Bm25CappedOutlineFloorSelf(Bm25CappedOutlineFloorKind):
    """``bm25_capped_outline_floorkind`` where a corpus with fewer labelled past changes than the silence floor needs, which the parent never
    silences, learns its floor by the silence floor's own rule (``silent.best_floor``) with the opening line of each of its files (the newest
    ``ANSWERABLE_SAMPLE``) as an answerable request that must show that file, and the generic requests as requests that need nothing. The floor
    therefore never sits above where the corpus's own files are still found. No new constant; a corpus with enough history is answered as before."""
    REQUIRES = ()

    def learned_floor(self, corpus: Corpus) -> float:
        floor = super().learned_floor(corpus)
        if self.trained_on >= MIN_ANSWERABLE:
            return floor
        paths = sorted(corpus.files, key=lambda p: corpus.recency.get(p, 0.0), reverse=True)
        answered = []
        for path in paths:
            line = opening_line(corpus.files[path])
            if not line:
                continue
            ranked = self.ranking(line)
            shown = {h.file for h in within_budget(corpus, ranked, DEFAULT_BUDGET)}
            answered.append((self.best(ranked), 1.0 if path in shown else 0.0))
            if len(answered) >= ANSWERABLE_SAMPLE:
                break
        if len(answered) < MIN_ANSWERABLE:
            return 0.0
        generic = []
        for request in GENERIC_REQUESTS:
            ranked = self.ranking(request)
            generic.append((self.best(ranked), sum(h.tokens for h in within_budget(corpus, ranked, DEFAULT_BUDGET)) / DEFAULT_BUDGET))
        return best_floor(generic, answered)
