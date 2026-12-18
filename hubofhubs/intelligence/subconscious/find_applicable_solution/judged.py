"""Judged Top Fused: the hub's model-assisted implementation of Find an applicable solution.

The fused similarity of the purpose (and of the approach, problems and ideals when given; ``fused.py``) gathers the ``pool`` best candidates, and the Model Judge of Measure
solution applicability reads each with the problems and ideals it came from and returns the likelihood that it does the job and the parameter that would adapt it. The candidates
are returned in the order of that likelihood (ties keep the fused order), at most ``count``, each with the judge's likelihood and adapting parameter. Tags and similar words only
gathered the pool; the connections decide the order.

``pool`` is a parameter, not a constant here: the caller gives it, and the evaluation (``evaluation/find_applicable_solution``) records which value the metric prefers. A
candidate the judge could not judge keeps the fused order after the judged ones with a likelihood of 0, and the call that failed is raised to the caller as a note on the result,
never hidden. The ask is the model call the caller supplies (the hub's fast tier on the Claude CLI login)."""
from __future__ import annotations

from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.find_applicable_solution import applicability, fused



def find(ask: Callable[[str], str], entries: Sequence[Mapping[str, Any]], purpose: str, approach: str = "", problems: str = "", ideals: str = "", count: int = 5,
         pool: Optional[int] = None, job_id: str = "") -> List[Dict[str, Any]]:
    """Candidates best first by the judge's likelihood: ``{"id", "likelihood", "adapting_parameter", "reason"}``. ``pool`` is how many fused candidates the judge reads (``count`` when not given)."""
    gathered = fused.find(entries, purpose, approach, problems, ideals, pool or count)
    solutions = [c for c in gathered if next((e for e in entries if e["id"] == c["id"]), {}).get("kind") == "solution"] or gathered
    if not solutions:
        return []
    by_id = {e["id"]: e for e in entries}
    result = applicability.measure([ask], job_id or purpose, purpose, [by_id[c["id"]] for c in solutions], by_id, approach, problems, ideals)[0]
    if "__error__" in result:
        raise RuntimeError(f"the judge failed: {result['__error__']['reason']}")
    order = {c["id"]: n for n, c in enumerate(solutions)}
    scored = [(c["id"], result.get(c["id"], {}).get("likelihood", 0.0)) for c in solutions]
    scored.sort(key=lambda p: (-p[1], order[p[0]]))
    return [{"id": i, "likelihood": l, "adapting_parameter": result.get(i, {}).get("adapting_parameter", ""), "reason": result.get(i, {}).get("reason", "")} for i, l in scored[:count]]


@implementation("find-applicable-solution", "judged_top_fused")
class JudgedTopFused:
    """The fused similarity gathers the pool; a model judge of applicability orders it and says how to adapt each candidate."""
    REQUIRES = ()     # the model is the Claude CLI on the operator's login, called only when the caller supplies ``ask``

    def __init__(self, ask: Callable[[str], str], pool: Optional[int] = None) -> None:
        self.ask, self.pool = ask, pool

    def find(self, entries: Sequence[Mapping[str, Any]], purpose: str, approach: str = "", problems: str = "", ideals: str = "", count: int = 5) -> List[Dict[str, Any]]:
        return find(self.ask, entries, purpose, approach, problems, ideals, count, self.pool)
