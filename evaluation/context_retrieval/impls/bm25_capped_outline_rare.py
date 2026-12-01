"""Bm25CappedOutlineRare measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_rare import Bm25CappedOutlineRare


def build(meter):
    return adapt(Bm25CappedOutlineRare, meter)
