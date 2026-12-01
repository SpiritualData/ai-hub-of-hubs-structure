"""Bm25CappedOutlineFloorTurn measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorturn import Bm25CappedOutlineFloorTurn


def build(meter):
    return adapt(Bm25CappedOutlineFloorTurn, meter)
