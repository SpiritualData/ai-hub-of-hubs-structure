"""openalex_dense -- the semantic arm's candidates, reordered by a small embedding model run locally.

OpenAlex's semantic search (see ``openalex_semantic``) returns its 25 closest works; this arm embeds the question and each work's
title and abstract with ``BAAI/bge-small-en-v1.5`` through fastembed and returns the closest works by cosine similarity. It costs
the same one search as the semantic arm and calls no hosted model. The idea is the dense retriever over titles and abstracts of
the LitSearch benchmark (arXiv 2407.18940), with a small model in place of its 7B one; the candidate set bounds what it can find.
"""
from __future__ import annotations

from dataclasses import replace
from typing import Any, List, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.dense import MODEL, QUERY_PREFIX, load_model
from hubofhubs.self.assembler import arm_needs as needs
from hubofhubs.world.science.openalex import MAX_PER_PAGE
from hubofhubs.world.science.openalex_semantic import OpenAlexSemantic
from hubofhubs.world.science.scholarly import Work, WorksResult

EMBED_CHARS = 2000   # title first, then the abstract; the model reads at most 512 tokens


def text_of(work: Work) -> str:
    return f"{work.title}\n{work.abstract}"[:EMBED_CHARS]


def closest(query: str, works: Sequence[Work], model: Any) -> List[Work]:
    """``works`` ordered by cosine similarity to ``query``; equal scores keep the order they came in."""
    import numpy as np
    vectors = np.asarray(list(model.embed([QUERY_PREFIX + query] + [text_of(w) for w in works])), dtype="float32")
    vectors /= np.maximum(np.linalg.norm(vectors, axis=1, keepdims=True), 1e-12)
    order = np.argsort(-(vectors[1:] @ vectors[0]), kind="stable")
    return [works[i] for i in order]


@implementation("bring-in-public-science", "openalex_dense")
class OpenAlexDense(OpenAlexSemantic):
    """Takes the semantic arm's candidates and returns the closest by a local embedding of title and abstract."""

    REQUIRES = OpenAlexSemantic.REQUIRES + (needs.FASTEMBED_LOCAL, needs.FASTEMBED_MODEL, needs.NUMPY)

    def __init__(self, *, model: Any = None, **settings) -> None:
        super().__init__(**settings)
        self.model = model

    def find_works(self, query: str, *, limit=None, **options) -> WorksResult:
        found = super().find_works(query, limit=MAX_PER_PAGE, **options)
        if found.error or not found.works:
            return found
        self.model = self.model or load_model(MODEL)
        keep = max(1, int(limit or self.max_results))
        return replace(found, works=closest(query, found.works, self.model)[:keep])

    def describe(self) -> str:
        return "scholarly works search by meaning, reordered by a local embedding model (OpenAlex, " + ("with a key" if self.api_key else "no key, small daily allowance") + ")"
