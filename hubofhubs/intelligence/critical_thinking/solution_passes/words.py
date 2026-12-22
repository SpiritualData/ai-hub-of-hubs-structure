"""The words of solution passes's interface (its vocabularies, limits and typed ports), kept apart so interface.py holds only the Protocol."""
import typing  # noqa: F401
from typing import Any, Callable, List, Mapping, Optional, Sequence  # noqa: F401

#: The limits of one request's consideration. A relevant solution's own pass is never cut by them; only parent and dependent passes are.
DEFAULT_LIMITS = {"depth": 3, "calls": 40, "width": 8}
