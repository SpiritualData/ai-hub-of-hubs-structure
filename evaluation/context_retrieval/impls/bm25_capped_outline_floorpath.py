"""Bm25CappedOutlineFloorPath measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpath import Bm25CappedOutlineFloorPath


def build(meter):
    return adapt(Bm25CappedOutlineFloorPath, meter)
