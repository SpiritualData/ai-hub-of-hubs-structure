"""Bm25CappedOutlineFloorPathRare measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare import Bm25CappedOutlineFloorPathRare


def build(meter):
    return adapt(Bm25CappedOutlineFloorPathRare, meter)
