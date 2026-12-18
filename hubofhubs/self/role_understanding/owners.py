"""The solutions a part hands work to, read from the records: the solutions its implementations use (``uses_solution_ids``).

ESOI retired the ``delegates_to`` column (2026-12-16): what a solution relies on is in its implementations' dependencies and its scope is its purpose. A row
that still carries the column (a consumer's records not yet migrated, or a fixture) is read as it says, so such records keep working. Standard library plus
``esoi``."""
from typing import Any, List, Mapping, Sequence

from esoi import split_ids


def delegates(solution_id: str, solutions: Mapping[str, Mapping[str, str]], implementations: Sequence[Mapping[str, Any]]) -> List[str]:
    """The ids of the solutions ``solution_id`` hands work to: its column ``delegates_to`` when its row still has one (``none`` left out), else every known
    solution its implementations name in ``uses_solution_ids``, in order, never itself."""
    row = solutions.get(solution_id, {})
    if "delegates_to" in row:
        return [owner for owner in split_ids(row.get("delegates_to", "")) if owner != "none"]
    used = [use for impl in implementations if impl.get("solution_id") == solution_id for use in split_ids(impl.get("uses_solution_ids", ""))]
    return [use for use in dict.fromkeys(used) if use != solution_id and use in solutions]
