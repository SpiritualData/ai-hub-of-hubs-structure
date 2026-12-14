"""Structure Callers: plain adapters that hand the ESOI library (``../evolvable-structure``) this hub's own model access and raters, so
the library itself never imports this package. Each adapter matches one seam's exact call shape, found by reading that seam (never
edited): ``esoi.understanding.esoi_for_ai.command_provider``, ``esoi.structure.structure_quality.expert_review`` and ``interface.py``,
``esoi.understanding.solution_relevance.relevance``, ``esoi.understanding.spec_search.spec_search``, and
``esoi.understanding.specification_writing.interface``. ``esoi`` itself is imported lazily, inside the functions that need it, so importing
this module reaches no esoi code and nothing here is a dependency of the library. Standard library plus the hub; esoi only inside a function."""
from __future__ import annotations

import json
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

PlumbingOrAsk = Any   # a ModelPlumbing (``.ask(prompt, tier) -> str``), or a plain ``ask(prompt) -> str`` callable


def send(plumbing_or_ask: PlumbingOrAsk, tier: str, prompt: str) -> str:
    """One call through whichever was given: a ``ModelPlumbing``-shaped object (``.ask(prompt, tier)``), or a plain callable (``ask(prompt)``)."""
    if hasattr(plumbing_or_ask, "ask"):
        return str(plumbing_or_ask.ask(prompt, tier) or "")
    return str(plumbing_or_ask(prompt) or "")


def ask_callable(plumbing_or_ask: PlumbingOrAsk, tier: str = "balanced") -> Callable[[str], str]:
    """``Callable[[str], str]``: the shape ``esoi.structure.structure_quality.expert_review.review``'s ``provider``, its own
    ``ExpertScopingReview(ask=...)``, and ``esoi.understanding.solution_relevance.relevance.model_arm``'s ``answer`` all take."""
    def ask(prompt: str) -> str:
        return send(plumbing_or_ask, tier, prompt)
    return ask


class ModelProvider:
    """The ``answer(messages, model=None, system=None) -> str`` shape of ``esoi.understanding.esoi_for_ai.command_provider.CommandProvider``,
    which ``esoi_behaviour_judge.behaviour_judge.build_judge(provider, model)`` calls: the system text and the conversation's user turns
    joined into one prompt and sent on. ``model`` is never chosen here; the tier this provider was built with picks the model."""

    def __init__(self, plumbing_or_ask: PlumbingOrAsk, tier: str = "balanced"):
        self.plumbing_or_ask, self.tier = plumbing_or_ask, tier

    def answer(self, messages: Sequence[Mapping[str, str]], model: Optional[str] = None, system: Optional[str] = None) -> str:
        user = "\n\n".join(str(m.get("content") or "") for m in messages if isinstance(m, Mapping) and m.get("role") == "user")
        prompt = (f"{system}\n\n---\n\n" if system else "") + user
        return send(self.plumbing_or_ask, self.tier, prompt)


def model_provider(plumbing_or_ask: PlumbingOrAsk, tier: str = "balanced") -> ModelProvider:
    """A ``CommandProvider``-shaped object (``.answer(messages, model=None, system=None)``) over Model Plumbing or a plain ask function."""
    return ModelProvider(plumbing_or_ask, tier)


def search_judge(plumbing_or_ask: PlumbingOrAsk, tier: str = "fast") -> Callable[[str, List[str], int], str]:
    """``esoi.understanding.spec_search.spec_search.search``'s ``Judge``: given the task, one line per candidate and the limit, builds a prompt
    naming the task, one line per candidate and the limit, and returns the model's reply as text holding ``{"ids": [...]}``, the shape
    ``parse_ids`` there reads. Never parsed here: the library parses its own judge's reply."""
    def judge(task: str, lines: Sequence[str], limit: int) -> str:
        numbered = "\n".join(f"{n}. {line}" for n, line in enumerate(lines, 1))
        prompt = (f"Task: {task}\n\nCandidates:\n{numbered}\n\nName at most {limit} of these candidates that best answer the task, best first, "
                  "each by the exact id its line gives, never a number or a new id. Use no em dashes. Reply with JSON only: "
                  '{"ids": ["<id>", "..."]}.')
        return send(plumbing_or_ask, tier, prompt)
    return judge


def scale_mapping(scale: Any, areas: Sequence[str]) -> Dict[str, Any]:
    """``scale`` (an ``esoi.optimization.leaderboard.rating_scale.Scale``) read into the plain mapping ``ResponseJudging.rate`` takes: every
    level's value, phrase and meaning, the pass level, and, for an area whose own meaning differs from the base, that override. The scale's
    words are read through its own methods, never copied here."""
    levels = [{"value": value, "name": scale.phrase(value) or "", "meaning": meaning} for value, meaning in scale.levels]
    out: Dict[str, Any] = {"levels": levels}
    if scale.pass_level is not None:
        out["pass"] = scale.pass_level
    area_overrides: Dict[str, Dict[float, str]] = {}
    for area in dict.fromkeys(a for a in areas if a and a in scale.areas):
        own = {value: scale.meaning(value, area) for value, base in scale.levels if scale.meaning(value, area) != base}
        if own:
            area_overrides[area] = own
    if area_overrides:
        out["areas"] = area_overrides
    return out


def rate_specification(config: Any, spec_id: str, rater: Any, representative: Mapping[str, Any], by: str, owner_words: str = "") -> Optional[Mapping[str, Any]]:
    """Rates one specification on the library's own ``specification-quality`` scale: the library's own brief as the context a rater may read, the
    library's own questions and scale (``esoi.optimization.leaderboard.tier_one`` and ``rating_scale``; never copied into this repo), a blind
    rating with ``representative`` as whose perspective the rater takes, then recorded through the library's own ``rate`` as a rater's blind
    judgement (``judge="ai", role="rater", by=by, blind=True``). Returns the stored row, or ``None`` with nothing recorded when the rater's
    result could not be read."""
    from esoi.optimization.leaderboard import tier_one
    from esoi.structure.intent_registry import registry as registry_module
    from esoi.understanding.specification_writing.interface import METRIC_ID
    from esoi.understanding.specification_writing.interface import brief as spec_brief
    from esoi.understanding.specification_writing.interface import rate as spec_rate

    loaded = registry_module.load(config)
    metric = tier_one.metric_row(loaded, METRIC_ID)
    scale = tier_one.scale_of(config, metric)
    asked = tier_one.asked_for(config, loaded, metric)
    areas = [scale.area_at(index, len(asked)) or question_id for index, (question_id, _, _) in enumerate(asked)]
    questions = [{"area": area, "question": question, "weight": weight} for area, (_, question, weight) in zip(areas, asked)]
    _, rated = tier_one.any_spec(config, loaded, spec_id)
    work = json.dumps({k: v for k, v in (rated or {}).items() if v}, ensure_ascii=False, sort_keys=True)
    context = spec_brief(config, spec_id, owner_words=owner_words)
    result = rater.rate(work, questions, scale_mapping(scale, areas), context=context, perspective=representative, blind=True)
    if not result.get("ratings") or "unreadable" in result:
        return None
    by_area = {row["area"]: row for row in result["ratings"]}
    if any(area not in by_area for area in areas):
        return None
    given = [(by_area[area]["level"], by_area[area]["reason"]) for area in areas]
    return spec_rate(config, spec_id, given, judge="ai", role="rater", by=by, blind=True)
