"""Bm25CappedOutlineFloorGeneric measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorgeneric import Bm25CappedOutlineFloorGeneric


def build(meter):
    return adapt(Bm25CappedOutlineFloorGeneric, meter)
