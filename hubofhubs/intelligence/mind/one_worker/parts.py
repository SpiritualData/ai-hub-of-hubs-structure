"""The ``Parts`` of the request flow as one worker: ``decide`` and ``write`` are one conversation, ``check`` reads against the same record,
and ``not_asked_for`` judges each change on what was said alone."""
from __future__ import annotations

import logging
from dataclasses import dataclass
from functools import partial
from typing import Any, Callable, List, Optional, Tuple

from hubofhubs.body.hands.system_operations.words import DONE, READS
from hubofhubs.intelligence.critical_thinking.decision_check.interface import ClaimJudging
from hubofhubs.intelligence.critical_thinking.decision_check.failures_named import FailuresNamed
from hubofhubs.intelligence.mind.one_worker.asked_for import not_asked_for
from hubofhubs.intelligence.mind.one_worker.check import check_reply
from hubofhubs.intelligence.mind.one_worker.conversation import INSTEAD, Conversation, Turn, needs_no_look
from hubofhubs.intelligence.mind.one_worker.kind import kind_of
from hubofhubs.intelligence.mind.request_flow import Parts
from hubofhubs.intelligence.mind.request_record import Asked, Finding, RequestRecord
from hubofhubs.world.model_plumbing.scope import ScopedThreadPoolExecutor
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import user_message
from hubofhubs.world.model_plumbing.via_vendor import ViaVendor


log = logging.getLogger(__name__)

#: Seconds after which a finished reply is no longer read by a second reader, who adds 6 to 9 seconds. With 8 here none of the replies that weigh a life had one, and 9 of 13 lives
#: were served well against 11 with one; with 40 and up to three changes it was 8 (2026-12-26). So one reader, one change, and none for somebody who has already waited long.
TIME_FOR_A_SECOND_READER = 20.0


def changed(record: RequestRecord) -> bool:
    """Whether the request made a change: it was asked for and is quick to say, so it is not held for a second reader's advice."""
    return any(receipt.effect != READS and receipt.state == DONE for receipt in record.receipts)


@dataclass(frozen=True)
class Reader:
    """Who reads the reply: the voice and preferences to write in, and the folders of the machine that a reply never shows."""
    voice: str = ""
    preferences: Tuple[str, ...] = ()
    liked: str = ""      # how they said, in their own words, that they want to be answered: followed, and checked before a reply goes out
    private_roots: Tuple[str, ...] = ()
    whole_life: bool = False      # what stands around their days is in the request: the reply weighs it, and is told how as the last thing before it answers
    waits: bool = False           # somebody looks at the screen until the reply is there, so after a while only what it would be wrong without is still looked up


def one_worker_parts(turn: Turn, ask: Callable[[str], str], reader: Reader = Reader(), judge: Optional[ClaimJudging] = None, tells: Optional[Callable[[str], str]] = None,
                     reads_over: Optional[Turn] = None) -> Parts:
    """The parts for ONE request: ``turn`` is the worker's model with native tool calls, ``ask`` the model of the check, and ``tells`` the one that tells the kind of a message (the check's when none is given),
    and ``reads_over`` the second reader's (the worker's own when none is given). Make new ones for every request,
    since they hold its conversation."""
    tells = tells or ask
    reading = FailuresNamed() if judge is None else judge
    if judge is None:
        from hubofhubs.intelligence.critical_thinking.decision_check.checks import FormedJudge
        judge = FormedJudge()
    held: List[str] = []      # the kind found, which also tells the check what it can ask

    began: List[Callable[[], Tuple[str, ...]]] = []

    def expects(asked: Asked) -> None:      # the kind of a message goes by what was said alone
        if reader.whole_life:
            pool = ScopedThreadPoolExecutor(max_workers=1)
            began[:] = [pool.submit(kind_of, RequestRecord(asked), tells, INSTEAD).result]
            pool.shutdown(wait=False)

    def found(record: RequestRecord) -> Tuple[str, ...]:
        held[:] = began.pop()() if began else kind_of(record, tells, INSTEAD)
        return tuple(held)
    conversation = Conversation(turn, reader, found)

    def second(prompt: str) -> str:      # in a conversation of its own: it has not written the reply it reads
        return (reads_over or turn)([user_message(prompt)], system="", tools=[]).text or ""

    def check(record: RequestRecord, text: str) -> List[Finding]:
        plain = needs_no_look(held)
        weighs = reader.whole_life and not plain
        ask_a_second = bool(weighs and not conversation.plain_order and not changed(record) and conversation.waited() < TIME_FOR_A_SECOND_READER)      # a second reader knows their life, and the answer to an order, done or refused, holds none of it
        log.info("second reader %s: kind %s, plain order %s, waited %.1fs", "asked" if ask_a_second else "not asked", held, conversation.plain_order, conversation.waited())
        return check_reply(record, text, conversation.operations, reading, ask, reader.private_roots, reader.liked, weighs, held, plain, second if ask_a_second else None)
    return Parts(conversation.decide, conversation.write, check,
                 lambda said, changes, standards: not_asked_for(said, changes, judge, ask, standards), expects)


def parts_for_tiers(vendor: Any, resolve_tier: Callable[[str], str], reader: Reader = Reader(), worker: str = "fast", checker: str = "fast", teller: str = "balanced", second: str = "") -> Parts:
    """The parts for one request on a vendor's model caller that has ``tool_turn``, with the model of each tier looked up by ``resolve_tier``.

    ``teller`` tells the kind of a message, which decides whether somebody's life is weighed at all: on 50 messages read twice the fast tier gave 7 a short brief that
    they are too weighty for, or a kind that changed between two readings, and the balanced one 2, in 0.9 seconds against 1.6 (2026-12-26)."""
    asking = ViaVendor(vendor, chooser=None, tiers={tier: resolve_tier(tier) for tier in (checker, teller)})      # every tier named is given, so no chooser is asked
    return one_worker_parts(partial(vendor.tool_turn, model=resolve_tier(worker)),
                            partial(asking.ask, tier=checker), reader, tells=partial(asking.ask, tier=teller),
                            reads_over=partial(vendor.tool_turn, model=resolve_tier(second)) if second else None)
