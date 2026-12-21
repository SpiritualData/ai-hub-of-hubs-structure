"""Neural Pathways arm: the steps a request needs, found by nearness in meaning, from what earlier requests did and from the reads the system declares."""
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

from hubofhubs.body.example_matching.embedded_search import embedded_search
from hubofhubs.body.example_matching.nearest_example import group_by_label, hits_of
from hubofhubs.intelligence.subconscious.neural_pathways.strengthened_paths import SIMILAR_REQUEST, StrengthenedPaths

#: The least nearness in meaning an earlier request needs with this one for its steps to count (nearness is a cosine, 0..1).
LOG_NEAR = 0.6
#: The least nearness a declared read's best example needs with this request for the read to be offered with an empty or a silent log.
DECLARED_NEAR = 0.6
#: The most declared reads offered for one request.
MAX_DECLARED = 3
#: A declared read is offered only when its best example is within this much of the best declared read's, so a distant read never rides along.
DECLARED_MARGIN = 0.08

Search = Callable[[str, int], Sequence[Mapping[str, Any]]]
Embed = Callable[[List[str]], Sequence[Sequence[float]]]


@implementation("offer-steps-that-similar-requests-needed", "matched_paths")
class MatchedPaths(StrengthenedPaths):
    """``StrengthenedPaths`` with similarity measured by meaning, plus reads the system declares so a new system is fast on day one.

    ``embed`` (texts to vectors, handed in; this repo imports no vector library) measures how near each earlier request is to this one; every rule of
    ``StrengthenedPaths`` (strengthening, fading, failure penalty, two distinct requests, scope tags) is unchanged, only the nearness is a meaning's. Without
    ``embed``, or when it raises, wording is what is compared, exactly as ``StrengthenedPaths`` does.

    ``declared`` are the reads the system itself knows, each ``{"name", "examples", "read_only", "steps"}`` (``steps`` are ``{kind, name, args}`` rows
    offered as they stand). ``search(request, k)`` is the system's own vector search over the labeled examples, hits as ``{"label", "example", "score"}``
    with ``label`` a declared ``name``; without it, ``embed`` searches the declared examples in plain Python. A declared read is offered only when it is
    ``read_only`` and its best example is near enough, never a write, and not when the log already offers a step of the same kind and name. A step the log
    offers has ``seen`` of at least 2; a declared read has ``seen`` 0 and a ``why`` that says it is declared, so a consumer can tell them apart. No model
    call here, nothing written, nothing run, never raises."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, history: Sequence[Mapping[str, Any]] = (), scope_tags: Sequence[str] = (), search: Optional[Search] = None,
                 embed: Optional[Embed] = None, declared: Sequence[Mapping[str, Any]] = ()):
        super().__init__(history, scope_tags)
        self.search = search
        self.embed = embed
        self.similar = LOG_NEAR if embed is not None else SIMILAR_REQUEST
        self.declared = [dict(d) for d in declared or ()]

    def closeness(self, request: str, usable: Sequence[Tuple[int, Mapping[str, Any]]]) -> Dict[str, float]:
        """Nearness in meaning of each usable earlier request; the wording's when there is no ``embed`` or it fails."""
        self.similar = SIMILAR_REQUEST
        if self.embed is None or not usable:
            return super().closeness(request, usable)
        try:
            rows = [{"label": str(n), "example": str(h.get("request", ""))} for n, h in usable]
            near = {str(hit["label"]): float(hit["score"]) for hit in embedded_search(rows, self.embed)(request, len(rows))}
            self.similar = LOG_NEAR
            return near
        except Exception:  # noqa: BLE001 -- a failed embedding falls back to wording, never fails a turn
            return super().closeness(request, usable)

    def declared_reads(self, request: str, taken: Sequence[Tuple[str, str]]) -> List[Dict[str, Any]]:
        """The declared read-only operations whose examples are nearest this request, as steps, never one the log already offers (``taken`` names those)."""
        named = {str(d.get("name", "")): d for d in self.declared if d.get("name")}
        reads = {name: d for name, d in named.items() if d.get("read_only") and d.get("steps")}
        search = self.search
        if search is None and self.embed is not None:
            rows = [{"label": name, "example": str(example)} for name, d in named.items() for example in d.get("examples", ())]
            search = embedded_search(rows, self.embed) if rows else None
        if not reads or search is None:
            return []
        grouped = group_by_label(hits_of(search, request, max(8 * len(named), 20)), list(named))
        scored = sorted(((max(float(h.get("score", 0.0)) for h in hits), name) for name, hits in grouped.items()), key=lambda pair: (-pair[0], pair[1]))
        if not scored or scored[0][1] not in reads:
            return []     # the nearest declared operation writes (or nothing is near): this is a request to act, so nothing is gathered ahead
        best = [(score, name) for score, name in scored if name in reads and score >= DECLARED_NEAR and score >= scored[0][0] - DECLARED_MARGIN]
        out: List[Dict[str, Any]] = []
        for score, name in best[:MAX_DECLARED]:
            for step in reads[name]["steps"]:
                kind, step_name = str(step.get("kind") or "read"), str(step.get("name", ""))
                if (kind, step_name) in taken or any(o["kind"] == kind and o["name"] == step_name for o in out):
                    continue
                out.append({"kind": kind, "name": step_name, "args": dict(step.get("args") or {}), "strength": round(score, 4), "seen": 0,
                            "why": f"declared read {name}, whose examples lie near this request"})
        return out

    def pathway(self, request: str, limit: int = 4) -> Sequence[Mapping[str, Any]]:
        try:
            learned = self.learned(request)
        except Exception:  # noqa: BLE001 -- never raises
            learned = []
        try:
            declared = self.declared_reads(request, [(str(step["kind"]), str(step["name"])) for step in learned])
        except Exception:  # noqa: BLE001
            declared = []
        return (learned + declared)[:max(limit, 0)]
