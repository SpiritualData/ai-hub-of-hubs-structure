"""The attribute_grid_cast arm, offline: a scripted reply stands in for the model so ``cast`` can run with no network call. Every case
of this component checks only what code decided (the spread, the ids, the simulated marking), so the scripted reply teaches nothing
about whether a real model writes a believable person; that needs a real model run (the metric's later tiers), not this stage."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from hubofhubs.consciousness.simulated_people.attribute_grid_cast import AttributeGridCast
from simulated_people.score import adapt


def build(meter):
    return adapt(AttributeGridCast, meter)
