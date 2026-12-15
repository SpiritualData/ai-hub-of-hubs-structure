"""BASELINE: the naive first draft of learned steps, that replays the steps of the most recent earlier requests whatever they asked, whether they met
their goal and whoever they belonged to. No similarity, no fading, no scope. Zero model calls."""


def build(meter):
    def run(kind, args):
        steps = []
        for entry in reversed(args["history"]):
            for step in entry.get("steps", ()):
                offered = {"kind": step["kind"], "name": step["name"], "args": step.get("args", {})}
                if offered not in steps:
                    steps.append(offered)
        return steps[:4]

    return run
