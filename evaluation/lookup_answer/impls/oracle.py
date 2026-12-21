"""VALIDITY check of the check: the gold answer and its first gold URL, so every case must pass. No model call."""


def build(meter):
    return lambda kind, args: (args["case"]["answer"], [args["case"]["gold_urls"][0]])
