"""Example Matching arm: a label ranks by its single best (nearest) example, through the product's own vector search or, with only an embedder, the
pure-Python ``embedded_search``. This repo imports no vector library; model calls are never made here."""
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.body.example_matching.embedded_search import embedded_search
from hubofhubs.body.example_matching.matching_report import normalised

#: ``nearest`` asks ``search`` for this many times the limit, so a worse-ranked example of another label still has room to surface before the cut.
SEARCH_MULTIPLE = 4

#: With ``leave_out`` a search that cannot skip texts itself is asked for this many more hits, and the equal ones are dropped before ranking.
LEAVE_OUT_EXTRA = 3

Search = Callable[[str, int], Sequence[Mapping[str, Any]]]


def clean_examples(examples: Sequence[Mapping[str, Any]]) -> List[Dict[str, str]]:
    """The labeled examples as plain ``{"label", "example"}`` rows."""
    return [{"label": str(e.get("label", "")), "example": str(e.get("example", ""))} for e in examples]


def hits_of(search: Optional[Search], request: str, wanted: int, leave_out: Sequence[str] = ()) -> List[Mapping[str, Any]]:
    """What ``search`` returns for ``request``, or ``[]`` when there is no search or it raises: a supporting step never fails a turn. With ``leave_out``
    (texts) no hit whose normalised example equals one of them is returned: a search that has ``accepts_leave_out`` (``embedded_search``) skips them itself;
    any other (a product's own store) is asked for ``LEAVE_OUT_EXTRA`` more hits and the equal ones are dropped, whatever their source (declared or learned)."""
    if search is None:
        return []
    try:
        if not leave_out:
            return list(search(request, wanted) or ())
        if getattr(search, "accepts_leave_out", False):
            return list(search(request, wanted, leave_out=leave_out) or ())
        skip = {normalised(text) for text in leave_out}
        return [hit for hit in (search(request, wanted + LEAVE_OUT_EXTRA) or ()) if normalised(hit.get("example", "")) not in skip][:wanted]
    except Exception:  # noqa: BLE001 -- a failed search proposes nothing
        return []


def ranked(per_label: Dict[str, List[Mapping[str, Any]]], rank_of: Callable[[List[float]], float], floor: float, limit: int) -> List[Dict[str, Any]]:
    """One row per label, best first: ``rank_of`` turns a label's hit scores (best first) into its rank score; ``example`` is its closest example."""
    rows = []
    for label, hits in per_label.items():
        scores = sorted((float(h.get("score", 0.0)) for h in hits), reverse=True)
        score = rank_of(scores)
        if score >= floor:
            rows.append({"label": label, "example": str(max(hits, key=lambda h: float(h.get("score", 0.0))).get("example", "")), "score": round(score, 4)})
    rows.sort(key=lambda row: (-row["score"], row["label"]))
    return rows[:max(limit, 0)]


def group_by_label(hits: Sequence[Mapping[str, Any]], known: Sequence[str]) -> Dict[str, List[Mapping[str, Any]]]:
    """The hits grouped by label, keeping only labels among ``known`` (a hit for a label the product does not declare is never offered)."""
    out: Dict[str, List[Mapping[str, Any]]] = {}
    for hit in hits:
        label = str(hit.get("label", ""))
        if label in known:
            out.setdefault(label, []).append(hit)
    return out


@implementation("match-requests-to-labeled-examples", "nearest_example")
class NearestExample:
    """``search(request, k)`` is the product's own vector store and returns hits as ``{"label", "example", "score"}`` (``score`` 0..1, higher is closer).
    With no ``search`` and an ``embed`` (texts to vectors), ``embedded_search(examples, embed)`` is used. ``nearest`` asks for ``limit * SEARCH_MULTIPLE``
    hits, drops labels the examples do not declare and scores below ``floor``, and returns one row per label ranked by its single best example. No search
    at all, or one that raises, returns ``[]``. ``leave_out`` (texts) leaves every example equal to one of them out of the search, for an evaluation."""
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
        return ranked(grouped, lambda scores: scores[0], self.floor, limit)
