"""Example Matching arms that read the FORM of a request: the request and the examples are masked (``masking.masked``: names, titles, quoted text, links,
dates and amounts become placeholders) before they are embedded, so what is asked for outweighs what it is about. ``MaskedExamples`` ranks by the nearest
masked example; ``FusedMaskedExamples`` fuses that ranking with the plain one by reciprocal rank, so a request whose content is the clue still has it."""
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.body.example_matching.embedded_search import embedded_search
from hubofhubs.body.example_matching.masking import masked
from hubofhubs.body.example_matching.nearest_example import SEARCH_MULTIPLE, Search, clean_examples, group_by_label, hits_of, ranked

#: The constant of reciprocal rank fusion (the value its authors gave, not tuned here): a label at rank ``r`` adds ``1 / (FUSION_CONSTANT + r)``.
FUSION_CONSTANT = 60

Embed = Callable[[List[str]], Sequence[Sequence[float]]]


def masking_embed(embed: Embed, known_terms: Sequence[str]) -> Embed:
    """``embed`` that reads each text masked: examples and requests pass through the same function, so they are masked identically."""
    return lambda texts: embed([masked(text, known_terms) for text in texts])


@implementation("match-requests-to-labeled-examples", "masked_examples")
class MaskedExamples:
    """A label ranks by its single best example, found by nearness of the MASKED texts. ``embed`` (texts to vectors) is handed in; ``known_terms`` are names
    and titles the product already knows (masked as ``<name>`` whatever their case). ``examples`` and ``leave_out`` are the original texts, never masked ones.
    A product with its own store passes ``search`` instead: the store must then hold ``masked_examples()``, and the request and ``leave_out`` are masked here."""
    REQUIRES = ()     # standard library only; the embedder or store is handed in

    def __init__(self, examples: Sequence[Mapping[str, Any]] = (), search: Optional[Search] = None, embed: Optional[Embed] = None, floor: float = 0.0,
                 known_terms: Sequence[str] = ()):
        self.declared = clean_examples(examples)
        self.known_terms = tuple(known_terms)
        self.own_store = search is not None
        self.search = search if search is not None else (embedded_search(self.declared, masking_embed(embed, self.known_terms)) if embed is not None else None)
        self.floor = floor

    def examples(self) -> Sequence[Mapping[str, Any]]:
        return [dict(e) for e in self.declared]

    def masked_examples(self) -> List[Dict[str, str]]:
        """The examples as a store that has no masking of its own should hold them."""
        return [{"label": e["label"], "example": masked(e["example"], self.known_terms)} for e in self.declared]

    def nearest(self, request: str, limit: int = 5, leave_out: Sequence[str] = ()) -> Sequence[Mapping[str, Any]]:
        if self.own_store:
            request, leave_out = masked(request, self.known_terms), [masked(text, self.known_terms) for text in leave_out]
        grouped = group_by_label(hits_of(self.search, request, max(limit, 0) * SEARCH_MULTIPLE, leave_out), {e["label"] for e in self.declared})
        return ranked(grouped, lambda scores: scores[0], self.floor, limit)


@implementation("match-requests-to-labeled-examples", "fused_masked_examples")
class FusedMaskedExamples:
    """Two rankings of the labels, one over the plain texts and one over the masked texts (each by the single best example), are fused by reciprocal rank
    with no weight: a label's rank score is the sum of ``1 / (60 + rank)`` over the rankings it appears in, so a label near the top of either is near the top
    of both, and a label found by only one still counts. A row's ``score`` is the mean of the label's two cosines (0 where a ranking lacks it), so the
    best score still says how close the request is to any example. Needs ``embed``; the same callable embeds plain and masked texts."""
    REQUIRES = ()     # standard library only; the embedder is handed in

    def __init__(self, examples: Sequence[Mapping[str, Any]] = (), embed: Optional[Embed] = None, floor: float = 0.0, known_terms: Sequence[str] = ()):
        self.declared = clean_examples(examples)
        self.floor = floor
        self.plain = embedded_search(self.declared, embed) if embed is not None else None
        self.masked = embedded_search(self.declared, masking_embed(embed, known_terms)) if embed is not None else None

    def examples(self) -> Sequence[Mapping[str, Any]]:
        return [dict(e) for e in self.declared]

    def nearest(self, request: str, limit: int = 5, leave_out: Sequence[str] = ()) -> Sequence[Mapping[str, Any]]:
        known = {e["label"] for e in self.declared}
        wanted = max(limit, 0) * SEARCH_MULTIPLE
        rankings = []
        for search in (self.plain, self.masked):
            rows = ranked(group_by_label(hits_of(search, request, wanted, leave_out), known), lambda scores: scores[0], self.floor, len(known))
            rankings.append(rows)
        fused: Dict[str, Dict[str, Any]] = {}
        for rows in rankings:
            for rank, row in enumerate(rows, start=1):
                entry = fused.setdefault(row["label"], {"label": row["label"], "example": row["example"], "fused": 0.0, "best": rank, "cosines": 0.0, "closest": 0.0})
                entry["fused"] += 1.0 / (FUSION_CONSTANT + rank)
                entry["best"] = min(entry["best"], rank)
                entry["cosines"] += row["score"]
                if row["score"] > entry["closest"]:
                    entry["closest"], entry["example"] = row["score"], row["example"]
        order = sorted(fused.values(), key=lambda e: (-e["fused"], e["best"], e["label"]))
        return [{"label": e["label"], "example": e["example"], "score": round(e["cosines"] / len(rankings), 4)} for e in order[:max(limit, 0)]]
