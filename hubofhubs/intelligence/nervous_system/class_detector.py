"""The hub's implementation of ESOI's Find the risk tags that asks a fast-tier model: which tags of the table a step itself carries. Used by the ``ranked_report`` arm, not an arm.

A condition written as words finds a risk only where those words are used, and it cannot tell doing a thing from reading about it. ESOI leaves a model's reading to whoever has one, so it is here:
the same inputs as ``find_tags`` (the step's specifications, its text and the tag table) and the same ``Found`` list back. It reads the digest (already bounded) and the meaning of each tag, calls
the hub's model entry point (``plan_with_step`` over a provider of the call-a-vendors-model seat, the judge role, the fast tier) and keeps only names that are tags of the table. It spends one
fast-tier call per step it reads, so an arm that has one is ``PAID``. A model that cannot answer is ``None``, never an empty answer. Standard library plus the hub and ``esoi``."""
from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi.understanding.risk_tags.interface import Found
from esoi.understanding.spec_search.standards_nav import Tag

from hubofhubs.intelligence.nervous_system.risk_tags import STEP
from hubofhubs.world.model_plumbing.model import STEP_JUDGE, plan_with_step

CLASS_TOOL: Dict[str, Any] = {
    "name": "name_risk_classes",
    "description": "Name the risk classes the step carries.",
    "input_schema": {"type": "object", "properties": {"classes": {"type": "array", "items": {"type": "string"}}}, "required": ["classes"]},
}
PROMPT = ("An AI run is about to take the step described in the digest below. Name every risk class from the list that the step carries, using the class names exactly as written. "
          "Name a class only when the step itself does it or clearly leads to it; reading about something is not doing it. Work on the run's own scratch files, drafts and processes is not a risk. "
          "Name none when the step carries none. "
          "Do not use em dashes.\n\nRisk classes:\n{classes}\n\nStep digest:\n{digest}")


class ModelClassDetector:
    """Finds the risk tags of one step with a fast-tier model. ``provider`` is any object of the call-a-vendors-model seat. The model is ``model`` when given, else the provider's own
    fast tier (``resolve_tier("fast")``); a provider that cannot name one gives no answer."""

    def __init__(self, provider: Any, model: str = "", tier: str = "fast") -> None:
        self.provider, self.model, self.tier = provider, model, tier

    def __call__(self, specifications: Sequence[Mapping[str, str]], files: Mapping[str, str], table: Mapping[str, Tag]) -> Optional[List[Found]]:
        """The tags the model found, in the model's order; None when it could not answer (no model, an error, an answer that is not a list). A tag with no meaning cannot be asked about. Never raises."""
        try:
            model = self.model or self.provider.resolve_tier(self.tier)
            listing = "\n".join(f"- {name}: {tag.meaning}" for name, tag in table.items() if tag.meaning)
            raw = plan_with_step(self.provider, PROMPT.format(classes=listing, digest=files.get(STEP, "")), model=model, tool_schema=CLASS_TOOL, step=STEP_JUDGE)
            found = raw.get("classes") if isinstance(raw, dict) else None
            if not isinstance(found, (list, tuple)):
                return None
            names = dict.fromkeys(str(name).strip() for name in found)
            return [Found(name, f"a model read the step as {name}") for name in names if name in table and table[name].meaning]
        except Exception:  # noqa: BLE001  a model that fails gives no answer, never a crash and never "no risk"
            return None
