"""The solutions a part hands work to, read from the records: the solutions its implementations use (``uses_solution_ids``).

What a solution relies on is in its implementations' dependencies and its scope is its purpose. Standard library plus ``esoi``."""
from typing import Any, List, Mapping, Sequence

from esoi import split_ids


def delegates(solution_id: str, implementations: Sequence[Mapping[str, Any]]) -> List[str]:
    """The ids of the solutions ``solution_id`` hands work to: every id its implementations name in ``uses_solution_ids``, in order, once each (an id that
    is no solution, or the solution itself, is kept so the checking arm can report it)."""
    used = [use for impl in implementations if impl.get("solution_id") == solution_id for use in split_ids(impl.get("uses_solution_ids", ""))]
    return list(dict.fromkeys(used))
