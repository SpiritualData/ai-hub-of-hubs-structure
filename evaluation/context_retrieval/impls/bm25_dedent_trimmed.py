"""Bm25DedentTrimmed measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.dedent_trimmed import Bm25DedentTrimmed


def build(meter):
    return adapt(Bm25DedentTrimmed, meter)
