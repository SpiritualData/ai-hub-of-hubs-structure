"""Specification ranking: the hub's ranking of specifications for a request, by the similarity of problems first and then of ideals.

Role: ESOI holds no ranking algorithm (the author, 2026-12-17: a ranking that counts as AI belongs here). Specification search and Solution consideration
call a ranking they are given (``esoi.understanding.spec_search.ranking_hook``: ``ranking(entries, text, k)``), and this is the hub's. Each index entry
(a problem, an ideal, a solution, an implementation, a metric, an intent) is first given one similarity to the request by fusing a lexical ranking and a
dense (embedding) ranking with the Context Retriever's reciprocal rank fusion (``context_retriever.fusion.rrf``). Then every entry gets a problem
similarity and an ideal similarity from the problems and ideals it links to: a solution (or implementation, metric, intent) takes the best of its linked
problems and of its linked ideals, a problem its own similarity and the best of its linked ideals, an ideal the best of its linked problems and its own. Entries
are ordered by problem similarity in bands first, and inside a band by ideal similarity, so a candidate whose problem is the request's problem comes before one
that only shares its ideal, and the ideal settles the order among equal problems. When no entry is close enough to the request (the dense floor, or with no
embedding model no word of the request in any entry) the answer is empty, which the search reads as "nothing bears".

The constants were written before any score was seen and are not fitted to one: bands of 0.1 (a tenth of the scaled similarity is one step of problem
similarity), a dense cosine floor of 0.6 (read off a handful of related and unrelated requests: bge-small puts unrelated text near 0.5) and a damping of 0.8 for what stands in for a link (a candidate's own words when it records no problem, the problems and ideals an implementation or metric takes from its solution). Standard library,
the hub and ``esoi``; numpy and fastembed are imported by the dense arm only when it runs, and without them the ranking is the lexical one alone.
"""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

BAND = 0.1
DENSE_FLOOR = 0.6
INHERITED = 0.8
IDEAL_WEIGHT = 0.08       # inside a band the ideal decides: 0.08 of the 0.1 band, the rest the problem similarity itself
PROBLEM_TIE = 0.01
NAME = "problems_then_ideals"

_fitted: Dict[str, Any] = {}


def text_of(entry: Mapping[str, Any]) -> str:
    """The words an entry is matched on: its title and its summary."""
    return f"{entry.get('title', '')}\n{entry.get('summary', '')}".strip()


def local_model() -> Any:
    """The bge-small model from a folder on this machine, or ``None``: it never downloads and never waits, because a ranking that cannot embed is a lexical one,
    not a slow one. The folders tried are fastembed's own default and ``~/.cache/fastembed``."""
    try:
        from pathlib import Path
        from fastembed import TextEmbedding
        from hubofhubs.intelligence.subconscious.context_retriever.dense import MODEL, THREADS
    except Exception:   # noqa: BLE001  fastembed is not installed
        return None
    for folder in (None, str(Path.home() / ".cache" / "fastembed")):
        try:
            return TextEmbedding(model_name=MODEL, threads=THREADS, local_files_only=True, **({"cache_dir": folder} if folder else {}))
        except Exception:   # noqa: BLE001  this folder does not hold the model
            continue
    return None


class Similarity:
    """One similarity in [0, 1] of every entry to a request: the lexical and dense rankings of the entries fused by reciprocal rank, scaled to the best.

    ``dense`` says whether the embedding model ran; ``closest`` is the best cosine of any entry (1.0 when no dense ranking ran, which leaves the floor to
    the empty-lexical test)."""

    def __init__(self, entries: Sequence[Mapping[str, Any]]) -> None:
        from hubofhubs.intelligence.subconscious.context_retriever.lexical import Bm25Fielded
        from hubofhubs.intelligence.subconscious.context_retriever.units import build_corpus
        self.entries = list(entries)
        files = {f"{i:05d}": text_of(e) or e["id"] for i, e in enumerate(self.entries)}
        self.corpus = build_corpus(files, unit="file")
        self.lexical = Bm25Fielded()
        self.lexical.adopt(self.corpus)
        self.dense: Any = None
        model = local_model()
        if model is not None:
            try:
                from hubofhubs.intelligence.subconscious.context_retriever.dense import DenseBgeSmall
                dense = DenseBgeSmall()
                dense.model = model
                dense.adopt(self.corpus)
                self.dense = dense
            except Exception:   # noqa: BLE001  numpy is missing here: the lexical ranking stands alone, as for any supporting step
                self.dense = None

    def of(self, text: str) -> Tuple[Dict[str, float], float]:
        """``({entry id: similarity}, closest cosine)`` for a request."""
        from hubofhubs.intelligence.subconscious.context_retriever.fusion import rrf, scale
        rankings = [self.lexical.ranking(text)]
        closest = 1.0
        if self.dense is not None:
            dense_ranking = self.dense.ranking(text)
            rankings.append(dense_ranking)
            closest = max((score for _, score in dense_ranking), default=0.0)
        elif not rankings[0]:
            closest = 0.0
        fused = scale(rrf(rankings)) if any(rankings) else {}
        return {self.entries[i]["id"]: v for i, v in fused.items()}, closest


