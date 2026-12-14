"""Muscle Memory arm: the operations a consumer declares, ranked for a request by the nearest labeled example in meaning, through a vector search the
consumer supplies. This repo imports no vector library and makes no model call; the search itself is the consumer's own store.
"""
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.body.muscle_memory.declared_operations import CARRIED

#: A hit whose closeness (0..1, higher is closer) is below this is unrelated and is never offered.
FLOOR = 0.3
#: ``recall`` asks ``search`` for this many times the limit, so a worse-ranked example of a different operation still has room to surface before the cut.
SEARCH_MULTIPLE = 4


def examples_of(operations: Sequence[Mapping[str, Any]]) -> List[Dict[str, str]]:
    """The labeled examples a consumer upserts into its own vector store: one per declared ``examples`` entry and one for ``when``, so the declaration stays
    the single source of the labels. Each entry is ``{"operation", "example"}``."""
    out: List[Dict[str, str]] = []
    for operation in operations:
        name = str(operation.get("name", ""))
        when = str(operation.get("when", ""))
        if when:
            out.append({"operation": name, "example": when})
        for example in operation.get("examples", ()):
            out.append({"operation": name, "example": str(example)})
    return out


@implementation("muscle-memory", "labeled_examples")
class LabeledExamples:
    """``search(request, k)`` is supplied by the consumer (its own vector store) and returns hits as ``{"operation", "example", "score"}`` (``score`` in
    0..1, higher is closer). ``recall`` asks ``search`` for ``limit * SEARCH_MULTIPLE`` hits, keeps each operation's best example, drops hits below
    ``floor`` and operations not in the ``operations`` this arm was constructed with, and returns the same result shape as ``DeclaredOperations`` (``name``,
    ``when``, ``examples``, ``call``, ``parameters``, ``response``, ``read_only``, ``score``, ``why``), with ``why`` naming the matched example. No
    ``search`` given, or one that raises, recalls nothing: a supporting step never fails a turn."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, operations: Sequence[Mapping[str, Any]] = (), search: Optional[Callable[[str, int], Sequence[Mapping[str, Any]]]] = None,
                 floor: float = FLOOR):
        self.declared = [dict(operation) for operation in operations]
        self.search = search
        self.floor = floor

    def operations(self) -> Sequence[Mapping[str, Any]]:
        return [{key: operation.get(key, "" if key != "parameters" else {}) for key in CARRIED} for operation in self.declared]

    def recall(self, request: str, limit: int = 3) -> Sequence[Mapping[str, Any]]:
        if self.search is None:
            return []
        try:
            hits = self.search(request, max(limit, 0) * SEARCH_MULTIPLE)
        except Exception:  # noqa: BLE001 -- a supporting step never fails a turn
            return []
        by_name = {str(operation.get("name", "")): operation for operation in self.declared}
        best: Dict[str, Dict[str, Any]] = {}
        for hit in hits or ():
            name = str(hit.get("operation", ""))
            score = float(hit.get("score", 0.0))
            if name not in by_name or score < self.floor:
                continue
            if name not in best or score > best[name]["score"]:
                best[name] = {"name": name, "example": str(hit.get("example", "")), "score": score}
        ranked = sorted(best.values(), key=lambda item: (-item["score"], item["name"]))[:max(limit, 0)]
        out: List[Dict[str, Any]] = []
        for item in ranked:
            operation = by_name[item["name"]]
            out.append({**{key: operation.get(key, "" if key != "parameters" else {}) for key in CARRIED},
                        "score": round(item["score"], 4), "why": f'nearest in meaning to the labeled example "{item["example"]}"'})
        return out
