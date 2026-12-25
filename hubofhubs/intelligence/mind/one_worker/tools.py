"""A system's operations as the tools of the worker, and the worker's calls as steps of the flow."""
from __future__ import annotations

import re
from typing import Mapping, Sequence

from hubofhubs.body.hands.system_operations.words import READS, Operation
from hubofhubs.intelligence.mind.request_flow import Step
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ToolCall, ToolSpec

#: The two inputs every change tool has beside its own.
THEIR_WORDS, SETTLES = "their_words", "settles"
CHANGE_INPUTS = {
    THEIR_WORDS: {"type": "string", "description": "The person's own words that ask for this change, copied exactly from what they wrote."},
    SETTLES: {"type": "boolean", "description": "True when the changes of this message are all they asked for, so that the system's account of them is the whole reply. False when anything is left to do or to answer."},
}


def tool_name(operation: str) -> str:
    """An operation's name as a tool name every vendor takes."""
    return re.sub(r"[^A-Za-z0-9_-]", "_", operation)[:48]


def tool_of(operation: Operation) -> ToolSpec:
    """One open operation as a tool; a change also asks for the person's words."""
    described = [operation.does, f"For: {operation.serves}" if operation.serves else "", f"Not for: {operation.not_for}" if operation.not_for else ""]
    schema = dict(operation.inputs)
    schema["type"] = "object"
    schema["properties"] = dict(schema.get("properties") or {name: {} for name in schema.get("required") or ()})
    if operation.effect != READS:
        schema["properties"].update(CHANGE_INPUTS)
        schema["required"] = list(schema.get("required") or ()) + [THEIR_WORDS]
    return ToolSpec(tool_name(operation.name), " ".join(part for part in described if part), schema)


def closed_list(operations: Sequence[Operation]) -> str:
    """The operations that cannot be carried out now, each with why, empty when all are open."""
    closed = [f"- {op.name} ({op.does}): {op.closed_because}" for op in operations if not op.open]
    return "NOT OPEN NOW\n" + "\n".join(closed) if closed else ""


def step_of(call: ToolCall, by_tool: Mapping[str, Operation]) -> Step:
    """The step a tool call asks for; a name that is no tool stays as written, so the door says so."""
    operation = by_tool.get(call.name)
    if operation is None or operation.effect == READS:
        return Step(operation.name if operation else call.name, dict(call.args))
    inputs = {name: value for name, value in call.args.items() if name not in (THEIR_WORDS, SETTLES)}
    return Step(operation.name, inputs, str(call.args.get(THEIR_WORDS) or ""))


def settles(calls: Sequence[ToolCall], by_tool: Mapping[str, Operation]) -> bool:
    """Whether the worker said that these calls, all changes, leave nothing more to do when they succeed."""
    return all(call.name in by_tool and by_tool[call.name].effect != READS and call.args.get(SETTLES) in (True, "true") for call in calls)
