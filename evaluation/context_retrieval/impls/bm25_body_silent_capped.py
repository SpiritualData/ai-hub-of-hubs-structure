"""Bm25BodySilentCapped measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.capped import Bm25BodySilentCapped


def build(meter):
    return adapt(Bm25BodySilentCapped, meter)
