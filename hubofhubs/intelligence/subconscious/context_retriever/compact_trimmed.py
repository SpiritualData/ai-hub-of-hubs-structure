"""The capped silent search that both stops at a learned share of the best score and shows each unit compacted, so tokens outside what a
request needs are cut by the trim while the compacted units let the budget carry more of what is kept."""
from __future__ import annotations

from typing import List, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import Hit
from hubofhubs.intelligence.subconscious.context_retriever.compact import within_budget_compact
from hubofhubs.intelligence.subconscious.context_retriever.trimmed import Bm25BodySilentTrimmed
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus


@implementation("retrieve-context-within-a-token-budget", "bm25_compact_trimmed")
class Bm25CompactTrimmed(Bm25BodySilentTrimmed):
    """The trimmed capped silent search (same ranking, floor, cap and trim rule) whose units are shown and charged without blank and
    comment-only lines; the share is learned under the same compacted display it is used with."""
    REQUIRES = ()

    def shown(self, corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int) -> List[Hit]:
        return within_budget_compact(corpus, ranked, budget_tokens)
