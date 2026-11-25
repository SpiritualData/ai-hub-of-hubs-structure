"""HybridConvex measured on the context-retrieval case set (see hubofhubs/retrieval)."""
from context_retrieval.score import adapt
from hubofhubs.intelligence.subconscious.context_retriever.fusion import HybridConvex


def build(meter):
    return adapt(HybridConvex, meter)
