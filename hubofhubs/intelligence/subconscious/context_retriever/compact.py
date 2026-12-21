"""The capped silent search that shows each unit without its blank lines and Python comment-only lines, so the same budget carries more of what was found."""
from __future__ import annotations

from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit
from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped, capped
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens_of


def compacted(text: str, code: bool = True) -> str:
    """``text`` without blank lines and trailing spaces and, in Python code, without lines holding only a ``#`` comment (in prose a ``#`` line
    is a heading and is kept); every other line kept as written."""
    kept = [line.rstrip() for line in (text or "").splitlines()]
    return "\n".join(line for line in kept if line.strip() and not (code and line.lstrip().startswith("#")))


def within_budget_compact(corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int) -> List[Hit]:
    """As ``base.within_budget``, but each unit is shown and charged compacted."""
    hits: List[Hit] = []
    spent, misses = 0, 0
    for index, score in ranked:
        unit = corpus.units[index]
        text = compacted(unit.text, unit.file.endswith(".py")) or unit.text
        cost = tokens_of(text)
        if spent + cost > budget_tokens:
            misses += 1
            if misses >= 25:
                break
            continue
        hits.append(Hit(unit.id, unit.file, unit.start, float(score), cost, text))
        spent += cost
    return hits


@implementation("retrieve-context-within-a-token-budget", "bm25_body_silent_compact")
class Bm25BodySilentCompact(Bm25BodySilentCapped):
    """The selected capped silent keyword search with the same ranking, floor and cap, whose shown units drop blank and comment-only lines.
    Ranking is unchanged; only what each unit costs the reader changes, so a budget fits more units."""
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
        return within_budget_compact(self.corpus, capped(self.corpus, ranked, self.cap), budget_tokens)
