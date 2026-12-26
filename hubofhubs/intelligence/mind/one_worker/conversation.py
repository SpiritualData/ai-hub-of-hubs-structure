"""The one conversation of a request: the record goes in, tool calls and replies come out, and receipts come back as the results of the calls."""
from __future__ import annotations

import re
from typing import TYPE_CHECKING, Any, Callable, Dict, List, Sequence

from hubofhubs.body.hands.system_operations.words import FAILED, REFUSED, UNKNOWN, Operation, Receipt
from hubofhubs.intelligence.critical_thinking.response_quality.em_dash_free import remove_em_dashes
from hubofhubs.intelligence.critical_thinking.response_quality.machine_paths import relativize, without_id_asides
from hubofhubs.intelligence.mind.one_worker.check import with_its_links
from hubofhubs.intelligence.mind.one_worker.tools import closed_list, settles, step_of, told_beside, tool_name, tool_of
from hubofhubs.intelligence.mind.request_flow import Decision
from hubofhubs.intelligence.mind.request_record import RequestRecord, told
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_options, brief_text
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ModelTurn, ToolCall, ToolSpec, tool_message, user_message

if TYPE_CHECKING:
    from hubofhubs.intelligence.mind.one_worker.parts import Reader

#: One model call with native tool use: the neutral transcript, the system text and the tools in, what the model said and called out.
Turn = Callable[[List[Dict[str, Any]], str, List[ToolSpec]], ModelTurn]
CALLS_AFTER_THE_LAST_STEP = 2
#: A tool call written out as text, whole or cut off: nothing ran, and no reader is shown it.
CALL_AS_TEXT = re.compile(r"<(?:antml:)?(function_calls|invoke)\b.*?(?:</(?:antml:)?\1>|\Z)", re.DOTALL | re.IGNORECASE)


#: Characters of a message that is said again; a longer one was read with care at the top.
WORDS_AGAIN = 1500
#: The part of the brief for a reader whose whole life is in view; its options are the situations a message may hold.
WHOLE_LIFE = "one_worker_whole_life"
#: The part that takes its place where a message needs no look at their life, one option for each kind of such a message.
INSTEAD = "one_worker_instead"
#: The one of them whose changes bring their reply with them.
PLAIN_ORDER = "plain_order"


