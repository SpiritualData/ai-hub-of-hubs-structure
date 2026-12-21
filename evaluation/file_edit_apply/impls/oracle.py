"""VALIDITY check of the check: writes the commit's own file, so every case must pass. No model call."""
from pathlib import Path


def build(meter):
    def run(kind, args):
        (Path(args["root"]) / args["name"]).write_text(args["case"]["after"], encoding="utf-8")
    return run
