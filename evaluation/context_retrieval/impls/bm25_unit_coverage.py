"""Bm25UnitCoverage measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.unit_coverage import Bm25UnitCoverage


def build(meter):
    return adapt(Bm25UnitCoverage, meter)
