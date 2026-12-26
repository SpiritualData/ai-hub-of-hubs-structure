"""The one conversation of a request: the record goes in, tool calls and replies come out, and receipts come back as the results of the calls."""
from __future__ import annotations

import re
import time
from typing import TYPE_CHECKING, Any, Callable, Dict, List, Optional, Sequence, Tuple

from hubofhubs.body.hands.system_operations.words import FAILED, READS, REFUSED, UNKNOWN, Operation, Receipt
from hubofhubs.intelligence.critical_thinking.response_quality.em_dash_free import remove_em_dashes
from hubofhubs.intelligence.critical_thinking.response_quality.machine_paths import relativize, without_id_asides
from hubofhubs.intelligence.mind.one_worker.check import with_its_links
from hubofhubs.intelligence.mind.one_worker.tools import closed_list, settles, step_of, told_beside, tool_name, tool_of
from hubofhubs.intelligence.mind.request_flow import Decision
from hubofhubs.intelligence.mind.request_record import RequestRecord, told
from hubofhubs.world.model_plumbing.scope import ScopedThreadPoolExecutor
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_options, brief_text
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ModelTurn, ToolCall, ToolSpec, tool_message, user_message

if TYPE_CHECKING:
    from hubofhubs.intelligence.mind.one_worker.parts import Reader

#: One model call with native tool use: the neutral transcript, the system text and the tools in, what the model said and called out.
Turn = Callable[[List[Dict[str, Any]], str, List[ToolSpec]], ModelTurn]
#: What a message was found to be: its kind, where there is a brief for that kind, and a call that gives the situations of their life it holds.
Found = Tuple[Sequence[str], Callable[[], Sequence[str]]]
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
#: The one of them that the system's own documentation answers.
ABOUT_THE_APP = "about_the_app"
#: Characters of a message, and of the one before it, that the documentation is searched for.
ASKED_CHARS = 400


