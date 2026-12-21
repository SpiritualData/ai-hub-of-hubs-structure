"""Milestone sentence to metric and tier: a model reads a milestone written in the owner's own words, the metrics of its solution with what each tier
measures, and the milestone of the containing solution, and names the metric and tier that would show it met and a target time, or says that no metric
measures it yet. Code validates the model's answer against what it was given (an unknown metric or tier, or a target later than the containing
milestone's, is never trusted); only a model decides which metric fits, never a keyword or regex match. Standard library plus the hub and ``esoi``."""
import json
import re
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from esoi import Lazy, implementation

from hubofhubs.world.model_plumbing.interface import ModelPlumbing

FENCE = re.compile(r"^```(?:json)?\s*|\s*```$")
RULES = "Write plainly. Use no em dashes. Reply with JSON only, no markdown."
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

ASK = """A milestone written in an intent owner's own words, and the metrics of its solution.

Milestone: {sentence}
{containing_block}Metrics (each with the tiers and what passing each one means):
{listed}
{rules} Which metric and tier would show this milestone met, and by when (no later than the containing milestone's target, if one is given)?
When no metric here measures this milestone, say so. Shape:
{{"metric_id": "<metric id from the list above, or empty if none measures it>", "tier": "<tier from that metric's list>", "target": "<YYYY-MM-DD, or empty>", "why": "<one sentence>"}}"""


def parse_json(text: Any) -> Dict[str, Any]:
    raw = FENCE.sub("", str(text or "").strip())
    start, end = raw.find("{"), raw.rfind("}")
    try:
        found = json.loads(raw[start:end + 1]) if start >= 0 and end > start else {}
    except ValueError:
        return {}
    return found if isinstance(found, dict) else {}


def tier_line(t: Mapping[str, Any]) -> str:
    return f"  - tier {t.get('tier')} ({t.get('stage') or ''}): {t.get('meaning') or '(no description written)'}"


def listed(metrics: Sequence[Mapping[str, Any]]) -> str:
    lines: List[str] = []
    for m in metrics:
        lines.append(f"- {m.get('id')} ({m.get('name') or m.get('id')}): {m.get('purpose') or ''}")
        lines.extend(tier_line(t) for t in m.get("tiers") or ())
    return "\n".join(lines) if lines else "(no metrics given)"


def none_found(reason: str) -> Dict[str, Any]:
    return {"metric_id": "", "unresolved": reason}


#: The word a model may put before a tier it names.
TIER_WORD = re.compile(r"^tier[\s:-]*", re.I)


@implementation("translate-success-into-metrics", "milestone_tier")
class MilestoneTier:
    """A model reads the milestone's sentence, the metrics of its solution and the containing milestone's target, and names the metric, tier and target
    time that would show it met, or says that no metric measures it yet. Needs ``Model Plumbing``."""
    REQUIRES = ()     # the model comes through Model Plumbing
    PAID = True

    def __init__(self, plumbing: Lazy[ModelPlumbing], tier: str = "balanced"):
        self.plumbing, self.tier = plumbing, tier

    def translate_milestone(self, sentence: str, metrics: Sequence[Mapping[str, Any]], containing: Optional[Mapping[str, Any]] = None,
                             ask: Optional[Callable[[str], str]] = None) -> Mapping[str, Any]:
        sentence = str(sentence or "").strip()
        if not sentence:
            return none_found("the milestone has no sentence yet")
        if not metrics:
            return none_found("no metrics were given to translate this milestone against")
        containing_block = f"Containing milestone: {containing.get('sentence')} (target {containing.get('target') or 'none set'})\n" if containing else ""
        prompt = ASK.format(sentence=sentence, containing_block=containing_block, listed=listed(metrics), rules=RULES)
        try:
            raw = ask(prompt) if ask is not None else self.plumbing.ask(prompt, self.tier)
        except Exception:  # noqa: BLE001 -- an unreadable reply measures nothing yet
            return none_found("the model reply could not be read")
        data = parse_json(raw)
        metric_id = str(data.get("metric_id") or "").strip()
        if not metric_id:
            return none_found(str(data.get("why") or "no metric here measures this milestone"))
        by_id = {str(m.get("id")): m for m in metrics}
        metric = by_id.get(metric_id)
        if metric is None:
            return none_found(f"{metric_id!r} is not one of the metrics given")
        tier = TIER_WORD.sub("", str(data.get("tier") if data.get("tier") is not None else "").strip()).strip()     # "tier 3" and "tier-3" name tier 3
        tier_names = {str(t.get("tier")) for t in metric.get("tiers") or ()}
        if tier not in tier_names:
            return none_found(f"tier {tier!r} is not one of {metric_id}'s tiers")
        target = str(data.get("target") or "").strip()
        if target:
            if not ISO_DATE.match(target):
                return none_found(f"{target!r} is not a date (YYYY-MM-DD)")
            own_target = str((containing or {}).get("target") or "")
            if own_target and ISO_DATE.match(own_target) and target > own_target:
                return none_found(f"{target} is later than the containing milestone's target ({own_target})")
        return {"metric_id": metric_id, "tier": tier, "target": target, "why": str(data.get("why") or "")}


def metric_tiers(config: Any, solution_id: str) -> List[Dict[str, Any]]:
    """The ``metrics`` argument of ``translate_milestone`` for a solution of an ESOI project: each of its metrics with its cascade read by the
    library's own parser (``esoi.optimization.leaderboard.cascade_stages``), so a caller never parses the brackets itself. A metric with no readable
    cascade is given with an empty ``tiers`` list, never skipped."""
    from esoi.optimization.leaderboard import cascade_stages, tiers as tiers_module
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry.tables import ids

    loaded = registry.load(config)
    solution = next((s for s in loaded.every_solution() if s.get("solution_id") == solution_id), None)
    if solution is None:
        return []
    by_id = {m.get("metric_id", ""): m for m in loaded.metrics}
    out: List[Dict[str, Any]] = []
    for metric_id in ids(solution.get("metric_ids", "")):
        metric = by_id.get(metric_id)
        if metric is None:
            continue
        stages, errors = cascade_stages.load_stages(config, metric)
        numbers = tiers_module.stage_tiers(stages) if stages and not errors else []
        rows = [{"tier": tiers_module.label(n), "stage": s.name, "meaning": s.instruction or s.pass_text or ""}
                for s, n in zip(stages, numbers) if n is not None]
        out.append({"id": metric_id, "name": metric.get("name", "") or metric_id, "purpose": metric.get("purpose", ""), "tiers": rows})
    return out
