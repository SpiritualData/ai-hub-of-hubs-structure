"""Neural Pathways baseline arm: no learning, so no step is ever offered and the Mind plans every request from nothing."""
from typing import Any, Mapping, Sequence

from esoi import implementation


@implementation("offer-steps-that-similar-requests-needed", "no_pathway")
class NoPathway:
    """Always offers nothing. The measure of what learning from earlier requests adds is the difference between this arm and ``strengthened_paths``."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, history: Sequence[Mapping[str, Any]] = (), scope_tags: Sequence[str] = ()):
        self.history = list(history)

    def pathway(self, request: str, limit: int = 4) -> Sequence[Mapping[str, Any]]:
        return []
