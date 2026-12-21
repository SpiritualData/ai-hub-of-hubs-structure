"""The per-kind floor outline search whose silence floor in a corpus with no labelled history comes from each file asking for the file after it."""
from __future__ import annotations

import posixpath
from typing import Dict

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorkind import Bm25CappedOutlineFloorKind
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorself import opening_line
from hubofhubs.intelligence.subconscious.context_retriever.silent import ANSWERABLE_SAMPLE, GENERIC_REQUESTS, MIN_ANSWERABLE, best_floor
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus


def next_in_folder(paths) -> Dict[str, str]:
    """Each path's successor in name order inside its own folder (a turn and the turn after it, a section and the next); a folder's last has none."""
    by_folder: Dict[str, list] = {}
    for path in sorted(paths):
        by_folder.setdefault(posixpath.dirname(path), []).append(path)
    return {a: b for group in by_folder.values() for a, b in zip(group, group[1:])}


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorturn")
class Bm25CappedOutlineFloorTurn(Bm25CappedOutlineFloorKind):
    """``bm25_capped_outline_floorkind`` where a corpus with fewer labelled past changes than the silence floor needs learns its floor by the
    silence floor's own rule (``silent.best_floor``) from requests the corpus itself asks: the opening line of a file (the newest
    ``ANSWERABLE_SAMPLE`` that have a successor in their folder) is an answerable request whose answer is the next file there (a turn and the
    reply after it), scored with the asking file left out of the ranking, so a request never finds its own words. The generic requests are the
    requests that need nothing. No new constant; a corpus with enough history is answered as before."""
    REQUIRES = ()

    def learned_floor(self, corpus: Corpus) -> float:
        floor = super().learned_floor(corpus)
        if self.trained_on >= MIN_ANSWERABLE:
            return floor
        successor = next_in_folder(corpus.files)
        paths = sorted(successor, key=lambda p: corpus.recency.get(p, 0.0), reverse=True)
        answered = []
        for path in paths:
            line = opening_line(corpus.files[path])
            if not line:
                continue
            ranked = [(i, s) for i, s in self.ranking(line) if corpus.units[i].file != path]
            shown = {h.file for h in within_budget(corpus, ranked, DEFAULT_BUDGET)}
            answered.append((self.best(ranked), 1.0 if successor[path] in shown else 0.0))
            if len(answered) >= ANSWERABLE_SAMPLE:
                break
        if len(answered) < MIN_ANSWERABLE:
            return 0.0
        generic = []
        for request in GENERIC_REQUESTS:
            ranked = self.ranking(request)
            generic.append((self.best(ranked), sum(h.tokens for h in within_budget(corpus, ranked, DEFAULT_BUDGET)) / DEFAULT_BUDGET))
        return best_floor(generic, answered)
