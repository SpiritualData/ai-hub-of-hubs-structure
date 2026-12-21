"""The capped silent search that stops at a learned share of the best score and shows each unit compacted and dedented: the trim cuts units a
request is unlikely to need, and the dedented display makes each kept unit cheaper, so tokens per passing case go down from both sides."""
from __future__ import annotations

from typing import List, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import Hit
from hubofhubs.intelligence.subconscious.context_retriever.compact_dedent import within_budget_dedent
from hubofhubs.intelligence.subconscious.context_retriever.trimmed import Bm25BodySilentTrimmed
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus


@implementation("retrieve-context-within-a-token-budget", "bm25_dedent_trimmed")
class Bm25DedentTrimmed(Bm25BodySilentTrimmed):
    """The trimmed capped silent search (same ranking, floor, cap and trim rule) whose units are shown and charged compacted and dedented;
    the share is learned under the same display it is used with."""
    REQUIRES = ()

    def shown(self, corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int) -> List[Hit]:
        return within_budget_dedent(corpus, ranked, budget_tokens)
