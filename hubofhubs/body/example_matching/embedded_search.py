"""A pure-Python search over labeled examples, for a product that has no vector store of its own: ``embedded_search(examples, embed)`` returns the
``search(request, k)`` the matching arms take. The hub imports no vector library and no numpy; ``embed`` (texts to vectors) is handed in by the caller."""
import math
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from hubofhubs.body.example_matching.matching_report import normalised


def cosine(a: Sequence[float], b: Sequence[float]) -> float:
    """Cosine closeness of two vectors, clamped to 0..1 (a negative cosine is no closeness); 0.0 when either has no length."""
    dot = sum(x * y for x, y in zip(a, b))
    norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return max(0.0, min(1.0, dot / norm)) if norm else 0.0


def embedded_search(examples: Sequence[Mapping[str, Any]], embed: Callable[[List[str]], Sequence[Sequence[float]]]) -> Callable[..., List[Dict[str, Any]]]:
    """``search(request, k, leave_out=())`` over ``examples`` (each ``{"label", "example"}``): the ``k`` closest examples as ``{"label", "example", "score"}``, best first.

    The examples are embedded once, on the first search (a product that never searches pays nothing), and the request is embedded with THE SAME ``embed``
    callable. A request and an example are the same kind of text (a person's words asking for something), so one role serves both: an embedder that has a
    ``document`` role for stored text and a ``query`` role for the search text would put them in different regions, and that measurably separated
    supported from unsupported requests worse. Pure-Python cosine, fine for a few thousand examples; a product with more uses its own store.

    ``leave_out`` (texts) skips every example whose normalised text equals one of them, so an evaluation can search a request that is also an example without
    the example answering for itself. The returned function sets ``accepts_leave_out`` so a caller knows it can pass the argument; a product's own store
    that cannot is filtered after the fact by ``hits_of``."""
    rows = [{"label": str(e.get("label", "")), "example": str(e.get("example", ""))} for e in examples]
    cache: Dict[str, Optional[List[Sequence[float]]]] = {"vectors": None}

    def search(request: str, k: int, leave_out: Sequence[str] = ()) -> List[Dict[str, Any]]:
        if not rows or k <= 0:
            return []
        if cache["vectors"] is None:
            cache["vectors"] = list(embed([row["example"] for row in rows]))
        query = embed([request])[0]
        skip = {normalised(text) for text in leave_out}
        scored = [dict(row, score=cosine(query, vector)) for row, vector in zip(rows, cache["vectors"]) if normalised(row["example"]) not in skip]
        scored.sort(key=lambda hit: (-hit["score"], hit["label"], hit["example"]))
        return scored[:k]

    search.accepts_leave_out = True  # type: ignore[attr-defined]
    return search
