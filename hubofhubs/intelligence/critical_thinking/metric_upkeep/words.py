"""The words of metric upkeep's interface (its vocabularies, limits and typed ports), kept apart so interface.py holds only the Protocol."""
import typing  # noqa: F401
from typing import Any, Callable, List, Mapping, Optional, Sequence  # noqa: F401

#: The states a metric record can be in, decided by code from its fields.
STATES = ("fresh", "stale", "unmeasured", "no_source")

#: What upkeep does about a state.
ACTIONS = ("none", "read", "propose_source", "define_intermediate")
