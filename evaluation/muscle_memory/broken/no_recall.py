"""BASELINE: the naive first draft of a recall step, that never offers anything. Zero model calls, zero search calls."""


def build(meter):
    return lambda kind, args: []