class Conversation:
    """What stays open between the steps of one request: the transcript, which only grows, so the model's prompt cache holds."""

    def __init__(self, turn: Turn, reader: "Reader", situations: Callable[[RequestRecord, str], Found] = lambda record, part: ((), lambda: brief_options(part))):
        self.turn, self.reader, self.situations = turn, reader, situations      # situations: the options of a part of the brief that a message calls for
        self.system = system_text(reader)
        self.transcript: List[Dict[str, Any]] = []
        self.operations: Sequence[Operation] = ()
        self.by_tool: Dict[str, Operation] = {}
        self.tools: List[ToolSpec] = []
        self.waiting: List[ToolCall] = []                  # calls that have no result yet
        self.receipts_sent = self.added_sent = 0
        self.whole_life = reader.whole_life                 # until a message turns out to need no look at their life
        self.plain_order = False                            # the message is known to hold an order and nothing else
        self.began = time.monotonic()                       # since when the person waits
        self.owed = ""                                      # the brief for this message, when the worker began to look before it was known

    def waited(self) -> float:
        """Seconds since this request came in."""
        return time.monotonic() - self.began

    # ---- the two parts of the flow ----------------------------------------------------------------------------------------------------------------------------------------

    def decide(self, record: RequestRecord, operations: Sequence[Operation]) -> Decision:
        """The calls the worker makes next, or its reply."""
        got = None
        if not self.transcript:
            got = self.open(record, operations)
        else:
            self.deliver(record)
        got = got or self.next_turn()
        if got.calls:
            told = told_beside(got.calls, self.by_tool)
            settled = bool(told) or settles(got.calls, self.by_tool, record.asked.words, self.plain_order)
            beside = self.clean(told or got.text) if settled and self.reader.whole_life else ""      # written with the calls, so that it costs no turn of its own
            return Decision(tuple(step_of(call, self.by_tool) for call in got.calls), reply=beside, settled=settled)
        return Decision(reply=self.clean(got.text))

    def write(self, record: RequestRecord) -> str:
        """The reply, in the same conversation, after the results still owed and what a check found. No step follows it, and the model is told so."""
        if not self.transcript:
            self.open(record, self.operations, looks=False)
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

    def open(self, record: RequestRecord, operations: Sequence[Operation], looks: bool = True) -> Optional[ModelTurn]:
        """The first message. Where it takes a look at their life, the worker looks things up while it is found out what the message holds of it: its reads are
        returned, and the brief comes with their results. A message of a known kind is told first how it is answered: without that, the worker read twelve things for it and not three."""
        self.operations = tuple(operations)
        self.by_tool = {tool_name(op.name): op for op in operations if op.open}
        self.tools = [tool_of(op, whole_life=self.reader.whole_life) for op in self.by_tool.values()]
        self.receipts_sent, self.added_sent = len(record.receipts), len(record.asked.added)
        if not self.reader.whole_life:
            self.transcript.append(self.first_message(record, ""))
            return None
        looking = [self.first_message(record, brief_text("one_worker_first_look"))]
        held, in_their_life = self.situations(record, WHOLE_LIFE)
        found = None
        if not held:
            with ScopedThreadPoolExecutor(max_workers=1) as pool:
                look = pool.submit(self.look, looking) if looks and brief_options(WHOLE_LIFE) else None      # a brief without options is known at once
                held = in_their_life()
                found = look.result() if look else None
        if looks and ABOUT_THE_APP in held:
            found = self.documentation(record)
        self.plain_order = PLAIN_ORDER in held
        if self.plain_order:
            self.tools = [tool_of(op, True) for op in self.by_tool.values()]
        self.whole_life = not needs_no_look(held)
        brief = whole_life_text(WHOLE_LIFE if self.whole_life else INSTEAD, self.reader, held)
        if found is None:
            self.transcript.append(self.first_message(record, brief))
            return None
        self.transcript, self.owed, self.waiting = [*looking, found.as_message()], brief, list(found.calls)
        return found

    def documentation(self, record: RequestRecord) -> Optional[ModelTurn]:
        """The read of the system's own documentation for the person's words, which needs no model to ask for it: a call of the model for that took two seconds of every such reply.
        What they said before is searched with it, since a short message often goes on from there. None where no such read is open."""
        tool = next((name for name, op in self.by_tool.items() if op.explains_itself), None)
        if tool is None:
            return None
        before = next((str(turn.get("text") or "") for turn in reversed(record.asked.conversation) if turn.get("by") not in ("assistant", "ai")), "")
        question = " ".join(part.strip() for part in (before[-ASKED_CHARS:], record.asked.words[:ASKED_CHARS]) if part.strip())
        return ModelTurn(calls=[ToolCall(id="documentation", name=tool, args={self.by_tool[tool].inputs["required"][0]: question})])

    def first_message(self, record: RequestRecord, brief: str) -> Dict[str, Any]:
        return user_message("\n\n".join(part for part in (record.view(), closed_list(self.operations), brief, self.their_words(record)) if part))

    def look(self, transcript: List[Dict[str, Any]]) -> Optional[ModelTurn]:
        """What the worker reads before it is told how to answer; None when that is nothing, or more than reading: a change waits for the brief."""
        try:
            got = self.turn(transcript, system=self.system, tools=self.tools)
        except Exception:  # noqa: BLE001 - the first turn with the brief says what is wrong
            return None
        return got if got.calls and all(call.name in self.by_tool and self.by_tool[call.name].effect == READS for call in got.calls) else None

    def their_words(self, record: RequestRecord) -> str:
        """Their message again after a long brief, since the language of what is read last is the one a reply slips into. Empty where the brief is short."""
        words = record.asked.words.strip()
        return f"{brief_text('one_worker_their_words')}\n\u201c{words}\u201d" if self.reader.whole_life and 0 < len(words) <= WORDS_AGAIN else ""

    def deliver(self, record: RequestRecord, note: str = "") -> None:
        """Add what the record holds that the model has not seen: results of its calls first, then what the person added, then ``note``."""
        fresh, added = record.receipts[self.receipts_sent:], record.asked.added[self.added_sent:]
        self.receipts_sent, self.added_sent = len(record.receipts), len(record.asked.added)
        said = "SAID SINCE\n" + "\n".join(str(t.get("text") or "") for t in added) if added else ""
        extra, brief, self.owed = "\n\n".join(part for part in (said, note) if part), self.owed, ""
        if self.waiting:
            results = results_of(self.waiting, fresh, self.by_tool)
            whole = whole_life_text("one_worker_whole_reply" if self.whole_life else "one_worker_plain_reply", self.reader)      # what it said beside a call is not kept, and it wrote only what was left to say
            results[-1]["text"] = "\n\n".join(part for part in (results[-1]["text"], brief, whole, extra, self.their_words(record)) if part)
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
