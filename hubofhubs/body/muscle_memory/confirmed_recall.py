"""Muscle Memory arm: candidates from several ways of recalling, and one model's word on which of them the request asks for.

Each way of recalling proposes (shared wording, nearness to a labeled example); none of them can say on its own whether a request is supported at all,
since shared words and nearness both find something for an unrelated request. So every proposal is a candidate, and ``confirm`` (see
``labeled_examples.confirm_by_model``) names the one the request asks for, or none. With no ``confirm`` nothing is recalled: an unconfirmed candidate is
never offered. This repo makes the call only through what the caller hands it.
"""
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.body.muscle_memory.declared_operations import CARRIED


@implementation("answer-requests-with-practiced-operations", "confirmed_recall")
class ConfirmedRecall:
    """``arms`` are recall arms (each with ``recall(request, limit)``) whose results are pooled as candidates, the first arm's row kept when two name the
    same operation. ``confirm(request, candidates)`` returns the name of the one candidate the request asks for, or ``""``; each candidate is shown with the example
    requests its declaration (``operations``) holds. ``recall`` returns that one
    operation, or nothing. An arm or a confirmation that raises contributes nothing: a supporting step never fails a turn."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, arms: Sequence[Any] = (), confirm: Optional[Callable[[str, Sequence[Mapping[str, Any]]], str]] = None,
                 operations: Sequence[Mapping[str, Any]] = ()):
        self.arms = list(arms)
        self.confirm = confirm
        self.declared = [dict(operation) for operation in operations]

    def operations(self) -> Sequence[Mapping[str, Any]]:
        return [{key: operation.get(key, "" if key != "parameters" else {}) for key in CARRIED} for operation in self.declared]

    def candidates(self, request: str, limit: int = 3) -> List[Dict[str, Any]]:
        pooled: Dict[str, Dict[str, Any]] = {}
        for arm in self.arms:
            try:
                rows = arm.recall(request, limit)
            except Exception:  # noqa: BLE001 -- a supporting step never fails a turn
                rows = []
            for row in rows or ():
                pooled.setdefault(str(row.get("name", "")), dict(row))
        return list(pooled.values())

    def recall(self, request: str, limit: int = 3) -> Sequence[Mapping[str, Any]]:
        if self.confirm is None:
            return []
        found = self.candidates(request, limit)
        if not found:
            return []
        declared = {str(operation.get("name", "")): operation for operation in self.declared}
        shown = [dict(row, examples=list(declared.get(str(row.get("name", "")), {}).get("examples") or row.get("examples") or ())) for row in found]
        try:
            chosen = self.confirm(request, shown)     # the model also reads the requests each declaration says it serves
        except Exception:  # noqa: BLE001 -- a supporting step never fails a turn
            return []
        return [dict(row, why=str(row.get("why", "")) + ", confirmed by a model") for row in found if row.get("name") == chosen][:1]
