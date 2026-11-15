"""AbstainingFenced measured on the context-retrieval case set (see hubofhubs/intelligence/subconscious/context_retriever/aware.py)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.aware import AbstainingFenced


def build(meter):
    return adapt(AbstainingFenced, meter)
