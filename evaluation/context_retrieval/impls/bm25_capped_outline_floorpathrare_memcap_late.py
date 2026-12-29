"""Bm25CappedOutlineFloorPathRareMemcapLate measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare_memcap_late import Bm25CappedOutlineFloorPathRareMemcapLate


def build(meter):
    return adapt(Bm25CappedOutlineFloorPathRareMemcapLate, meter)
