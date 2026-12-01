"""Bm25CappedOutline measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline import Bm25CappedOutline


def build(meter):
    return adapt(Bm25CappedOutline, meter)
