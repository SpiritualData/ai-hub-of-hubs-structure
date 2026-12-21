"""Simulated People arm: lays a population's stated differences out as a grid and gives each person a cell of their own.

``spread`` is the deterministic part: no model call, no network. It lays the differences out as a grid (a cell is one value per
dimension) and hands each of ``count`` people a cell so that every value of every dimension appears as evenly as a cyclic,
seed-permuted rotation of that dimension's own values can make it, and no two people share a cell while an unused one remains.
When ``count`` exceeds the number of distinct cells, cells repeat, as evenly as the same rotation makes them, and the person id
still differs. ``coverage`` checks a cast against the differences it was asked to spread over: which values of each dimension it
reached and the gap between the most and least used.

``AttributeGridCast`` does the model part. ``cast`` lays out the cells with ``spread``, then writes each person in parallel (one
call per person through Model Plumbing, tier ``balanced``, on the hub's own ``ScopedThreadPoolExecutor`` so each call's usage is
billed to the request that asked for the cast) from the role, the population's description, that person's own cell and up to
three of the caller's real examples, rotated by the person's index so the whole cast does not see the same ones. A reply code
cannot read as the four written fields is retried once; still unreadable, that person comes back with ``unwritten`` and the
reason, and code never invents the text itself. ``answer`` is one call per person, asking the model to act as that person, not
as an assistant, and marks the result simulated. Standard library plus the hub and ``esoi``."""
from __future__ import annotations

import json
import re
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from esoi import Lazy, implementation

from hubofhubs.world.model_plumbing.interface import ModelPlumbing
from hubofhubs.world.model_plumbing.scope import ScopedThreadPoolExecutor

TIER = "balanced"
MAX_WORKERS = 6
MAX_EXAMPLES = 3
REQUIRED_FIELDS = ("name", "background", "intent", "deciding")
#: The first letter each person of a cast is given for their name, in order, so names differ with no second call.
INITIALS = "AMTBNRCJSDLEKGHPFVIOWYZ"
FENCE = re.compile(r"^```(?:json)?\s*|\s*```$")
PERSON_PROMPT = """You are inventing one fictional character for a simulated measurement. This person is not real and must never claim to be.
Role: {role}
Population: {description}
This person's own traits, every one of which must hold and show through consistently: {traits}
{examples}
Write this person so they differ from a generic persona for the role: give them an invented first name only (plainly fictional,
beginning with the letter {initial}, so that no two people of one cast share a name), a
background of two or three sentences, their intent here, and the way they decide. Use no em dashes anywhere in your reply.
Reply with strict JSON only, no markdown fence, in this shape:
{{"name": "<invented first name>", "background": "<two or three sentences>", "intent": "<what this person wants here>", "deciding": "<how this person decides>"}}"""
ANSWER_PROMPT = """Act and answer as this person, not as an assistant. You are {name}, a {role}.
Background: {background}
Intent: {intent}
How you decide: {deciding}
Traits: {traits}

Task: {task}
{context}
Answer in character, in your own voice, as this person would. Use no em dashes."""


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(text or "").strip().lower()).strip("-") or "person"


def parse_json(text: Any) -> Dict[str, Any]:
    raw = FENCE.sub("", str(text or "").strip())
    start, end = raw.find("{"), raw.rfind("}")
    try:
        found = json.loads(raw[start:end + 1]) if start >= 0 and end > start else {}
    except ValueError:
        return {}
    return found if isinstance(found, dict) else {}


def rotated(examples: Sequence[Any], index: int, limit: int = MAX_EXAMPLES) -> List[Any]:
    """Up to ``limit`` of ``examples``, starting at ``index`` and wrapping, so a cast does not all see the same ones."""
    items = list(examples or [])
    if not items:
        return []
    return [items[(index + k) % len(items)] for k in range(min(limit, len(items)))]


def spread(differences: Mapping[str, Sequence[Any]], count: int, seed: int = 0) -> List[Dict[str, str]]:
    """``count`` cells over ``differences`` (``{dimension: [values...]}``): a seed-stable, balanced, non-random assignment.

    Each dimension's own values are rotated in a seed-permuted cyclic order (``order_d[i % k_d]``), which by construction gives
    that dimension at most a one-apart spread across any number of people. The full grid (the cartesian product of every
    dimension's values) is walked once this way to build a list of its distinct cells; where the rotation would repeat a cell
    before the grid is exhausted, the next unused cell of the grid (scanned from that point) is used instead, so no two of the
    first ``total cells`` people ever share one. People beyond the grid's size cycle through that same list, so cells repeat as
    evenly as the list itself does and the person's position (hence id) still differs. An empty ``differences`` gives everyone
    the same, empty cell."""
    dims = [(str(name), [str(v) for v in values]) for name, values in (differences or {}).items() if values]
    count = max(int(count or 0), 0)
    if not dims:
        return [{} for _ in range(count)]
    import itertools
    import random
    orders: Dict[str, List[str]] = {}
    for name, values in dims:
        order = list(values)
        random.Random(f"{seed}:{name}").shuffle(order)
        orders[name] = order
    total = 1
    for _, values in dims:
        total *= len(values)
    grid = list(itertools.product(*(orders[name] for name, _ in dims)))
    used: set = set()
    sequence: List[Dict[str, str]] = []
    for i in range(total):
        candidate = tuple(orders[name][i % len(orders[name])] for name, _ in dims)
        if candidate in used:
            candidate = next(c for c in grid[i:] + grid[:i] if c not in used)
        used.add(candidate)
        sequence.append({name: value for (name, _), value in zip(dims, candidate)})
    return [sequence[i % total] for i in range(count)]


