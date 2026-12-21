"""The plain keyword search that can say nothing: a silence floor learned per corpus from its own past changes."""
from __future__ import annotations

import math
from typing import Any, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit, within_budget
from hubofhubs.intelligence.subconscious.context_retriever.lexical import Bm25Body
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus

# Requests any corpus of a person's work should answer with silence; equal to the evaluation's validation list (a test checks it), never a scored case.
GENERIC_REQUESTS = (
    "Good evening, how are you?",
    "What is the square root of 144?",
    "Name three primary colours.",
    "Explain what a hash table is in one sentence.",
    "Write a limerick about a cat.",
    "What is the speed of light, roughly?",
    "Help me phrase a thank-you note to a colleague.",
    "What does CPU stand for?",
    "Which month has the fewest days?",
    "How do you spell 'necessary'?",
    "What is a good name for a hiking club?",
    "Describe the colour blue to someone who cannot see.",
    "Is a tomato a fruit or a vegetable?",
    "Explain what inflation means in plain words.",
    "Say something encouraging.",
    "What is the opposite of 'expand'?",
)
ANSWERABLE_SAMPLE = 100       # how many of the newest past changes stand for the requests the corpus does answer
MIN_ANSWERABLE = 20           # with fewer labelled past requests there is no evidence for a floor, so the arm never stays silent
NEEDS_NOTHING_SHARE = 0.10    # how many requests are taken to need nothing: a wrong silence is weighed nine times as often as a wrong answer


def best_floor(generic: Sequence[tuple], answered: Sequence[tuple]) -> float:
    """The lowest score that maximises the share of generic requests' filled budget saved less the recall lost on answered past changes, each
    pair being (best score, filled share) or (best score, recall); 0.0 when no score gains anything."""
    best_gain, floor = 0.0, 0.0
    for candidate in sorted({math.nextafter(score, math.inf) for score, _ in generic} | {score for score, _ in answered}):
        saved = sum(filled for score, filled in generic if score < candidate) / len(generic)
        lost = sum(recall for score, recall in answered if score < candidate) / len(answered)
        gain = NEEDS_NOTHING_SHARE * saved - (1 - NEEDS_NOTHING_SHARE) * lost
        if gain > best_gain + 1e-9:
            best_gain, floor = gain, candidate
    return floor


@implementation("retrieve-context-within-a-token-budget", "bm25_body_silent")
class Bm25BodySilent(Bm25Body):
    """The plain keyword search that returns nothing when its best score is one a generic request would reach in this corpus. The floor is learned
    per corpus when it is prepared: the corpus's own past changes (subject, files changed) are requests it answers, ``GENERIC_REQUESTS`` are
    requests it does not, and the floor is the lowest that maximises the tokens saved on the second less the recall lost on the first. A corpus
    with no labelled history gets no floor and ranks exactly as the plain search."""
    REQUIRES = ()

    def fit(self, corpus: Corpus) -> None:
        super().fit(corpus)
        self.floor = self.learned_floor(corpus)

    def learned_floor(self, corpus: Corpus) -> float:
        answered, generic = [], []
        for change in sorted(corpus.history, key=lambda c: str(c.get("date", "")), reverse=True):
            needed = {f for f in change.get("files", ()) if f in corpus.files}
            if not needed:
                continue
            ranked = self.ranking(str(change.get("subject", "")))
            shown = {h.file for h in within_budget(corpus, ranked, DEFAULT_BUDGET)}
            answered.append((self.best(ranked), len(needed & shown) / len(needed)))
            if len(answered) >= ANSWERABLE_SAMPLE:
                break
        self.trained_on = len(answered)
        if len(answered) < MIN_ANSWERABLE:
            return 0.0
        for request in GENERIC_REQUESTS:
            ranked = self.ranking(request)
            generic.append((self.best(ranked), sum(h.tokens for h in within_budget(corpus, ranked, DEFAULT_BUDGET)) / DEFAULT_BUDGET))
        return best_floor(generic, answered)

    @staticmethod
    def best(ranked: Sequence[tuple]) -> float:
        return ranked[0][1] if ranked else 0.0

    def retrieve(self, query: str, files: Optional[Mapping[str, str]] = None, budget_tokens: int = DEFAULT_BUDGET,
                 history: Sequence[Mapping[str, Any]] = (), meta: Optional[Mapping[str, Mapping[str, Any]]] = None,
                 request: Optional[Mapping[str, Any]] = None) -> List[Hit]:
        if files is not None:
            self.prepare(files, history, meta)
        self.begin(request)
        if self.corpus is None:
            raise ValueError("retrieve needs files the first time (or prepare(files) beforehand)")
        ranked = self.ranking(query)
        return within_budget(self.corpus, ranked, budget_tokens) if self.best(ranked) >= self.floor else []
