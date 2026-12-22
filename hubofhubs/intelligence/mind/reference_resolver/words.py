"""The words of reference resolver's interface (its vocabularies, limits and typed ports), kept apart so interface.py holds only the Protocol."""
import typing  # noqa: F401
from typing import Any, Callable, List, Mapping, Optional, Sequence  # noqa: F401

#: A reference either names one candidate or the resolver abstains; there is no third outcome and no "closest".
OUTCOMES = ("match", "abstain")
