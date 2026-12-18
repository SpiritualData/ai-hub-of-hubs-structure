"""Fused Similarity: the hub's plain implementation of Find an applicable solution, with no model.

Every specification gets one similarity to the purpose of the job, from the lexical and dense rankings fused by reciprocal rank (``similarity.py``). When the approach is
given, each specification also gets its similarity to the approach; when problems are given, the best similarity of the problems to the specification (or to the problems
it links to); when ideals are given, the same over its ideals. How much each counts follows the Weighing assumptions of the library and no number is chosen here: the purpose
is the primary input, "matters more" is known and how much more is not (D4), so it is a node of its own with half the weight, and what is given of the approach, problems and
ideals share the other half equally (D2, D3). With only the purpose given it has the whole weight. The likelihood returned is that similarity relative to the best (this
finder orders, it does not estimate a probability, and says so in the number it gives), and the adapting parameter is empty: this finder cannot say how to adapt. Nothing is
returned when neither ranking found any word or meaning shared with the purpose."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.find_applicable_solution.similarity import similarity_for



def linked_best(entries: Sequence[Mapping[str, Any]], sim: Mapping[str, float], kind: str) -> Dict[str, float]:
    """For each entry, the best similarity among the entries of ``kind`` it links to, or its own when it is of that kind."""
    kind_of = {e["id"]: e.get("kind", "") for e in entries}
    out: Dict[str, float] = {}
    for e in entries:
        best = sim.get(e["id"], 0.0) if e.get("kind") == kind else 0.0
        for ref in e.get("refs") or ():
            if kind_of.get(ref) == kind:
                best = max(best, sim.get(ref, 0.0))
        out[e["id"]] = best
    return out


def fused_scores(entries: Sequence[Mapping[str, Any]], purpose: str, approach: str = "", problems: str = "", ideals: str = "") -> Dict[str, float]:
    """The weighted similarity of every entry to the job (see the module)."""
    similarity = similarity_for(entries)
    by_purpose = similarity.of(purpose)
    if not by_purpose:
        return {}
    others: List[Dict[str, float]] = []
    if approach.strip():
        others.append(similarity.of(approach))
    if problems.strip():
        others.append(linked_best(entries, similarity.of(problems), "problem"))
    if ideals.strip():
        others.append(linked_best(entries, similarity.of(ideals), "ideal"))
    if not others:
        return by_purpose
    ids = {e["id"] for e in entries}
    return {i: 0.5 * by_purpose.get(i, 0.0) + 0.5 * sum(o.get(i, 0.0) for o in others) / len(others) for i in ids}


def find(entries: Sequence[Mapping[str, Any]], purpose: str, approach: str = "", problems: str = "", ideals: str = "", count: int = 5) -> List[Dict[str, Any]]:
    """Candidates best first, from the entries given (the caller scopes them; a search of solutions passes the solutions): ``{"id", "likelihood", "adapting_parameter"}``, empty when nothing shares a word or meaning with the purpose."""
    if not entries or not (purpose or "").strip():
        return []
    scores = fused_scores(entries, purpose, approach, problems, ideals)
    top = max(scores.values(), default=0.0)
    if top <= 0.0:
        return []
    ranked = sorted(((i, s) for i, s in scores.items() if s > 0.0), key=lambda p: (-p[1], p[0]))
    return [{"id": i, "likelihood": round(s / top, 6), "adapting_parameter": ""} for i, s in ranked[:count]]


@implementation("find-applicable-solution", "fused_similarity")
class FusedSimilarity:
    """Lexical and dense similarity of the purpose (and approach, problems, ideals when given) to each solution, fused; no model is called."""
    REQUIRES = ()     # numpy and fastembed make the dense half; without them the lexical similarity stands alone

    def find(self, entries: Sequence[Mapping[str, Any]], purpose: str, approach: str = "", problems: str = "", ideals: str = "", count: int = 5) -> List[Dict[str, Any]]:
        return find(entries, purpose, approach, problems, ideals, count)
