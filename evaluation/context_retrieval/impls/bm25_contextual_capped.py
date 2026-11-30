"""Bm25ContextualCapped measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.contextual import Bm25ContextualCapped


def build(meter):
    return adapt(Bm25ContextualCapped, meter)
