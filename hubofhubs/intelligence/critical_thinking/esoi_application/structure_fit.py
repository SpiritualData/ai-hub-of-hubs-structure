"""Structure fit for what AI writes into specifications (ESOI's ``measure-structure-fit``), asked of the cheapest model tier.

``check_write`` rates one write before it lands; when the rating refuses it, the part the refusal names is mended once and rated again. ``rate_missing`` rates the
implementations that have no rating and keeps the ratings (``rate_ties``: those in a near tie, run by ``scripts/rate_structure.py``), after which ESOI's selection settles the tie by itself. A rating that cannot run (no brief,
no model, an unreadable reply, an esoi without the measure) is reported and never stops the write."""
import json
from dataclasses import asdict, replace
from typing import Any, Callable, Dict, List, Sequence, Tuple

from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

CHEAPEST_TIER = "cheap"


def mended_value(reply: str) -> str:
    try:
        value = str(json.loads(reply[reply.find("{"):reply.rfind("}") + 1])["value"]).strip()
    except (ValueError, KeyError, TypeError):
        return ""
    return "" if "—" in value else value


def check_write(brief: Any, value: str, ask: Callable[[str], str]) -> Tuple[str, Any, Any, Dict[str, Any]]:
    """``(value to write, Fit or None, the brief it was judged from, report)``. ``brief.change`` contains ``value``. ``report["passed"]`` is False only when the
    write is refused, also after mending; None when nothing was rated."""
    try:
        from esoi.optimization.provide_measuring_solutions.measuring.structure_fit import interface as measure
    except ImportError:
        return value, None, brief, {"rated": False, "passed": None, "why": "the installed esoi has no structure fit measure"}
    if brief.lacks():
        return value, None, brief, {"rated": False, "passed": None, "why": "the brief does not state: " + ", ".join(brief.lacks())}
    try:
        found = measure.rate(brief, ask)
    except Exception as error:      # a supporting check: a model that cannot answer never stops the write
        return value, None, brief, {"rated": False, "passed": None, "why": f"not rated: {error}"}
    if found.passed:
        return value, found, brief, {"rated": True, "passed": True, "why": "", "mended": False}
    refusal = "; ".join(f"{a.area} ({a.meaning}): {a.reason}" for a in found.answers)
    try:
        mended = mended_value(ask(brief_text("structure_mend", {"why": refusal, "brief": measure.stated(brief), "value": value})))
        again_brief = replace(brief, change=brief.change.replace(value, mended), exists=brief.exists.replace(value, mended))      # also the words that were searched for
        again = measure.rate(again_brief, ask) if mended else None
    except Exception:
        again = None
    if again is None or not again.passed:
        return value, found, brief, {"rated": True, "passed": False, "why": found.why, "refusal": refusal, "mended": False}
    return mended, again, again_brief, {"rated": True, "passed": True, "why": "", "refusal": refusal, "mended": True}


def keep(config: Any, implementation_id: str, found: Any, brief: Any) -> None:
    """The rating kept as ``esoi structure-fit`` keeps it: it counts while the implementation's specification is unchanged."""
    from esoi.optimization.leaderboard import tier_one
    tier_one.record_structure(config, implementation_id, [(a.level, a.reason) for a in found.answers], asdict(brief), "ai")


def rate_missing(config: Any, implementation_ids: Sequence[str], ask: Callable[[str], str]) -> Dict[str, str]:
    """Rate and keep each of the contenders of a near tie that has no current rating: ``{implementation id: "rated" | "already rated" | why not}``."""
    from esoi.optimization.leaderboard import tier_one
    from esoi.optimization.provide_measuring_solutions.measuring.structure_fit import interface as measure, rate_implementation
    from esoi.structure.intent_registry import registry
    loaded, out = registry.load(config), {}
    for implementation_id in implementation_ids:
        if tier_one.structure_rating(config, implementation_id, loaded) is not None:
            out[implementation_id] = "already rated"
            continue
        try:
            brief = rate_implementation.brief_for(config, loaded, implementation_id)
            keep(config, implementation_id, measure.rate(brief, ask), brief)
            out[implementation_id] = "rated"
        except Exception as error:
            out[implementation_id] = str(error)
    return out


def rate_ties(config: Any, ask: Callable[[str], str]) -> Dict[str, str]:
    """Rate every contender of every metric's near tie that lacks a rating (``rate_missing``): the next selection then settles those ties by structure fit."""
    return rate_missing(config, unrated_ties(config), ask)


def unrated_ties(config: Any) -> List[str]:
    """The implementations whose rating could settle a near tie of some metric, as ESOI's own decision names them."""
    from esoi.optimization.leaderboard import arm_selection, cascade_stages, results_log, stage_standings, switching_policy
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry.tables import ids
    loaded, history, found = registry.load(config), results_log.all_results(config.results_path), []
    for metric in loaded.metrics:
        stages, errors = cascade_stages.load_stages(config, metric)
        owners = ids(metric.get("solution_ids", ""))
        owner = next((row for row in loaded.solutions if row.get("solution_id") in owners), None)
        component = registry.first_arm(config, metric.get("command", ""))[0]
        if errors or not stages or not history.get(component):
            continue
        incumbent = arm_selection.selected_arm(config, owner, component, loaded)[1] if owner else ""
        decision = stage_standings.decision_for(config, component, stages, history[component], lambda row, of=component: stale_reason(config, of, row, False), None, incumbent,
                                                sufficient=switching_policy.sufficient_tier_for(config, owners))[1]
        found += decision.unrated
    return list(dict.fromkeys(found))
