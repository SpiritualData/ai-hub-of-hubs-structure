"""The compact capped silent search whose shown units also lose the indentation every line of the unit shares, so a method of a class is
shown from its own margin; reading is unchanged (relative indentation is kept) and the same budget carries more of what was found."""
from __future__ import annotations

import textwrap
from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.compact import Bm25BodySilentCompact, compacted
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens_of


def dedented(text: str, code: bool = True) -> str:
    """``compacted(text)`` without the leading whitespace all its lines share; relative indentation is kept, so Python reads the same."""
    return textwrap.dedent(compacted(text, code))


def within_budget_dedent(corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int) -> List[Hit]:
    """As ``compact.within_budget_compact``, but each unit is shown and charged compacted and dedented."""
    hits: List[Hit] = []
    spent, misses = 0, 0
    for index, score in ranked:
        unit = corpus.units[index]
        text = dedented(unit.text, unit.file.endswith(".py")) or unit.text
        cost = tokens_of(text)
        if spent + cost > budget_tokens:
            misses += 1
            if misses >= 25:
                break
            continue
        hits.append(Hit(unit.id, unit.file, unit.start, float(score), cost, text))
        spent += cost
    return hits


@implementation("retrieve-context-within-a-token-budget", "bm25_compact_dedent")
class Bm25CompactDedent(Bm25BodySilentCompact):
    """The compact capped silent search with the same ranking, floor and cap, whose shown units also drop their shared indentation."""
    REQUIRES = ()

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
        return within_budget_dedent(self.corpus, capped(self.corpus, ranked, self.cap), budget_tokens)
