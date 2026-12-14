"""Muscle Memory helpers shared by its arms: narrowing a declared catalog to what is actually callable, and the one line of text that offers a recall result
to a planner. No arm of its own, so it carries no record; both functions are consumer-agnostic and take only what they are handed.
"""
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence


def available_operations(operations: Iterable[Mapping[str, Any]], tool_names: Optional[Iterable[str]]) -> List[Dict[str, Any]]:
    """The declared operations whose ``tools`` are all in what the turn's registry offers (an operation that names no ``tools`` is always kept); ``None`` for
    ``tool_names`` means no registry filter, so every declared operation is kept as given."""
    if tool_names is None:
        return [dict(operation) for operation in operations]
    have = set(tool_names)
    return [dict(operation) for operation in operations if set(operation.get("tools") or ()) <= have]


def offer_note(fits: Sequence[Mapping[str, Any]], call_label: str = "Call") -> str:
    """One line per recalled operation, in the words a planner reads before its first step: what it serves, the exact call and what the reply holds.
    ``fits`` is a ``recall`` result (best first); an empty sequence renders the empty string, so a caller can always append this note unconditionally."""
    if not fits:
        return ""
    lines = ["Practiced operations that fit this request (call directly; no discovery needed):"]
    for fit in fits:
        lines.append(f"- {fit['name']}: for {fit['when']}. {call_label}: {fit['call']}. The reply contains: {fit['response']}.")
    return "\n".join(lines)
