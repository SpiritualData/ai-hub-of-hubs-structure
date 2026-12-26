"""Which situations a message holds, so that the worker is told how to help in those and not in every other one: a long brief whose rules mostly do not apply crowds out the one that does.

One short call of the check's model. The situations are the options of the brief itself, so a new one is a line of the brief and a line of the question, and no code."""
from __future__ import annotations

import logging
import re
from typing import Callable, Tuple

from hubofhubs.intelligence.mind.request_record import RequestRecord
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


def situations(record: RequestRecord, ask: Callable[[str], str], part: str, instead: str = "") -> Tuple[str, ...]:
    """The options of ``part`` that the newest message calls for, or, where it is of such a kind, those of the brief ``instead`` that takes its place.
    All of ``part`` when no answer came, since too much guidance harms less than the missing piece of it."""
    known = brief_options(part)
    said = f"<known>\n{record.view()[:KNOWN_CHARS]}\n</known>\n\n<newest_message>\n{record.asked.words}\n</newest_message>"
    try:
        found = NAMES.search(ask(f"{said}\n\n{brief_text('one_worker_situations')}"))
        named = NAME.findall(found.group(0)) if found else None      # a small model leaves out the quotes now and then
    except Exception as error:  # noqa: BLE001 - the reply goes on with the whole brief
        LOGGER.warning("the situations of a message could not be read: %s", type(error).__name__)
        return known
    if named is None:
        return known
    LOGGER.info("situations of the message: %s", named)
    held = tuple(option for option in known if option in named)
    before = str(record.asked.conversation[-1].get("text") or "") if record.asked.conversation else ""
    kinds = brief_options(instead) if instead else ()
    if held and (named[0] not in kinds or named[0] == ONLY_THANKS):      # any other kind named first is the whole answer, and what follows it is only what is known of the person
        return held
    return tuple(option for option in kinds if option in named and not (option == ONLY_THANKS and ENDS_ASKING.search(before.strip())))
