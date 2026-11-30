"""Bm25CompactTrimmed measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.compact_trimmed import Bm25CompactTrimmed


def build(meter):
    return adapt(Bm25CompactTrimmed, meter)
