"""Bm25CompactDedent measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.compact_dedent import Bm25CompactDedent


def build(meter):
    return adapt(Bm25CompactDedent, meter)
