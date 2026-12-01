"""Bm25CappedOutlineNewfile measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_newfile import Bm25CappedOutlineNewfile


def build(meter):
    return adapt(Bm25CappedOutlineNewfile, meter)
