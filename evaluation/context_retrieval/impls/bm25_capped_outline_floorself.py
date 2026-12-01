"""Bm25CappedOutlineFloorSelf measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorself import Bm25CappedOutlineFloorSelf


def build(meter):
    return adapt(Bm25CappedOutlineFloorSelf, meter)