def coverage(cells: Sequence[Mapping[str, str]], differences: Mapping[str, Sequence[Any]]) -> Dict[str, Dict[str, Any]]:
    """Per dimension of ``differences``: the stated values the cast ``cells`` reached, the ones it missed, and the gap (max minus
    min) between the most and least used value, so the arm's own spread can be checked with no model call."""
    out: Dict[str, Dict[str, Any]] = {}
    for name, values in (differences or {}).items():
        counts = {str(v): 0 for v in values}
        for cell in cells:
            value = str(cell.get(str(name), ""))
            if value in counts:
                counts[value] += 1
        covered = sorted(v for v, c in counts.items() if c > 0)
        missing = sorted(v for v, c in counts.items() if c == 0)
        spread_gap = (max(counts.values()) - min(counts.values())) if counts else 0
        out[str(name)] = {"covered": covered, "missing": missing, "counts": counts, "spread": spread_gap}
    return out


def valid_fields(data: Any) -> bool:
    return isinstance(data, dict) and all(isinstance(data.get(key), str) and data.get(key).strip() for key in REQUIRED_FIELDS)


def traits_line(cell: Mapping[str, str]) -> str:
    return ", ".join(f"{name}: {value}" for name, value in cell.items()) or "none stated"


def examples_block(examples: Sequence[Any]) -> str:
    if not examples:
        return ""
    return "Real examples to draw on, for tone only, never to copy word for word:\n" + "\n".join(f"- {example}" for example in examples)


@implementation("simulate-people-for-measurement", "attribute_grid_cast")
class AttributeGridCast:
    """Casts a grid-spread set of people and writes each with one model call in parallel; answers as a cast person with one call. See the module text."""
    REQUIRES = ()      # the model comes through Model Plumbing
    PAID = True

    def __init__(self, plumbing: Lazy[ModelPlumbing], ask: Optional[Callable[[str], str]] = None, max_workers: int = MAX_WORKERS):
        self.plumbing, self._ask, self.max_workers = plumbing, ask, max(int(max_workers or 1), 1)

    def model_ask(self, prompt: str) -> Optional[str]:
        caller = self._ask if self._ask is not None else (lambda p: self.plumbing.ask(p, TIER))
        try:
            return caller(prompt)
        except Exception as error:   # noqa: BLE001 -- an unreadable or failed reply is handled by the caller, never raised
            return "ERROR " + type(error).__name__

    def write_person(self, role: str, description: str, cell: Mapping[str, str], examples: Sequence[Any], index: int) -> Dict[str, Any]:
        prompt = PERSON_PROMPT.format(role=role, description=description or "no description given", traits=traits_line(cell),
                                       examples=examples_block(rotated(examples, index)), initial=INITIALS[index % len(INITIALS)])
        for _attempt in range(2):
            data = parse_json(self.model_ask(prompt))
            if valid_fields(data):
                return {key: data[key].strip() for key in REQUIRED_FIELDS}
        return {"name": "", "background": "", "intent": "", "deciding": "", "unwritten": "the reply could not be read as the person's fields, after one retry"}

    def cast(self, role: str, population: Mapping[str, Any], count: int = 1, examples: Sequence[Mapping[str, Any]] = (), seed: int = 0) -> Sequence[Dict[str, Any]]:
        population = population or {}
        differences = dict(population.get("differences") or {})
        description = str(population.get("description") or "")
        cells = spread(differences, count, seed)
        if not cells:
            return []
        with ScopedThreadPoolExecutor(max_workers=min(self.max_workers, len(cells))) as pool:
            written = [future.result() for future in [pool.submit(self.write_person, role, description, cell, examples, i) for i, cell in enumerate(cells)]]
        people: List[Dict[str, Any]] = []
        for i, (cell, fields) in enumerate(zip(cells, written)):
            person = {"representative": f"{slug(role)}-{seed}-{i}", "name": fields.get("name") or "", "character": True, "simulated": True,
                      "role": role, "traits": dict(cell), "background": fields.get("background") or "", "intent": fields.get("intent") or "",
                      "deciding": fields.get("deciding") or "", "preferences": {}, "feedback": []}
            if fields.get("unwritten"):
                person["unwritten"] = fields["unwritten"]
            people.append(person)
        return people

    def answer(self, person: Mapping[str, Any], task: str, context: str = "") -> Dict[str, Any]:
        person = person or {}
        prompt = ANSWER_PROMPT.format(name=person.get("name") or "this person", role=person.get("role") or "person",
                                       background=person.get("background") or "", intent=person.get("intent") or "",
                                       deciding=person.get("deciding") or "", traits=traits_line(dict(person.get("traits") or {})),
                                       task=task, context=(f"Context: {context}" if context else ""))
        reply = self.model_ask(prompt)
        return {"person": person.get("representative") or "", "simulated": True, "answer": str(reply or "").strip()}
