"""Bm25CappedOutlineFloorFile measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorfile import Bm25CappedOutlineFloorFile


def build(meter):
    return adapt(Bm25CappedOutlineFloorFile, meter)
