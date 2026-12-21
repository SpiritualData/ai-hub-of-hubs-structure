"""The per-kind floor outline search that stays silent in a corpus with no labelled history, by a floor learned from the generic requests alone."""
from __future__ import annotations

import math

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorkind import Bm25CappedOutlineFloorKind
from hubofhubs.intelligence.subconscious.context_retriever.silent import GENERIC_REQUESTS, MIN_ANSWERABLE
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorgeneric")
class Bm25CappedOutlineFloorGeneric(Bm25CappedOutlineFloorKind):
    """``bm25_capped_outline_floorkind`` (same units, ranking, cap, rare named files, outline fill and kind floors) where a corpus with fewer
    labelled past changes than the silence floor needs, which the parent never silences, gets the floor just over the best score any of the
    generic requests reaches in it: a request no better matched than a request that needs nothing gets nothing. No new constant. With enough
    history the floor is the parent's, so a corpus with history is answered exactly as before."""
    REQUIRES = ()

    def learned_floor(self, corpus: Corpus) -> float:
        floor = super().learned_floor(corpus)
        if self.trained_on >= MIN_ANSWERABLE:
            return floor
        return math.nextafter(max(self.best(self.ranking(request)) for request in GENERIC_REQUESTS), math.inf)
