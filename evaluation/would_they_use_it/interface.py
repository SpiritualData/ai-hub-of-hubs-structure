"""Would people who doubt it use AHOHS for a case of their own, after they and their AI have looked for reasons not to? Every implementation is ONE function with this signature:

    looked(kind: str, args: dict) -> dict

``args`` is one perspective: who looks at the repository (``who``), the ``case`` they have, their ``usual_way``, their ``doubt`` and how they would test it (``tests``). The answer holds the levels that
reviewer gave (``ratings``, the statements of ``how_to_review.md``), the ``decision``, the ``feedback`` in one sentence and how many issues would stop them.

Reviewing takes a model and a copy of the repository, so it is done apart, by ``review_with_subagents.js`` (one agent for each perspective, each with a copy of its own) or by people, and
``keep_reviews.py`` keeps what they said in ``reviews.json``. An implementation module in ``impls/`` reads what was said, so a run calls no model and gives the same number to anyone. A perspective
nobody has asked yet is an error, never a zero.

A run is one result file of the review script on one version. The thirty count only from one run on one version, and each of the later seventy counts only when it looked at that same version.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Callable, Dict

HERE = Path(__file__).resolve().parent
NAMES = ("purpose", "understood", "works", "changeable", "honest", "worth_it")
WEIGHTS = {name: 0.5 if name == "purpose" else 0.1 for name in NAMES}    # half for the purpose, half shared by what else it takes
LEVELS = (0, 0.25, 0.5, 0.75, 1)
FIRST = 30
WAYS = ("ahohs", "usual_way")


class NotAsked(LookupError):
    """Nobody has looked from this perspective yet, or not at the version that counts."""


def number(identifier: str) -> int:
    return int(identifier[2:])


def digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode("utf-8")).hexdigest()[:12]


def reviews() -> Dict[str, Dict[str, Any]]:
    path = HERE / "reviews.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def value(ratings: Dict[str, float]) -> float:
    """The likelihood that this person would use it and be better off, 0 to 1."""
    return round(sum(weight * ratings[name] for name, weight in WEIGHTS.items()), 4)


def incomplete(review: Dict[str, Any]) -> str:
    """What a review lacks to count, or an empty string."""
    for way in WAYS:
        rated = review.get(way) or {}
        if any(rated.get(name) not in LEVELS for name in NAMES):
            return f"the rating of {way} is not all six statements at a level"
    missing = [key for key in ("decision", "feedback") if not review.get(key)] + ([] if isinstance(review.get("issues"), list) else ["issues"])
    return f"it has no {', '.join(missing)}" if missing else ""


def one_run() -> Dict[str, Any]:
    """Whether the run in hand is whole and on one version: the one skeptic alone, or all thirty, every review complete."""
    first = {i: one for i, one in reviews().items() if number(i) <= FIRST}
    broken = [f"{i}: {incomplete(one)}" for i, one in sorted(first.items()) if incomplete(one)]
    if len(first) not in (1, FIRST):
        broken.append(f"{len(first)} of the thirty are here; a whole run is the one skeptic or all thirty")
    if len({(one.get("run"), one.get("version")) for one in first.values()}) > 1:
        broken.append("the reviews come from more than one run or version")
    return {"broken": broken}


def reader(way: str) -> Callable[[str, Dict[str, Any]], Dict[str, Any]]:
    """What the reviewers said of one way of working: ``ahohs`` or ``usual_way``."""
    said = reviews()
    held = {digest(one["perspective"]): (identifier, one) for identifier, one in said.items()}
    counted = {one["version"] for identifier, one in said.items() if number(identifier) <= FIRST}

    def looked(kind: str, args: Dict[str, Any]) -> Dict[str, Any]:
        if kind == "whole":
            return one_run()
        identifier, found = held.get(digest(args), ("", None))
        if found is None:
            raise NotAsked(f"{args['who']}: not asked yet, or the perspective was changed since; see review_with_subagents.js")
        if number(identifier) > FIRST and counted and found["version"] not in counted:
            raise NotAsked(f"{args['who']}: looked at another version than the thirty")
        mine = way == "ahohs"
        return {"ratings": found[way], "decision": found["decision"] if mine else "", "feedback": found["feedback"] if mine else "", "stops": sum(one["severity"] == "stops me" for one in found["issues"]) if mine else 0}
    return looked
