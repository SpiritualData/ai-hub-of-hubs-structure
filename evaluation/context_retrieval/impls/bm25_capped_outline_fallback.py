"""Bm25CappedOutlineFallback measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_fallback import Bm25CappedOutlineFallback


def build(meter):
    return adapt(Bm25CappedOutlineFallback, meter)
