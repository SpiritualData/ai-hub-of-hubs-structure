"""The capped silent search over contextual units: each unit's body is indexed together with the words of where it sits (its file's path and
its own names and docstring), so a passage that never repeats its file's or function's name can still be matched by it. Extractive and free:
the context is taken from the corpus, never written by a model."""
from __future__ import annotations

from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens

from esoi import implementation

FIELD = "contextual_body"


def add_context(corpus: Corpus) -> None:
    """Give every unit a ``contextual_body`` field: its path words and title words, then its body words (other fields are left as they are)."""
    for unit in corpus.units:
        if FIELD not in unit.fields:
            unit.fields[FIELD] = tokens(f"{unit.file} {unit.title}") + list(unit.fields["body"])


@implementation("retrieve-context-within-a-token-budget", "bm25_contextual_capped")
class Bm25ContextualCapped(Bm25BodySilentCapped):
    """The capped silent keyword search over contextual units (each unit's text prefixed by its file path and its own names and docstring);
    the floor and the cap are learned on the same past changes as before, now on these scores."""
    REQUIRES = ()
    weights = {FIELD: 1.0}

    def fit(self, corpus: Corpus) -> None:
        add_context(corpus)
        super().fit(corpus)
