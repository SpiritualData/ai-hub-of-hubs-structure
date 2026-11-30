"""Bm25OutlineTail measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.outline_tail import Bm25OutlineTail


def build(meter):
    return adapt(Bm25OutlineTail, meter)
