"""A system's operations as the tools of the worker, and the worker's calls as steps of the flow."""
from __future__ import annotations

import re
from typing import Mapping, Sequence

from hubofhubs.body.hands.system_operations.words import READS, Operation
from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import SENTENCE_END
from hubofhubs.intelligence.mind.request_flow import Step
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ToolCall, ToolSpec

#: The two inputs every change tool has beside its own, and the one of a change that may be proposed.
THEIR_WORDS, ELSE_SAID, PROPOSED = "their_words", "else_said", "proposed"
CHANGE_INPUTS = {
    THEIR_WORDS: {"type": "string", "description": "Their words that ask for this, copied exactly."},
    ELSE_SAID: {"type": "string", "description": "Everything their message holds besides the words that ask for its changes, copied exactly: a question, how they or somebody else feels, what somebody said to them, a reason that weighs on them. Empty only when it holds nothing else."},
}
PROPOSAL = {PROPOSED: {"type": "boolean", "description": "True when they did not ask for this change and you recommend it. It is shown with your reply, each value open to them, and happens only when they say yes. Then leave their_words empty and give only what a person would write in a diary (what, day, hour, length), worded in the language of their latest message."}}

#: What a change tool also asks for where the message is a plain order, so that the reply needs no turn of its own: a model that calls a tool seldom writes beside the call, and always fills in its inputs.
TOLD = "told_when_done"
REPLY_BESIDE = {ELSE_SAID: {"type": "string", "description": "What their message holds that is neither the order nor the reason for it, copied exactly: a question, something that hurts or worries them, what somebody said to them. Empty as a rule."},
                TOLD: {"type": "string", "description": "Empty as a rule: what this changes is told to them for you, with its name, day and figures. Only when it runs into something, moves a total or a limit of theirs, their message holds more than the order, or it is in another language than English: your whole reply for when this has gone through, as YOUR REPLY says, in the language of their message. With several changes in one turn it stands on the last one, for all of them."}}

#: Words of a message that may stand beside the ones that ask for a change and still say nothing (please, thank you so).
SMALL_TALK = 3


def tool_name(operation: str) -> str:
    """An operation's name as a tool name every vendor takes."""
    return re.sub(r"[^A-Za-z0-9_-]", "_", operation)[:48]


#: The same where the reply weighs their life: written with the changes it is about, it saves the person one turn of the model, about three seconds.
WHOLE_REPLY = {TOLD: {"type": "string", "description": "Your whole reply, for when this has gone through, written as you were told to answer, in the language of their message. They see what you propose under it, so it says why and not what. With several changes in one turn it stands on the last one, for all of them, and is empty on the others. Empty also when you still have something to look up."}}


def tool_of(operation: Operation, plain_order: bool = False, whole_life: bool = False) -> ToolSpec:
    """One open operation as a tool; a change also asks for the person's words, and for the reply where the message is a ``plain_order`` or the reply weighs their ``whole_life``."""
    described = [operation.does, f"For: {operation.serves}" if operation.serves else "", f"Not for: {operation.not_for}" if operation.not_for else ""]
    schema = dict(operation.inputs)
    schema["type"] = "object"
    schema["properties"] = dict(schema.get("properties") or {name: {} for name in schema.get("required") or ()})
    if operation.effect != READS:
        added = {**CHANGE_INPUTS, **(PROPOSAL if operation.proposable and not plain_order else {}), **(REPLY_BESIDE if plain_order else WHOLE_REPLY if whole_life else {})}
        taken = [name for name in added if name in schema["properties"]]
        if taken:      # left as it is, the operation would never be given its own input
            raise ValueError(f"{operation.name}: rename its input {', '.join(taken)}, every change already has one of that name")
        schema["properties"].update(added)
        schema["required"] = list(schema.get("required") or ()) + ([] if operation.proposable and not plain_order else [THEIR_WORDS]) + [ELSE_SAID] + ([TOLD] if plain_order or whole_life else [])
    return ToolSpec(tool_name(operation.name), " ".join(part for part in described if part), schema)


def meaning_of(operation: Operation) -> str:
    """What an operation is, in one line: the first sentence of what it says is so."""
    return SENTENCE_END.split(operation.does.strip())[0]


def closed_list(operations: Sequence[Operation]) -> str:
    """The operations that cannot be carried out now, each with why, empty when all are open."""
    closed = [f"- {op.name} ({meaning_of(op)}): {op.closed_because}" for op in operations if not op.open]
    return "NOT OPEN NOW\n" + "\n".join(closed) if closed else ""


def step_of(call: ToolCall, by_tool: Mapping[str, Operation]) -> Step:
    """The step a tool call asks for; a name that is no tool stays as written, so the door says so."""
    operation = by_tool.get(call.name)
    if operation is None or operation.effect == READS:
        return Step(operation.name if operation else call.name, dict(call.args))
    inputs = {name: value for name, value in call.args.items() if name not in (THEIR_WORDS, ELSE_SAID, PROPOSED, TOLD)}
    words = str(call.args.get(THEIR_WORDS) or "")
    return Step(operation.name, inputs, words, operation.proposable and (is_true(call.args.get(PROPOSED)) or not words.strip()))      # with no words of theirs it is a proposal, said or not


def is_true(given: object) -> bool:
    return given in (True, "true")


def settles(calls: Sequence[ToolCall], by_tool: Mapping[str, Operation], message: str, plain_order: bool = False) -> bool:
    """Whether these calls, all changes, leave nothing more to say when they succeed: the worker copied nothing else out of the message, and the words it copied for the changes, with
    what the changes hold, are nearly all of it. Both are looked at, since a worker asked only whether something is left passed over what somebody told in passing. A proposal never settles: the reply says why it is made.
    In a ``plain_order`` words may stand beside it, since the reason for it needs no answer: there the worker was asked for what is neither."""
    return (all(call.name in by_tool and by_tool[call.name].effect != READS and nothing_else(call) and not step_of(call, by_tool).proposed for call in calls)
            and (plain_order or left_over(message, [value for call in calls for name, value in call.args.items() if name != ELSE_SAID and isinstance(value, str)]) <= SMALL_TALK))


def told_beside(calls: Sequence[ToolCall], by_tool: Mapping[str, Operation]) -> str:
    """The reply that came with the changes of a plain order, empty when there is none or one of the calls only reads."""
    if not all(call.name in by_tool and by_tool[call.name].effect != READS for call in calls):
        return ""
    return " ".join(str(call.args[TOLD]).strip() for call in calls if str(call.args.get(TOLD) or "").strip())


def nothing_else(call: ToolCall) -> bool:
    """Whether the call says that the message holds nothing else; a call that leaves it out does not say so."""
    return ELSE_SAID in call.args and not re.search(r"\w", str(call.args[ELSE_SAID] or ""))


def left_over(message: str, quotes: Sequence[str]) -> int:
    """How many words of the message none of the quotes holds, each quote taken where it stands."""
    left = " ".join(re.findall(r"\w+", message.lower()))
    for quote in sorted({" ".join(re.findall(r"\w+", quote.lower())) for quote in quotes} - {""}, key=len, reverse=True):
        left = re.sub(rf"(?<!\S){re.escape(quote)}(?!\S)", " ", left)
    return len(left.split())
