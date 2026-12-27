"""Which kind of message the newest one is, so that a word of thanks, a plain order or a plain question gets its own short brief and no look at somebody's whole life.

One short call of the check's model, on what was said alone: beside all that is known of a person a small model read money and pain into "what should I do next" one time in three.
The kinds are the options of the brief itself, so a new one is a line of the brief and a line of the question, and no code."""
from __future__ import annotations

import logging
import re
from typing import Callable, List, Optional, Tuple

from hubofhubs.intelligence.mind.request_record import RequestRecord
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_options, brief_text

ONLY_THANKS = "only_thanks"
#: A wish that names nothing it is about, unless they wrote it at a place that says what it is about.
BARE_WISH = "bare_wish"
#: What was said last ended in a question or an offer, so that a bare "ok" is the answer to it and never only a word of thanks. The small model misses this, and code does not.
ENDS_ASKING = re.compile(r"[?\uff1f\u061f][^?\uff1f\u061f]{0,80}\Z")
#: The list a reply holds, also an empty one.
NAME = re.compile(r"[a-z_]+")
NAMES = re.compile(r"\[[^\[\]]*\]")
LOGGER = logging.getLogger(__name__)


#: The turns before the newest message that its kind is read with, and how much of each: what "that" or "wax instead" points to.
TURNS_BEFORE, TURN_CHARS = 2, 600


def kind_of(record: RequestRecord, ask: Callable[[str], str], instead: str) -> Tuple[str, ...]:
    """The one kind of message, of those ``instead`` has a brief for, that the newest one is; empty for none, or when it could not be read."""
    before = [f"{turn.get('by') or ''}: {str(turn.get('text') or '').strip()[-TURN_CHARS:]}" for turn in record.asked.conversation[-TURNS_BEFORE:]]
    said = "<said_before>\n" + "\n".join(before) + f"\n</said_before>\n\n<newest_message>\n{record.asked.words}\n</newest_message>"
    named = named_in(f"{said}\n\n{brief_text('one_worker_kind')}", ask) or []
    last = str(record.asked.conversation[-1].get("text") or "").strip() if record.asked.conversation else ""
    not_it = {ONLY_THANKS: ENDS_ASKING.search(last), BARE_WISH: record.asked.subject}
    return tuple(option for option in brief_options(instead) if named == [option] and not not_it.get(option))


def named_in(prompt: str, ask: Callable[[str], str]) -> Optional[List[str]]:
    """The names in the list the model replies with; None when there was no answer or no list in it. It leaves out the quotes now and then."""
    try:
        found = NAMES.search(ask(prompt))
    except Exception as error:  # noqa: BLE001 - the reply goes on without it
        LOGGER.warning("the kind of a message could not be read: %s", type(error).__name__)
        return None
    if found is None:
        return None
    LOGGER.info("found in the message: %s", found.group(0))
    return NAME.findall(found.group(0))
