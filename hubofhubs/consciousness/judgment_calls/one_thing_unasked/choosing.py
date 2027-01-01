"""Offer one thing unasked: what is worth saying to somebody before they have said a word, or that nothing is.

One model call reads what stands around the person now and how they took the earlier offers. It first writes down what they have likely not seen, which serves any talk that follows, and answers with one thing, why it comes first now and what the system can do for them with it, or with quiet. The words the
model is given are recorded lines of the hub's own brief (part ``one_thing_unasked``); what it answers is held to its form here, and an answer that does not keep it is quiet, never a guess."""
from __future__ import annotations

import logging
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from hubofhubs.intelligence.critical_thinking.response_quality.em_dash_free import remove_em_dashes
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text
from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import extract_json_object

from esoi import implementation

logger = logging.getLogger("hubofhubs.consciousness.judgment_calls.one_thing_unasked")

TOOK, PASSED, SHOWN = "took", "passed", "shown"
QUIET: Dict[str, Any] = {"noticed": [], "look_up": [], "say": "", "why": "", "offer": "", "ask": "", "quiet": "nothing is worth raising now"}
LONGEST = {"say": 240, "why": 360, "offer": 40, "ask": 300}      # well above what the brief asks for: a good offer is never lost for a few words
EARLIER_READ = 12
NOTICED, NOTICED_CHARS = 8, 900
LOOK_UPS, LOOK_UP_CHARS = 2, 160


def earlier_lines(earlier: Sequence[Mapping[str, Any]]) -> str:
    """How they took what was offered before, the newest last."""
    said = {TOOK: "they took it up", PASSED: "they put it aside", SHOWN: "they saw it and did nothing with it"}
    return "\n".join(f"- {row.get('at', '')}: {row.get('say', '')} ({said[row['outcome']]})" for row in list(earlier)[-EARLIER_READ:] if row.get("say") and row.get("outcome") in said)


def texts_of(got: Mapping[str, Any], key: str, longest: int) -> List[str]:
    """The texts of one list of the answer, each on one line; what is empty or too long is left out."""
    listed = got.get(key)
    return [text for one in (listed if isinstance(listed, list) else []) if (text := remove_em_dashes(" ".join(str(one or "").split()))) and len(text) <= longest]


@implementation("offer-one-thing-unasked", "one_call_over_their_days")
class OneCallOverTheirDays:
    """One call with everything in view: which thing has most at stake now is a judgment over all of it at once, which no rule on single items makes."""
    REQUIRES = ()     # the model call is handed to it

    def offer(self, around: str, now: str, ask: Optional[Callable[[str], str]] = None, earlier: Sequence[Mapping[str, Any]] = (), language: str = "") -> Mapping[str, Any]:
        if ask is None or not around.strip():
            return dict(QUIET)
        given = {name: text for name, text in (("taken", earlier_lines(earlier)), ("language", language)) if text}
        around_them = brief_text("one_thing_unasked_data", {"now": now, "around": around, **given}, tuple(given))
        prompt = "\n\n".join((brief_text("one_thing_unasked"), brief_text("one_thing_unasked_look"), around_them, brief_text("one_thing_unasked_form")))
        got = extract_json_object(ask(prompt) or "")
        if not got:      # most often a quotation mark inside a text: without a second try both the offer and all that was noticed would be lost, and nobody would know
            logger.warning("offer-one-thing-unasked: the answer was not readable JSON and is asked for once more")
            got = extract_json_object(ask(f"{prompt}\n\n{brief_text('one_thing_unasked_unreadable')}") or "") or {}
        noticed, look_up = texts_of(got, "noticed", NOTICED_CHARS)[:NOTICED], texts_of(got, "look_up", LOOK_UP_CHARS)[:LOOK_UPS]
        said = {key: remove_em_dashes(" ".join(str(got.get(key) or "").split())) for key in LONGEST}
        if got.get("quiet") or not all(said.values()) or any(len(said[key]) > limit for key, limit in LONGEST.items()):
            return {**QUIET, "noticed": noticed, "look_up": look_up, "quiet": str(got.get("quiet") or QUIET["quiet"])}
        return {**said, "noticed": noticed, "look_up": look_up, "quiet": ""}
