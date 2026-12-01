"""Bm25CappedOutlineFloor measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floor import Bm25CappedOutlineFloor


def build(meter):
    return adapt(Bm25CappedOutlineFloor, meter)
