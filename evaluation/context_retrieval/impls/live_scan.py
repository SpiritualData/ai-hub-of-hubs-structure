"""LiveScan measured on the context-retrieval case set (see hubofhubs/intelligence/subconscious/context_retriever/aware.py)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.aware import LiveScan


def build(meter):
    return adapt(LiveScan, meter)
