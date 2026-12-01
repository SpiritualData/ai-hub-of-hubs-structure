"""Bm25CappedOutlineFloorPathRareFileGap measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare_filegap import Bm25CappedOutlineFloorPathRareFileGap


def build(meter):
    return adapt(Bm25CappedOutlineFloorPathRareFileGap, meter)
