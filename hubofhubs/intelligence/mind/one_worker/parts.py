"""The ``Parts`` of the request flow as one worker: ``decide`` and ``write`` are one conversation, ``check`` reads against the same record,
and ``not_asked_for`` judges each change on what was said alone."""
from __future__ import annotations

from dataclasses import dataclass
from functools import partial
from typing import Any, Callable, List, Optional, Tuple

from hubofhubs.intelligence.critical_thinking.decision_check.interface import ClaimJudging
from hubofhubs.intelligence.critical_thinking.decision_check.failures_named import FailuresNamed
from hubofhubs.intelligence.mind.one_worker.asked_for import not_asked_for
from hubofhubs.intelligence.mind.one_worker.check import about_the_world_alone, check_reply
from hubofhubs.intelligence.mind.one_worker.conversation import INSTEAD, Found, Conversation, Turn, needs_no_look
from hubofhubs.intelligence.mind.one_worker.situations import kind_of, situations
from hubofhubs.intelligence.mind.request_flow import Parts
from hubofhubs.intelligence.mind.request_record import Asked, Finding, RequestRecord
from hubofhubs.world.model_plumbing.scope import ScopedThreadPoolExecutor
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import user_message
from hubofhubs.world.model_plumbing.via_vendor import ViaVendor


#: Seconds after which a finished reply is no longer read by a second reader. What that one adds takes 6 to 9 seconds more, and whoever has waited this long is helped more by the reply.
TIME_FOR_A_SECOND_READER = 8.0


@dataclass(frozen=True)
class Reader:
    """Who reads the reply: the voice and preferences to write in, and the folders of the machine that a reply never shows."""
    voice: str = ""
    preferences: Tuple[str, ...] = ()
    liked: str = ""      # how they said, in their own words, that they want to be answered: followed, and checked before a reply goes out
    private_roots: Tuple[str, ...] = ()
    whole_life: bool = False      # what stands around their days is in the request: the reply weighs it, and is told how as the last thing before it answers


def one_worker_parts(turn: Turn, ask: Callable[[str], str], reader: Reader = Reader(), judge: Optional[ClaimJudging] = None) -> Parts:
    """The parts for ONE request: ``turn`` is the worker's model with native tool calls, ``ask`` the model of the check. Make new ones for every request,
    since they hold its conversation."""
    reading = FailuresNamed() if judge is None else judge
    if judge is None:
        from hubofhubs.intelligence.critical_thinking.decision_check.checks import FormedJudge
        judge = FormedJudge()
    held: List[str] = []      # the situations found in the message, which also tell the check what it can ask

    began: List[Callable[[], Tuple[str, ...]]] = []

    def expects(asked: Asked) -> None:      # the kind of a message goes by what was said alone
        if reader.whole_life:
            pool = ScopedThreadPoolExecutor(max_workers=1)
            began[:] = [pool.submit(kind_of, RequestRecord(asked), ask, INSTEAD).result]
            pool.shutdown(wait=False)

    def found(record: RequestRecord, part: str) -> Found:
        kind, life = situations(record, ask, part, INSTEAD, began.pop() if began else None)
        held[:] = kind

        def in_life() -> Tuple[str, ...]:
            held[:] = life()
            return tuple(held)
        return kind, in_life
    conversation = Conversation(turn, reader, found)

    def second(prompt: str) -> str:      # the worker's own model, in a conversation of its own: it has not written the reply it reads
        return turn([user_message(prompt)], system="", tools=[]).text or ""

    def check(record: RequestRecord, text: str) -> List[Finding]:
        plain = needs_no_look(held)
        weighs = reader.whole_life and not plain
        return check_reply(record, text, conversation.operations, reading, ask, reader.private_roots, reader.liked, weighs, held, plain, second if weighs and not about_the_world_alone(held) and conversation.waited() < TIME_FOR_A_SECOND_READER else None)      # a second reader knows their life, and such an answer holds none of it
    return Parts(conversation.decide, conversation.write, check,
                 lambda said, changes, standards: not_asked_for(said, changes, judge, ask, standards), expects)


def parts_for_tiers(vendor: Any, resolve_tier: Callable[[str], str], reader: Reader = Reader(), worker: str = "fast", checker: str = "fast") -> Parts:
    """The parts for one request on a vendor's model caller that has ``tool_turn``, with the model of each tier looked up by ``resolve_tier``."""
    asking = ViaVendor(vendor, chooser=None, tiers={checker: resolve_tier(checker)})      # every tier named is given, so no chooser is asked
    return one_worker_parts(partial(vendor.tool_turn, model=resolve_tier(worker)),
                            partial(asking.ask, tier=checker), reader)