class Conversation:
    """What stays open between the steps of one request: the transcript, which only grows, so the model's prompt cache holds."""

    def __init__(self, turn: Turn, reader: "Reader", situations: Callable[[RequestRecord, str], Sequence[str]] = lambda record, part: brief_options(part)):
        self.turn, self.reader, self.situations = turn, reader, situations      # situations: the options of a part of the brief that a message calls for
        self.system = system_text(reader)
        self.transcript: List[Dict[str, Any]] = []
        self.operations: Sequence[Operation] = ()
        self.by_tool: Dict[str, Operation] = {}
        self.tools: List[ToolSpec] = []
        self.waiting: List[ToolCall] = []                  # calls that have no result yet
        self.receipts_sent = self.added_sent = 0
        self.whole_life = reader.whole_life                 # until a message turns out to need no look at their life

    # ---- the two parts of the flow ----------------------------------------------------------------------------------------------------------------------------------------

    def decide(self, record: RequestRecord, operations: Sequence[Operation]) -> Decision:
        """The calls the worker makes next, or its reply."""
        if not self.transcript:
            self.open(record, operations)
        else:
            self.deliver(record)
        got = self.next_turn()
        if got.calls:
            told = told_beside(got.calls, self.by_tool)
            settled = bool(told) or settles(got.calls, self.by_tool, record.asked.words)
            beside = self.clean(told or got.text) if settled and self.reader.whole_life else ""      # written with the calls, so that it costs no turn of its own
            return Decision(tuple(step_of(call, self.by_tool) for call in got.calls), reply=beside, settled=settled)
        return Decision(reply=self.clean(got.text))

    def write(self, record: RequestRecord) -> str:
        """The reply, in the same conversation, after the results still owed and what a check found. No step follows it, and the model is told so."""
        if not self.transcript:
            self.open(record, self.operations)
        self.deliver(record, rewrite_note(record) or brief_text("one_worker_write"))
        got = self.next_turn()
        for _ in range(CALLS_AFTER_THE_LAST_STEP):
            if not got.calls:
                break
            self.transcript.append(tool_message([{"id": c.id, "name": c.name, "text": brief_text("one_worker_no_more_steps")} for c in got.calls]))
            self.waiting = []
            got = self.next_turn()
        text = self.clean(got.text)
        if not text:
            raise RuntimeError("the model gave no reply")
        return with_its_links(record, text)

    # ---- what goes into the conversation -------------------------------------------------------------------------------------------------------------------------------------

    def open(self, record: RequestRecord, operations: Sequence[Operation]) -> None:
        self.operations = tuple(operations)
        self.by_tool = {tool_name(op.name): op for op in operations if op.open}
        held = self.situations(record, WHOLE_LIFE) if self.reader.whole_life else ()
        self.tools = [tool_of(op, PLAIN_ORDER in held) for op in self.by_tool.values()]
        self.whole_life = self.reader.whole_life and not needs_no_look(held)
        whole = whole_life_text(WHOLE_LIFE if self.whole_life else INSTEAD, self.reader, held)
        self.transcript.append(user_message("\n\n".join(part for part in (record.view(), closed_list(operations), whole, self.their_words(record)) if part)))
        self.receipts_sent, self.added_sent = len(record.receipts), len(record.asked.added)

    def their_words(self, record: RequestRecord) -> str:
        """Their message again after a long brief, since the language of what is read last is the one a reply slips into. Empty where the brief is short."""
        words = record.asked.words.strip()
        return f"{brief_text('one_worker_their_words')}\n\u201c{words}\u201d" if self.reader.whole_life and 0 < len(words) <= WORDS_AGAIN else ""

    def deliver(self, record: RequestRecord, note: str = "") -> None:
        """Add what the record holds that the model has not seen: results of its calls first, then what the person added, then ``note``."""
        fresh, added = record.receipts[self.receipts_sent:], record.asked.added[self.added_sent:]
        self.receipts_sent, self.added_sent = len(record.receipts), len(record.asked.added)
        said = "SAID SINCE\n" + "\n".join(str(t.get("text") or "") for t in added) if added else ""
        extra = "\n\n".join(part for part in (said, note) if part)
        if self.waiting:
            results = results_of(self.waiting, fresh, self.by_tool)
            whole = whole_life_text("one_worker_whole_reply" if self.whole_life else "one_worker_plain_reply", self.reader)      # what it said beside a call is not kept, and it wrote only what was left to say
            results[-1]["text"] = "\n\n".join(part for part in (results[-1]["text"], whole, extra, self.their_words(record)) if part)
            self.transcript.append(tool_message(results))
            self.waiting = []
            return
        extra = "\n\n".join(part for part in [told(r) for r in fresh] + [extra] if part)
        if extra:
            self.transcript.append(user_message(extra))

    def next_turn(self) -> ModelTurn:
        """What the model does next. A call it wrote as text is not carried out, and it is told so once."""
        got = self.one_turn()
        if not got.calls and CALL_AS_TEXT.search(got.text or ""):
            self.transcript.append(user_message(brief_text("one_worker_call_as_text")))
            got = self.one_turn()
        return got

    def one_turn(self) -> ModelTurn:
        got = self.turn(self.transcript, system=self.system, tools=self.tools)
        self.transcript.append(got.as_message())
        self.waiting = list(got.calls)
        return got

    def clean(self, text: str) -> str:
        """A text of the model without what no reader is shown: calls written as text, em dashes, private folders and internal ids in brackets."""
        return str(without_id_asides(relativize(remove_em_dashes(CALL_AS_TEXT.sub("", text or "")), self.reader.private_roots))).strip()


def liked_text(reader: "Reader") -> str:
    """How this reader likes replies, empty when nothing is known of it."""
    liked = "\n".join(f"- {line}" for line in (reader.voice, *reader.preferences, reader.liked) if line)
    return "HOW THEY LIKE REPLIES\n" + liked if liked else ""


def system_text(reader: "Reader") -> str:
    """The worker's rules, formed from their record, and how this reader likes replies."""
    return "\n\n".join(part for part in (brief_text("one_worker_rules"), liked_text(reader)) if part)


def whole_life_text(purpose: str, reader: "Reader", options: Sequence[str] = ()) -> str:
    """The brief ``purpose`` for a reader whose whole life is in view, with how they like replies after it: what is said last is what a long prompt is held to. Empty for any other reader."""
    return "\n\n".join(part for part in (brief_text(purpose, options=options), liked_text(reader)) if part) if reader.whole_life else ""


def needs_no_look(situations: Sequence[str]) -> bool:
    """Whether every situation found in a message is one of ``INSTEAD``."""
    return bool(situations) and set(situations) <= set(brief_options(INSTEAD))


def rewrite_note(record: RequestRecord) -> str:
    """What to tell the worker about the last version of the reply, empty when nothing was found."""
    last = record.versions[-1] if record.versions else None
    if last is None or not last.findings:
        return ""
    return "\n".join([brief_text("one_worker_rewrite"), "THE REPLY", last.text, "FAULTS"] + [f"- {finding.why}" for finding in last.findings])


def results_of(calls: Sequence[ToolCall], receipts: Sequence[Receipt], by_tool: Dict[str, Operation]) -> List[Dict[str, Any]]:
    """The receipt of each call as its result. Receipts of one operation come in the order of its calls."""
    left, results = list(receipts), []
    for call in calls:
        name = by_tool[call.name].name if call.name in by_tool else call.name
        receipt = next((r for r in left if r.operation == name), None)
        if receipt is None:
            results.append({"id": call.id, "name": call.name, "text": brief_text("one_worker_no_more_steps")})
            continue
        left.remove(receipt)
        results.append({"id": call.id, "name": call.name, "text": told(receipt), "error": receipt.state in (REFUSED, FAILED, UNKNOWN)})
    return results