def similarity_for(entries: Sequence[Mapping[str, Any]]) -> Similarity:
    """The fitted similarity of an index, kept until the entries change (their ids and digests are the key)."""
    key = "|".join(f"{e['id']}:{e.get('digest', '')}:{len(text_of(e))}" for e in entries)
    if _fitted.get("key") != key:
        _fitted.update(key=key, similarity=Similarity(entries))
    return _fitted["similarity"]


def problem_and_ideal(entries: Sequence[Mapping[str, Any]], sim: Mapping[str, float]) -> Dict[str, Tuple[float, float]]:
    """Each entry's (problem similarity, ideal similarity): see the module's role."""
    kind = {e["id"]: e.get("kind", "") for e in entries}
    best_of = lambda ids, wanted: max((sim.get(i, 0.0) for i in ids if kind.get(i) == wanted), default=0.0)
    own: Dict[str, Tuple[float, float]] = {}
    for e in entries:
        links = [r for r in e.get("refs") or () if r in kind]
        problems, ideals = best_of(links, "problem"), best_of(links, "ideal")
        mine = sim.get(e["id"], 0.0)
        if e.get("kind") == "problem":
            problems = max(problems, mine)
        elif e.get("kind") == "ideal":
            ideals = max(ideals, mine)
        else:
            problems = max(problems, INHERITED * mine)     # what records no problem is read by its own words, damped, so a record without links is still found
        own[e["id"]] = (problems, ideals)
    out = dict(own)
    for e in entries:
        if e.get("kind") in ("implementation", "metric"):
            owners = [r for r in e.get("refs") or () if kind.get(r) == "solution"]
            inherited = [own[r] for r in owners]
            if inherited:
                problems = max(INHERITED * p for p, _ in inherited)
                ideals = max(INHERITED * i for _, i in inherited)
                out[e["id"]] = (max(own[e["id"]][0], problems), max(own[e["id"]][1], ideals))
    return out


def ranking(entries: Sequence[Mapping[str, Any]], text: str, k: int) -> List[Tuple[str, float]]:
    """``(id, score)`` pairs, best first, for the ESOI ranking hook: problems first, in bands, then ideals; empty when nothing bears on the request."""
    if not entries or not (text or "").strip():
        return []
    similarity = similarity_for(entries)
    sim, closest = similarity.of(text)
    if not sim or closest < DENSE_FLOOR:
        return []
    levels = problem_and_ideal(entries, sim)
    scored = []
    for e in entries:
        problems, ideals = levels[e["id"]]
        if problems <= 0.0 and ideals <= 0.0:
            continue
        band = int(problems / BAND + 1e-9)
        scored.append((e["id"], round(band * BAND + IDEAL_WEIGHT * ideals + PROBLEM_TIE * problems, 6)))
    return sorted(scored, key=lambda pair: (-pair[1], pair[0]))[:k]


def adopt_ranking() -> None:
    """Make this the ranking ESOI's Specification search and Solution consideration call, unless a caller already adopted another one."""
    from esoi.understanding.spec_search import ranking_hook
    if ranking_hook.adopted_by_call["ranking"] is None:
        ranking_hook.adopt(ranking)


@implementation("spec-search", NAME)
class ProblemsThenIdeals:
    """The hub's implementation of ESOI's Specification search (and so of the ranking Consider existing solutions calls): ``rank`` is ``ranking``."""
    REQUIRES = ()     # numpy and fastembed make the dense half; without them the lexical ranking stands alone

    def rank(self, entries: Sequence[Mapping[str, Any]], text: str, k: int) -> List[Tuple[str, float]]:
        return ranking(entries, text, k)
