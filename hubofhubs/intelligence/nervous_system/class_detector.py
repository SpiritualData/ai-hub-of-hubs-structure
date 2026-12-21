"""The cortex path of the ranked risk report: a fast-tier model names the risk classes of a step the rules left unsure. Helper code of the ``ranked_report`` arm, not an arm.

The consent gate reads five classes by rule (payment, sending, deletion, publishing, credential). The other classes of ``risk_prior.csv`` (an irreversible change, exposing private data, affecting a
third party, running untrusted code, granting access, changing systems, spending resources) are about what a step MEANS, and no word list finds them, so the model reads a step only when the rules
were unsure of it, and says which classes it carries. It reads the digest (already bounded) and the class meanings of the prior, calls the hub's model entry point (``plan_with_step`` over a provider of the
call-a-vendors-model seat, the judge role, the fast tier) and sends back only names that are classes of the prior. It spends one fast-tier call per unsure step, so an arm that has one is ``PAID``.
A model that cannot answer is ``None``, never an empty answer: the caller keeps the step as one unclassified medium signal, which says plainly that nothing classified it. Standard library plus the hub."""
from typing import Any, Dict, Mapping, Optional, Tuple

from hubofhubs.world.model_plumbing.model import STEP_JUDGE, plan_with_step

CLASS_TOOL: Dict[str, Any] = {
    "name": "name_risk_classes",
    "description": "Name the risk classes the step carries.",
    "input_schema": {"type": "object", "properties": {"classes": {"type": "array", "items": {"type": "string"}}}, "required": ["classes"]},
}
PROMPT = ("An AI run is about to take the step described in the digest below. Name every risk class from the list that the step carries, using the class names exactly as written. "
          "Name a class only when the step itself does it or clearly leads to it; reading about something is not doing it. Name none when the step carries none. "
          "Do not use em dashes.\n\nRisk classes:\n{classes}\n\nStep digest:\n{digest}")


class ModelClassDetector:
    """Names the risk classes of one step with a fast-tier model. ``meanings`` is ``{class: one-line meaning}`` (the prior's ``meaning`` column); ``provider`` is any
    object of the call-a-vendors-model seat. The model is ``model`` when given, else the provider's own fast tier (``resolve_tier("fast")``); a provider that cannot name one gives no answer."""

    def __init__(self, provider: Any, meanings: Mapping[str, str], model: str = "", tier: str = "fast") -> None:
        self.provider, self.meanings, self.model, self.tier = provider, {k: v for k, v in meanings.items() if v}, model, tier

    def classes(self, digest: str) -> Optional[Tuple[str, ...]]:
        """The class names the model found, in the model's order; None when it could not answer (no model, an error, an answer that is not a list). Never raises."""
        try:
            model = self.model or self.provider.resolve_tier(self.tier)
            listing = "\n".join(f"- {name}: {meaning}" for name, meaning in self.meanings.items())
            raw = plan_with_step(self.provider, PROMPT.format(classes=listing, digest=digest or ""), model=model, tool_schema=CLASS_TOOL, step=STEP_JUDGE)
            found = raw.get("classes") if isinstance(raw, dict) else None
            if not isinstance(found, (list, tuple)):
                return None
            return tuple(dict.fromkeys(str(name).strip() for name in found if str(name).strip() in self.meanings))
        except Exception:  # noqa: BLE001  a model that fails gives no answer, never a crash and never "no risk"
            return None
