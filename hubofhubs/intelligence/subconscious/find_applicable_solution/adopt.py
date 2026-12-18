"""Adopt the hub's finder for ESOI: with the hub installed, Specification search and Solution consideration call the plain Fused Similarity unless a caller adopted another
implementation of Find an applicable solution. The plain finder is the default because it calls no model; a model-assisted one (``judged.py``) is adopted by a caller that
supplies its model call."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Sequence

from hubofhubs.intelligence.subconscious.find_applicable_solution import fused


def finder(entries: Sequence[Mapping[str, Any]], purpose: str, approach: str, problems: str, ideals: str, count: int) -> List[Dict[str, Any]]:
    """The function ESOI's hook calls: ``finder(entries, purpose, approach, problems, ideals, count)``."""
    return fused.find(entries, purpose, approach, problems, ideals, count)


def adopt_finder() -> None:
    """Make Fused Similarity the finder ESOI calls, unless a caller already adopted another one."""
    from esoi.understanding.find_applicable_solution import find_applicable
    if find_applicable.adopted_by_call["finder"] is None:
        find_applicable.adopt(finder)
