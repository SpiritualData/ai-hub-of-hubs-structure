"""Example Matching rival arm: a label ranks by the mean of its best three examples, so one lucky near-copy cannot lift a label that its other examples do
not support. Same constructor and search as ``NearestExample``."""
from typing import Any, Callable, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.body.example_matching.embedded_search import embedded_search
from hubofhubs.body.example_matching.nearest_example import SEARCH_MULTIPLE, Search, clean_examples, group_by_label, hits_of, ranked

#: How many of a label's best hits are averaged.
VOTES = 3


def mean_of_best(scores: List[float]) -> float:
    """The mean of the best ``VOTES`` scores (best first); a label with fewer hits averages what it has."""
    best = scores[:VOTES]
    return sum(best) / len(best) if best else 0.0


@implementation("match-requests-to-labeled-examples", "voted_examples")
class VotedExamples:
    """Same ``search``, ``embed`` and ``floor`` as ``NearestExample``; a label's rank is the mean of its best three hits."""
    REQUIRES = ()     # standard library only; the embedder or store is handed in

    def __init__(self, examples: Sequence[Mapping[str, Any]] = (), search: Optional[Search] = None,
                 embed: Optional[Callable[[List[str]], Sequence[Sequence[float]]]] = None, floor: float = 0.0):
        self.declared = clean_examples(examples)
        self.search = search if search is not None else (embedded_search(self.declared, embed) if embed is not None else None)
        self.floor = floor

    def examples(self) -> Sequence[Mapping[str, Any]]:
        return [dict(e) for e in self.declared]

    def nearest(self, request: str, limit: int = 5, leave_out: Sequence[str] = ()) -> Sequence[Mapping[str, Any]]:
        grouped = group_by_label(hits_of(self.search, request, max(limit, 0) * SEARCH_MULTIPLE, leave_out), {e["label"] for e in self.declared})
        return ranked(grouped, mean_of_best, self.floor, limit)
