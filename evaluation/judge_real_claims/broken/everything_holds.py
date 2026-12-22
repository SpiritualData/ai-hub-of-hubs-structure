"""BASELINE: a judge that lets every claim through, with no model call. It must fail every case with a false claim, so a metric that passes it measures nothing."""


def build(meter):
    return lambda kind, args: {n: {"fails": False, "quote": ""} for n in range(len(args["claims"]))}
