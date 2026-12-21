"""The rare-named-file floor outline search whose floor for showing a unit is learned per file kind (its extension), so code and notes each
get the floor their own past changes justify while the decision to stay silent keeps the one floor for the whole request."""
from __future__ import annotations

import os
from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, query_terms, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import within_budget_fallback
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare
from hubofhubs.intelligence.subconscious.context_retriever.silent import (ANSWERABLE_SAMPLE, GENERIC_REQUESTS, MIN_ANSWERABLE, best_floor)
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens


def kind_of(path: str) -> str:
    """A file's kind: its extension, lower case ('' for none)."""
    return os.path.splitext(path)[1].lower()


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorkind")
class Bm25CappedOutlineFloorKind(Bm25CappedOutlineFloorPathRare):
    """``bm25_capped_outline_floorpathrare`` (same units, ranking, silence floor, cap, rare named files and outline fill) with the floor a unit
    must reach to be shown learned per file kind: the silence floor's own rule (``silent.best_floor``) applied to the ranking restricted to that
    kind's units, its past changes' needed files of that kind and the generic requests' tokens in that kind. A kind with fewer labelled past
    changes than the silence floor needs keeps the whole request's floor. No new constant."""
    REQUIRES = ()

    def fit(self, corpus: Corpus) -> None:
        super().fit(corpus)
        self.kind_floor = self.learned_kind_floors(corpus)

    def learned_kind_floors(self, corpus: Corpus) -> Dict[str, float]:
        kinds = sorted({kind_of(path) for path in corpus.files})
        if self.floor == 0.0 or len(kinds) < 2:
            return {}
        of = {unit.index: kind_of(unit.file) for unit in corpus.units}

        def restricted(ranked, kind):
            return [(index, score) for index, score in ranked if of[index] == kind]

        answered: Dict[str, list] = {kind: [] for kind in kinds}
        taken = 0
        for change in sorted(corpus.history, key=lambda c: str(c.get("date", "")), reverse=True):
            needed = {f for f in change.get("files", ()) if f in corpus.files}
            if not needed:
                continue
            ranked = self.ranking(str(change.get("subject", "")))
            for kind in kinds:
                need = {f for f in needed if kind_of(f) == kind}
                if need:
                    mine = restricted(ranked, kind)
                    shown = {h.file for h in within_budget(corpus, mine, DEFAULT_BUDGET)}
                    answered[kind].append((self.best(mine), len(need & shown) / len(need)))
            taken += 1
            if taken >= ANSWERABLE_SAMPLE:
                break
        generic: Dict[str, list] = {kind: [] for kind in kinds}
        for request in GENERIC_REQUESTS:
            ranked = self.ranking(request)
            for kind in kinds:
                mine = restricted(ranked, kind)
                generic[kind].append((self.best(mine), sum(h.tokens for h in within_budget(corpus, mine, DEFAULT_BUDGET)) / DEFAULT_BUDGET))
        return {kind: best_floor(generic[kind], answered[kind]) for kind in kinds if len(answered[kind]) >= MIN_ANSWERABLE}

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
        words = set(query_terms(query)) & set(self.rare)
        named = {path for path in self.corpus.files if words & set(tokens(path))}
        units = self.corpus.units
        kept = [(index, score) for index, score in ranked
                if score >= self.kind_floor.get(kind_of(units[index].file), self.floor) or units[index].file in named]
        return within_budget_fallback(self.corpus, capped(self.corpus, kept, self.cap), budget_tokens)
