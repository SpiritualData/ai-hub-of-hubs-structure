"""What ``esoi answer --json`` says is held and open, as typed values that a reply can be read against."""
import re
from dataclasses import dataclass
from typing import Any, Dict, FrozenSet, Mapping, Sequence, Tuple

from hubofhubs.consciousness.asks_and_answers.quoting import words_of

Key = Tuple[str, str]
INTENT_FIELDS = ("name", "vision_statement")


def is_field(field: Mapping[str, Any], entity: str, key: str) -> bool:
    """Whether an item's exact field is this one, under the name ESOI gives it."""
    from esoi.structure.library_adoption.exact_fields import exact
    place = exact(entity, key)
    return (field.get("type"), field.get("field")) == (place["type"], place["field"])


def key_of(item: Mapping[str, Any], lines: Sequence[str]) -> Key:
    """``(id, field)`` of an item as ``esoi answer`` names it: a line and its value, operator, way or sign, or a sentence and its field."""
    field, line = item["field"], item.get("applied_as") or ""
    name = field["field"].lower().replace(" ", "_")
    if line in lines:
        if is_field(field, "solution", "parameters"):
            return line, field.get("part") or ""
        if is_field(field, "implementation", "name") or is_field(field, "implementation", "description"):
            return line, f"way {str(field.get('id') or '').partition(':')[2]}"
        special = ((("solution", "application_answer"), ""), (("solution", "measures_of_success"), "works when"), (("metric", "purpose"), "works when"))
        return line, next((said for place, said in special if is_field(field, *place)), name)
    return str(field.get("id") or ""), name


@dataclass(frozen=True)
class State:
    """One intent as it stands, indexed by everything a reply may name it by."""
    data: Mapping[str, Any]
    intent: str
    understood: Tuple[Mapping[str, Any], ...]
    open: Tuple[Mapping[str, Any], ...]
    lines: Mapping[str, str]
    letters: Mapping[str, str]
    held: Mapping[Key, Mapping[str, Any]]
    numbers: Mapping[str, Key]
    parameters: Mapping[str, FrozenSet[str]]
    waiting: bool

    @property
    def wanted(self) -> Tuple[str, ...]:
        """The fields of the intent that are still open."""
        return tuple(key for i in self.open for key in INTENT_FIELDS if is_field(i["field"], "intent", key))

    def line(self, named: str, coming: Sequence[str] = ()) -> str:
        """The line a name means (its letter, id, number or words), or empty."""
        if named in self.lines:
            return named
        if named in self.letters:
            return self.letters[named]
        if named in self.numbers and self.numbers[named][0] in self.lines:
            return self.numbers[named][0]
        said = words_of(named)
        return next((i for i, text in self.lines.items() if words_of(text) == said), "") or next((c for c in coming if said and words_of(c) == said), "")

    def closest_line(self, named: str, coming: Sequence[str] = ()) -> str:
        """``line``, else the one line, held or coming, that shares most words with the name."""
        if exact := self.line(named, coming):
            return exact
        said = set(re.split(r"[\W_]+", named.lower())) - {""}
        shared = sorted(((len(said & set(words_of(text).split())), key) for key, text in [*self.lines.items(), *((c, c) for c in coming)]), reverse=True)
        return shared[0][1] if shared and shared[0][0] >= 2 and (len(shared) == 1 or shared[0][0] > shared[1][0]) else ""


def state_of(data: Mapping[str, Any]) -> State:
    """The state from ESOI's data."""
    understood = tuple(i for i in data.get("understood") or [] if isinstance(i, Mapping))
    open_ = tuple(i for i in data.get("open") or [] if isinstance(i, Mapping))
    changes = [i for i in data.get("differs") or [] if isinstance(i, Mapping)]
    lines = {i["applied_as"]: str(i["value"]) for i in understood if is_field(i["field"], "solution", "application_answer")}
    held: Dict[Key, Mapping[str, Any]] = {}
    for item in understood:
        if "seen" in item:      # without it: what a solution is, not an answer of this intent
            held.setdefault(key_of(item, list(lines)), item)
    parameters: Dict[str, set] = {}
    for item in [*understood, *open_]:
        if is_field(item["field"], "solution", "parameters") and item["field"].get("part") and item.get("applied_as"):
            parameters.setdefault(item["applied_as"], set()).add(item["field"]["part"])
    return State(data, str(data.get("intent") or ""), understood, open_, lines, {str(i["letter"]): i["applied_as"] for i in understood if i.get("letter") and i.get("applied_as")}, held,
                 {str(i["number"]): key_of(i, list(lines)) for i in [*understood, *changes, *open_] if i.get("number")}, {k: frozenset(v) for k, v in parameters.items()},
                 bool(changes) or any(not i.get("seen", True) for i in understood))
