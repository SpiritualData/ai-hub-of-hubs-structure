"""The rare named file floor outline search that, on a corpus with too little labelled history to learn a cap (memory sessions, new folders),
caps each file at the corpus's own mean units per file, so one long session file no longer fills the whole budget (the token lever on the
seat's highest passing arm, for the corpora that had no cap)."""
from __future__ import annotations

import math

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus
from hubofhubs.intelligence.subconscious.context_retriever.silent import MIN_ANSWERABLE
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare


def answerable_changes(corpus: Corpus) -> int:
    """How many past changes name a file of the corpus: the evidence the learned cap needs."""
    return sum(1 for change in corpus.history if any(f in corpus.files for f in change.get("files", ())))


def mean_units_per_file(corpus: Corpus) -> int:
    """The corpus's units over its files, rounded up: a file may fill its average share, never more. Derived, no constant."""
    files = [name for name, indexes in corpus.by_file.items() if indexes]
    return max(1, math.ceil(sum(len(corpus.by_file[name]) for name in files) / len(files))) if files else 1


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorpathrare_memcap")
class Bm25CappedOutlineFloorPathRareMemcap(Bm25CappedOutlineFloorPathRare):
    """``bm25_capped_outline_floorpathrare`` (same units, ranking, floor, rare named files, full units and outline fill). Where the corpus has
    enough labelled history the learned cap is kept unchanged; where it has fewer than ``MIN_ANSWERABLE`` answerable changes (so no cap could
    be learned) the cap is the corpus's mean units per file. No new constant."""
    REQUIRES = ()

    def fit(self, corpus: Corpus) -> None:
        super().fit(corpus)
        if self.cap is None and answerable_changes(corpus) < MIN_ANSWERABLE:
            self.cap = mean_units_per_file(corpus)
