"""The hub's implementation of ESOI's Find the risk tags that asks a fast-tier model: which tags of the table a step itself carries. Used by the ``ranked_report`` arm, not an arm.

A condition written as words finds a risk only where those words are used, and it cannot tell doing a thing from reading about it. ESOI leaves a model's reading to whoever has one, so it is here:
the same inputs as ``find_tags`` (the step's specifications, its text and the tag table) and the same ``Found`` list back. It reads the digest (already bounded) and the meaning of each tag, asks
the hub's one model path (``send-model-calls-through-one-path``, so the vendor is whatever the hub assembled: on a plain install the Claude CLI login) at the fast tier, and keeps only names that are tags of the
table. It spends one fast-tier call per step it reads. A model that cannot answer is ``None``, never an empty answer. Standard library plus the hub and ``esoi``."""
import json
from typing import Any, List, Mapping, Optional, Sequence

from esoi.understanding.risk_tags.interface import Found
from esoi.understanding.spec_search.standards_nav import Tag

from hubofhubs.intelligence.nervous_system.risk_tags import STEP
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text


def named_classes(reply: str) -> Optional[List[str]]:
    """The class names of a reply that holds the JSON object asked for, else None (a reply that is not one is no answer, never "no risk")."""
    start, end = reply.find("{"), reply.rfind("}")
    try:
        found = json.loads(reply[start:end + 1])["classes"] if 0 <= start < end else None
    except (ValueError, KeyError, TypeError):
        return None
    return [str(name).strip() for name in found] if isinstance(found, list) else None


class ModelClassDetector:
    """Finds the risk tags of one step with a model of one tier. ``plumbing`` is any object of the one-model-path seat (``ask(prompt, tier)``)."""

    def __init__(self, plumbing: Any, tier: str = "fast") -> None:
        self.plumbing, self.tier = plumbing, tier

    def __call__(self, specifications: Sequence[Mapping[str, str]], files: Mapping[str, str], table: Mapping[str, Tag]) -> Optional[List[Found]]:
        """The tags the model found, in the model's order; None when it could not answer (no model, an error, a reply that is not the object asked for). A tag with no meaning cannot be asked about. Never raises."""
        try:
            listing = "\n".join(f"- {name}: {tag.meaning}" for name, tag in table.items() if tag.meaning)
            names = named_classes(self.plumbing.ask(brief_text("risk_classes_of_step", {"classes": listing, "digest": files.get(STEP, "")}), tier=self.tier))
            if names is None:
                return None
            return [Found(name, f"a model read the step as {name}") for name in dict.fromkeys(names) if name in table and table[name].meaning]
        except Exception:  # noqa: BLE001  a model that fails gives no answer, never a crash and never "no risk"
            return None
