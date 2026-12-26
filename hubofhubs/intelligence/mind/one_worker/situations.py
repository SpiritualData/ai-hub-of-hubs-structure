"""Which situations a message holds, so that the worker is told how to help in those and not in every other one: a long brief whose rules mostly do not apply crowds out the one that does.

Two short calls of the check's model, side by side: which kind of message it is, and what of their life it holds. The situations are the options of the brief itself, so a new one is a line of the brief and a line of the question, and no code."""
from __future__ import annotations

import logging
import re
from functools import partial
from typing import Callable, List, Optional, Tuple

from hubofhubs.intelligence.mind.request_record import RequestRecord
from hubofhubs.world.model_plumbing.scope import ScopedThreadPoolExecutor
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_options, brief_text

#: Characters of what is known that are shown before the message: "is the trip going well" is about money only to somebody who knows that they save for it.
KNOWN_CHARS = 16_000
ONLY_THANKS = "only_thanks"
#: What was said last ended in a question or an offer, so that a bare "ok" is the answer to it and never only a word of thanks. The small model misses this, and code does not.
ENDS_ASKING = re.compile(r"[?\uff1f\u061f][^?\uff1f\u061f]{0,80}\Z")
#: The list a reply holds, also an empty one.
NAME = re.compile(r"[a-z_]+")
NAMES = re.compile(r"\[[^\[\]]*\]")
LOGGER = logging.getLogger(__name__)


#: The turns before the newest message that its kind is read with, and how much of each: what "that" or "wax instead" points to.
TURNS_BEFORE, TURN_CHARS = 2, 600


def situations(record: RequestRecord, ask: Callable[[str], str], part: str, instead: str = "", began: Optional[Callable[[], Tuple[str, ...]]] = None) -> Tuple[Tuple[str, ...], Callable[[], Tuple[str, ...]]]:
    """The kind of the newest message, where it is one of those the brief ``instead`` has a part for, and a call that gives the options of ``part`` it calls for: all of them when no answer
    came, since too much guidance harms less than the missing piece of it. The two are asked side by side and apart: the kind goes by the person's words alone, and beside all that is known
    of them a small model read money and pain into "what should I do next" one time in three. A message whose kind is found does not wait for what it holds of their life. ``began`` gives the
    kind where it was asked for before."""
    if not instead:
        return (), partial(in_their_life, record, ask, part)
    pool = ScopedThreadPoolExecutor(max_workers=2)
    try:
        life, kind = pool.submit(in_their_life, record, ask, part), None if began else pool.submit(kind_of, record, ask, instead)
        return began() if began else kind.result(), life.result
    finally:
        pool.shutdown(wait=False)


def in_their_life(record: RequestRecord, ask: Callable[[str], str], part: str) -> Tuple[str, ...]:
    """The options of ``part`` that the message holds, read with what is known of the person; all of them when that could not be read."""
    known = brief_options(part)
    if not known:      # a brief that says the same for every message needs no reading of it
        return ()
    said = f"<known>\n{record.view()[:KNOWN_CHARS]}\n</known>\n\n<newest_message>\n{record.asked.words}\n</newest_message>"
    named = named_in(f"{said}\n\n{brief_text('one_worker_situations')}", ask)
    return known if named is None else tuple(option for option in known if option in named)


def kind_of(record: RequestRecord, ask: Callable[[str], str], instead: str) -> Tuple[str, ...]:
    """The one kind of message, of those ``instead`` has a brief for, that the newest one is; empty for none, or when it could not be read."""
    before = [f"{turn.get('by') or ''}: {str(turn.get('text') or '').strip()[-TURN_CHARS:]}" for turn in record.asked.conversation[-TURNS_BEFORE:]]
    said = "<said_before>\n" + "\n".join(before) + f"\n</said_before>\n\n<newest_message>\n{record.asked.words}\n</newest_message>"
    named = named_in(f"{said}\n\n{brief_text('one_worker_kind')}", ask) or []
    last = str(record.asked.conversation[-1].get("text") or "").strip() if record.asked.conversation else ""
    return tuple(option for option in brief_options(instead) if named == [option] and not (option == ONLY_THANKS and ENDS_ASKING.search(last)))


def named_in(prompt: str, ask: Callable[[str], str]) -> Optional[List[str]]:
    """The names in the list the model replies with; None when there was no answer or no list in it. It leaves out the quotes now and then."""
    try:
        found = NAMES.search(ask(prompt))
    except Exception as error:  # noqa: BLE001 - the reply goes on without it
        LOGGER.warning("the situations of a message could not be read: %s", type(error).__name__)
        return None
    if found is None:
        return None
    LOGGER.info("found in the message: %s", found.group(0))
    return NAME.findall(found.group(0))
