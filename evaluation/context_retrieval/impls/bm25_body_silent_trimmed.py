"""Bm25BodySilentTrimmed measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.trimmed import Bm25BodySilentTrimmed


def build(meter):
    return adapt(Bm25BodySilentTrimmed, meter)
