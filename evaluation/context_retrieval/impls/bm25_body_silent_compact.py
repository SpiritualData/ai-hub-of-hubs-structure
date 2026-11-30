"""Bm25BodySilentCompact measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.compact import Bm25BodySilentCompact


def build(meter):
    return adapt(Bm25BodySilentCompact, meter)
