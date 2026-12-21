"""Neural Pathways arm: the steps similar earlier requests took when they met their goal, laid down by repetition and faded by disuse."""
import json
from typing import Any, Dict, List, Mapping, Sequence, Set, Tuple

from esoi import implementation

from hubofhubs.intelligence.subconscious.intuition import similarity

#: Days after which an earlier request counts half as much (the same half-life Intuition's co-taken arm uses).
HALF_LIFE_DAYS = 14.0
#: The least similarity an earlier request needs with this one for its steps to count at all.
SIMILAR_REQUEST = 0.2
#: How much of a success's gain a failure takes away: a step taken in a run that did not meet its goal loses this share of what the same run would have added.
PENALTY_SHARE = 0.5
#: A step whose strength is below this is pruned and never offered (an unused path fades out, a path that failed more than it served is dropped).
FLOOR = 0.25
#: A path is laid down by repetition: a step is offered only when at least this many distinct similar earlier requests that met their goal took it, so one exploratory read is never replayed.
MIN_SUPPORT = 2
#: The step kinds, in the order they rank at equal strength: a read is safe to run ahead of the plan, a tool call is only shown.
KINDS = ("read", "tool")

Key = Tuple[str, str, str]


def canonical(args: Any) -> str:
    """A step's arguments as canonical JSON, so the same arguments written in a different key order are one step."""
    return json.dumps(args, sort_keys=True, separators=(",", ":"), default=str)


def in_scope(entry: Mapping[str, Any], scope_tags: Sequence[str]) -> bool:
    """False only when both the entry and the turn carry scope tags and none is shared: a step learned in one project's conversation is not served in another's."""
    tags = {str(tag) for tag in entry.get("scope_tags", ())}
    return not tags or not scope_tags or bool(tags & {str(tag) for tag in scope_tags})


@implementation("offer-steps-that-similar-requests-needed", "strengthened_paths")
class StrengthenedPaths:
    """``history`` is a list of mappings the consumer builds from its own record of earlier requests: ``request`` (text), ``steps`` (each ``kind``, ``name``,
    ``args``), ``met`` (whether the answer met its goal), ``age_days`` (how long ago, default 0) and optionally ``scope_tags``. ``scope_tags`` is the tag list of
    this turn. For each earlier request whose wording is similar enough, each of its steps gains ``similarity * 0.5 ** (age_days / half-life)`` when the
    request met its goal and loses a share of that when it did not; identical steps are merged, steps below the floor are pruned, and a step is offered only
    when at least ``MIN_SUPPORT`` distinct similar requests that met their goal took it. No model call, no environment read, nothing written, nothing run."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, history: Sequence[Mapping[str, Any]] = (), scope_tags: Sequence[str] = ()):
        self.history = list(history)
        self.scope_tags = [str(tag) for tag in scope_tags]

    #: The least closeness an earlier request needs with this one for its steps to count (a subclass that measures closeness another way sets its own).
    similar = SIMILAR_REQUEST

    def closeness(self, request: str, usable: Sequence[Tuple[int, Mapping[str, Any]]]) -> Dict[str, float]:
        """How close each usable earlier request is to this one, keyed by its position in the history; here by shared wording."""
        return similarity.closeness(request, {str(n): str(h.get("request", "")) for n, h in usable}) if usable else {}

    def pathway(self, request: str, limit: int = 4) -> Sequence[Mapping[str, Any]]:
        return self.learned(request)[:max(limit, 0)]

    def learned(self, request: str) -> List[Dict[str, Any]]:
        """Every step the history lays down for this request, best first, before any limit."""
        usable = [(n, h) for n, h in enumerate(self.history) if in_scope(h, self.scope_tags)]
        near = self.closeness(request, usable)
        strength: Dict[Key, float] = {}
        shown: Dict[Key, Mapping[str, Any]] = {}
        supporters: Dict[Key, Set[int]] = {}
        for n, h in usable:
            sim = near.get(str(n), 0.0)
            if sim < self.similar:
                continue
            gain = sim * 0.5 ** (max(float(h.get("age_days", 0.0)), 0.0) / HALF_LIFE_DAYS)
            met = bool(h.get("met"))
            for step in h.get("steps", ()):
                kind = str(step.get("kind", ""))
                if kind not in KINDS:
                    continue
                key = (kind, str(step.get("name", "")), canonical(step.get("args", {})))
                shown.setdefault(key, step)
                supporters.setdefault(key, set())
                if met:
                    supporters[key].add(n)
                    strength[key] = strength.get(key, 0.0) + gain
                else:
                    strength[key] = strength.get(key, 0.0) - PENALTY_SHARE * gain
        offered: List[Tuple[Key, float]] = [(key, value) for key, value in strength.items() if value >= FLOOR and len(supporters[key]) >= MIN_SUPPORT]
        offered.sort(key=lambda pair: (-round(pair[1], 4), KINDS.index(pair[0][0]), pair[0][1], pair[0][2]))
        return [{"kind": key[0], "name": key[1], "args": shown[key].get("args", {}), "strength": round(value, 4), "seen": len(supporters[key]),
                 "why": f"taken by {len(supporters[key])} similar earlier requests that met their goal"} for key, value in offered]
