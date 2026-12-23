"""The Model Plumbing arm built on the Vendor Model Caller and the Model Tier Chooser: ``ask(prompt, tier)`` asks whichever vendor the hub
assembled, with the model the tier chooser measured best for the tier. A consumer that wants a one-question model needs no object of its own.
Standard library only."""
import base64
from pathlib import Path
from typing import Any, Dict, Mapping, MutableMapping, Optional, Sequence

from esoi import implementation
from esoi import Lazy

from hubofhubs.world.model_plumbing.vendor_model_caller.interface import ModelCalling
from hubofhubs.world.model_plumbing.model_tier_chooser.interface import TierSelection
from hubofhubs.world.model_plumbing.model_tier_chooser.model_registry import is_vision_capable

MEDIA_TYPES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".gif": "image/gif"}


def picture_block(path: str) -> Dict[str, Any]:
    """An image file as the content block every vendor caller reads."""
    media = MEDIA_TYPES.get(Path(path).suffix.lower())
    if media is None:
        raise ValueError(f"{path} is not a picture a model can be shown ({', '.join(sorted(MEDIA_TYPES))})")
    return {"type": "image", "source": {"type": "base64", "media_type": media, "data": base64.b64encode(Path(path).read_bytes()).decode("ascii")}}


class BudgetSpent(RuntimeError):
    """The goal record's budget has no model calls left."""


@implementation("send-model-calls-through-one-path", "model_plumbing")
class ViaVendor:
    """Asks a model one question. ``tiers`` maps a tier name to a model id; a tier it does not list is looked up in the tier chooser's
    measured picks, and a name the chooser does not list is used as the model id itself. An empty tier uses ``default_tier``. ``system`` is an
    optional system prompt sent with every question. The chooser is built on first use, so a prompt that names a model never asks for it."""
    REQUIRES = ()     # asks the call-a-vendors-model seat; nothing of its own

    def __init__(self, vendor: ModelCalling, chooser: Lazy[TierSelection], tiers: Optional[Mapping[str, str]] = None, default_tier: str = "",
                 system: Optional[str] = None):
        self.vendor = vendor
        self.chooser = chooser
        self.tiers = dict(tiers or {})
        self.default_tier = default_tier
        self.system = system

    def ask(self, prompt: str, tier: str = "", budget: Optional[MutableMapping[str, Any]] = None, pictures: Sequence[str] = ()) -> str:
        if budget is not None and budget.get("model_calls") is not None:     # the goal record's budget, enforced here: one call spends one
            if budget["model_calls"] <= 0:
                raise BudgetSpent("the budget for model calls on this goal is spent")
            budget["model_calls"] -= 1
        name = tier or self.default_tier
        if not name:
            raise ValueError("ask needs a tier or a model id: pass tier=... or build the arm with default_tier")
        chosen = None if name in self.tiers else (self.chooser.choose().get(name) or {}).get("arm")
        model = self.tiers.get(name) or (chosen[1] if chosen else name)
        if pictures and not is_vision_capable(model):
            raise ValueError(f"{model} cannot be shown pictures; name a model that can see")
        content = [{"type": "text", "text": prompt}] + [picture_block(p) for p in pictures] if pictures else prompt
        return self.vendor.answer([{"role": "user", "content": content}], model=model, system=self.system)
