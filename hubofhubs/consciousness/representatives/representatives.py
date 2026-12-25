"""Representatives: each AI representative is one identity, whether it stands for a person or is a character with no person behind it.

A declaration may also ask for the representative to be judged by a stated philosophy (``judged_by``: ``philosophy`` in its holder's words and its ``assumptions``). ESOI's Interpret philosophy makes the
interpretive framework from it, and the representation then carries it as ``framework``; it is the stated assumptions in place of ESOI's author's, so no model is asked. With nothing stated there is no
``framework`` and nothing is interpreted.

The authority is what every handoff carries: ``allow`` (the worker categories the representative may use; none declared means the read-only
ones), ``data_scope`` (whose data it may read: the person it stands for unless declared otherwise, enforced by Body's adapters and by Tools,
and never wider than what the asker may open) and ``ask`` (the asking policy, read by Judgment Calls). A representative that declared nothing
gets the least authority, never another's. A declaration may name the ``person`` it stands for (when absent, a representative id that is a person
id stands for that person) or be a ``character`` with no person. Standard library plus the hub and ``esoi``.

A representative also holds its person's ``risk_weights`` (``{risk class: weight}``, how much each kind of risk matters to them), which the Mind hands to the Nervous System to order its report. They are held the way
the quality profile is: a declaration may carry them, and when the representative is given the ``records`` ESOI Application edits (any object whose ``read()`` gives ``{table: {record id: row}}``) the row
``risk-weights-<person>`` of its ``risk_weights`` table is read as well and wins, so a correction applied to the records is what the next request carries. No weights is an empty mapping: the public-source prior applies."""
from typing import Any, Dict, List, Mapping, Optional

from esoi import implementation, resolve
from esoi.standards.interpret_philosophy import interface as interpreting  # noqa: F401  (declares ESOI's Interpret philosophy and its arms)

READ_ONLY = ("search-the-web", "bring-in-public-science")
DEFAULT_REPRESENTATIVE = "general-assistant"      # who answers when a request names no representative: a character with no person, so it holds the least authority
DEFAULT_NAME = "General assistant"


def least_authority(person: str) -> Dict[str, Any]:
    return {"allow": list(READ_ONLY), "data_scope": [person] if person else [], "ask": {}}


def default_representative(person: str = "") -> Mapping[str, Any]:
    """The representative a request gets when it names none: the built-in General assistant (a character with no person, the least authority)."""
    return DeclaredAuthority().represent("", person)


@implementation("act-as-a-representative", "declared_authority")
class DeclaredAuthority:
    """Each representative is what was declared for it (a mapping of representative id to authority, preferences, quality profile and optionally
    the ``person`` it stands for, or ``character: True`` for one with no person). One with no declaration, or no id at all, gets the least authority
    over the asker's own data only; a character's data scope never reaches past what its asker may open, and with no asker it is empty. A representative with no asker is asked by the person it stands for."""
    REQUIRES = ()     # the declarations are a constructor argument

    def __init__(self, declarations: Optional[Mapping[str, Mapping[str, Any]]] = None, records: Any = None):
        self.declarations = dict(declarations or {})
        self.records = records       # where applied corrections live (``read()`` gives the tables); None: only the declarations speak

    def background_of(self, declared: Optional[Mapping[str, Any]], representative: str) -> str:
        """The one-sentence description of this representative: the declaration's, then the records' own ``background-<representative>`` row
        over it, scoped to this representative's id alone, never another's."""
        text = str((declared or {}).get("background") or "")
        row = ((self.records.read("") if self.records is not None else {}).get("background") or {}).get("background-" + representative) if representative else None
        if isinstance(row, Mapping) and row.get("text"):
            return str(row["text"])
        if isinstance(row, str) and row.strip():
            return row
        return text

    def feedback_of(self, declared: Optional[Mapping[str, Any]], representative: str) -> List[str]:
        """The person's earlier feedback on this one representative: the declaration's list, then the records' own ``feedback-<representative>``
        row added to it, scoped to this representative's id alone so one representative never carries another's feedback."""
        base = [str(f) for f in (declared or {}).get("feedback") or () if str(f or "").strip()]
        row = ((self.records.read("") if self.records is not None else {}).get("feedback") or {}).get("feedback-" + representative) if representative else None
        items = row.get("items") if isinstance(row, Mapping) else row
        extra = [str(f) for f in items or () if str(f or "").strip()] if isinstance(items, (list, tuple)) else []
        return list(dict.fromkeys(base + extra))

    def risk_weights(self, declared: Optional[Mapping[str, Any]], stands_for: str) -> Dict[str, float]:
        """The person's ``{class: weight}``: the declaration's, then the applied record ``risk-weights-<person>`` over it; a value that is not a number is skipped."""
        row = ((self.records.read("") if self.records is not None else {}).get("risk_weights") or {}).get("risk-weights-" + stands_for) if stands_for else None
        weights: Dict[str, float] = {}
        for name, value in {**dict((declared or {}).get("risk_weights") or {}), **dict(row or {})}.items():
            try:
                weights[str(name)] = float(value)
            except (TypeError, ValueError):
                continue
        return weights

    def judged_by(self, declared: Optional[Mapping[str, Any]]) -> Dict[str, Any]:
        """``{"framework": ...}`` for a representative that asks to be judged by a stated philosophy, else nothing."""
        stated = (declared or {}).get("judged_by")
        if not stated:
            return {}
        interpreter = resolve("interpret-philosophy", scope="esoi")()
        return {"framework": interpreter.interpret(None, stated.get("philosophy"), list(stated.get("assumptions") or ()))}

    def represent(self, representative: str = "", person: str = "") -> Mapping[str, Any]:
        if not representative:
            declared_default = self.declarations.get(DEFAULT_REPRESENTATIVE)
            return {**self.represent(DEFAULT_REPRESENTATIVE, person), "name": str((declared_default or {}).get("name") or DEFAULT_NAME), "default": True}
        declared = self.declarations.get(representative)
        if representative == DEFAULT_REPRESENTATIVE and declared is None:
            declared = {"character": True}              # the built-in default is a character with no person, never someone's proxy
        stands_for = "" if (declared or {}).get("character") else str((declared or {}).get("person") or representative)
        authority = {**least_authority(stands_for or person), **dict((declared or {}).get("authority") or {})}
        scope = list(authority["data_scope"])
        if stands_for and stands_for not in scope:
            scope = [stands_for, *scope]
        if person and person != stands_for:
            scope = [d for d in scope if d == person]       # what the asker may open is the ceiling
        elif not stands_for:
            scope = []                                      # a character with no asker reaches no one's data (fails closed)
        authority["person"] = stands_for
        authority["data_scope"] = scope
        return {"representative": representative, "name": str((declared or {}).get("name") or representative), "default": False, "person": stands_for, "authority": authority,
                "preferences": dict((declared or {}).get("preferences") or {}), "quality_profile": (declared or {}).get("quality_profile"),
                "risk_weights": self.risk_weights(declared, stands_for),
                "background": self.background_of(declared, representative), "feedback": self.feedback_of(declared, representative), **self.judged_by(declared)}
