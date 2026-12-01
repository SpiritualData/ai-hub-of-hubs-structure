"""Bm25CappedOutlineFloorPathRareGap measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare_gap import Bm25CappedOutlineFloorPathRareGap


def build(meter):
    return adapt(Bm25CappedOutlineFloorPathRareGap, meter)
