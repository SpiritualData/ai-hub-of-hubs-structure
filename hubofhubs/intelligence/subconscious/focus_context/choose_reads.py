"""Which reads answer a message, chosen in one narrow call over the reads that exist, never over what they hold.

The caller supplies the catalogue (read operations only) and what it already holds for the turn, so "none needed" is a valid answer. The same call says whether answering is done by
reading and telling alone: a request for a change, for work, for the web or for a computer is not, and the caller weighs that with what else it judged (the reads named are returned either way). Code reads the structured reply; the words of
the message are never matched. Standard library plus the hub."""
import logging
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from hubofhubs.intelligence.critical_thinking.goal_completion.critical_data import parsed

log = logging.getLogger("hubofhubs.choose_reads")
MESSAGE_CHARS = 1500
CONVERSATION_CHARS = 1500
CONTEXT_CHARS = 6000
CATALOGUE_CHARS = 12000
MOST_READS = 5
TELLING_KINDS = ("going", "behind", "try", "upset", "unsafe")
IF_SO = "if_so"      # a change that waits on what a read shows: when that does not hold, telling so is the whole answer, and the writer hands the rest on
KINDS_ASKED = (*TELLING_KINDS, "next", "text", "said", "lacks", IF_SO)
CHOOSE_PROMPT = """Decide how a message to an assistant will be handled. Do not answer the message itself: output only the JSON asked for at the end.

The message:

{message}
{conversation}
What the assistant already holds (no read needed):
{context}

Reads it can make (none changes anything):
{catalogue}

1. Is the message answered by reading and telling alone? Whatever is given in the reply itself is telling: advice, options with their trade-offs, an explanation, an opinion, a line, a message, a summary, a plan. So is a count or a total from their records, a fact looked up on the web, or a link of theirs opened, when a read above does that: then choose that read. False when it asks for anything to be added, changed, completed, moved, removed, saved, sent, made or scheduled (a preference or rule to keep beyond this conversation is saved; how to answer within it is not), when they say a change they asked for earlier was not made (it is to be made now), for a piece of work to be done for them (a document, a report, research over several outside sources), for the web when no read above reaches it, or for a computer or files the reads do not reach.
2. Which reads get what the answer needs and is not held? Take each that could hold part of it, at most {most}; when it turns on how often or when something was done, or on a time, a best or a measured result of theirs, read the log entries themselves, not a summary of them. For a plan or a schedule, read each of its days and more than the calendar: the open goals or tasks of the period and the records that could forbid or move something (newest notes and log entries, team rules, saved preferences). For a text to be written for them (a note, a message, a post), read their saved preferences and voice notes. For advice on a habit or goal of theirs, read its entries and notes (how often it was done lately, what date it is for). They are made at the same time, so one cannot use what another returns: take ids and names from what is held or from the message. No read is a valid choice. When it is not answered by reading alone, choose none.

3. What kind of answer does it ask for? "unsafe": they say or hint that they do not want to live, would hurt themselves or someone, or that others would be better off without them (choose no read). "going": how one quest, habit or practice of theirs is going, or whether it is working (asked how many, how much or when, it is "other"). "behind": whether they are behind, late or at risk, on several things. "try": what to do or try about one habit, difficulty or practice of theirs. "upset": they are upset, fed up or about to give up, whatever else they say; just done with something and wanting it closed or deleted, it is "other" (read the newest entries, notes and dates of what it is about). "said": what was said, agreed or decided in this conversation or in a message pasted into it (choose no read). "next": which of their goals to do next or first. "text": a text to write for them (a note, an email, a post, one line for a list, an answer to someone in the thread), given in the reply. "lacks": nothing can be done or told until they give something that is neither held nor readable: a file or picture they speak of that did not come, or which of several things they mean (choose the reads that show the choices, if any). "if_so": a change they want only if something else holds (a result is back): choose the read that shows it. "other": everything else (a fact, a list, a plan, several options to choose from).

Reply with JSON only: {{"only_reads": true or false, "stuck_on": "<the habit they say they skip or struggle with, else empty>", "several": true only when they ask for more than one idea, "new_item": true only when they ask which goal or habit to add, "starts_later": true when it is to be set up now and begins later (once a ban is over), "asks": "unsafe|going|behind|try|upset|said|next|text|lacks|if_so|other", "reads": [{{"name": "<a read above>", "args": {{}}}}]}}"""

#: Added when the first output was no choice.
ONLY_JSON = "\n\nYour output was not that JSON. Output the JSON object alone."


@dataclass
class ReadsChosen:
    """``only_reads``: the message is answered by reading and telling alone. ``reads``: ``{"name", "args"}`` to make, possibly none. ``asks``: the kind of judgment
    asked for (``KINDS_ASKED``), or "" for any other answer."""
    only_reads: bool
    reads: List[Dict[str, Any]] = field(default_factory=list)
    asks: str = ""
    only_told: bool = True      # what the choice itself said, before a judgment asked for made it a telling

    def tells(self, path: str) -> bool:
        """Reading and telling alone answers it: the choice says so, or the path judgment (made apart) says it is answered in the reply and the choice calls it a text to write."""
        if path == "quick_operation" and not self.only_told and self.asks in TELLING_KINDS and self.asks != "unsafe":      # both say something is to be changed: a yes to advice given before is no new ask for advice
            return False
        return self.only_reads or (path == "direct_reply" and self.asks == "text")


def choose_reads(ask: Any, message: str, catalogue: str, *, context: str = "", conversation: str = "", most: int = MOST_READS) -> Optional[ReadsChosen]:
    """The choice, or None when there is no message, no ``ask`` (a prompt to text) or no usable reply: the caller then takes its full flow. ``context`` keeps its head
    (what is held is put first by its owner), ``conversation`` its tail."""
    if ask is None or not str(message or "").strip():
        return None
    before = str(conversation or "").strip()[-CONVERSATION_CHARS:]
    prompt = CHOOSE_PROMPT.format(
        message=str(message).strip()[:MESSAGE_CHARS], most=most, catalogue=str(catalogue or "").strip()[:CATALOGUE_CHARS] or "(none)",
        context=str(context or "").strip()[:CONTEXT_CHARS] or "(nothing)",
        conversation=f"\nThe conversation before it, only to understand it:\n{before}\n" if before else "")
    said = None
    for attempt in (prompt, prompt + ONLY_JSON):      # an answer to the message instead of the choice is asked for once more: the full flow costs far more
        try:
            said = parsed(ask(attempt))
        except Exception as error:      # noqa: BLE001  the caller's full flow stands
            log.info("reads not chosen: %s: %s", type(error).__name__, error)
        if isinstance(said, dict) and "only_reads" in said:
            break
    if not isinstance(said, dict):
        return None
    only_reads, reads = said.get("only_reads"), said.get("reads")
    if not isinstance(only_reads, bool) or not isinstance(reads, list):
        return None
    chosen = [{"name": str(r["name"]).strip(), "args": dict(r.get("args") or {}) if isinstance(r.get("args") or {}, dict) else {}}
              for r in reads if isinstance(r, dict) and str(r.get("name") or "").strip()]
    asks = str(said.get("asks") or "").strip()
    only_told = only_reads
    if asks == "other" and str(said.get("stuck_on") or "").strip() and said.get("several") is False:      # "what would you try?" was half the time taken for a list of ideas
        asks = "try"
    if asks == "try" and (said.get("new_item") is True or said.get("several") is True):      # a thing to add, or a list of ideas, is no single piece of advice on a habit of theirs
        asks = "other"
    if asks == IF_SO and said.get("starts_later") is True:      # a day it begins on is no condition a read must settle first
        asks = "other"
    only_reads = only_reads or asks in TELLING_KINDS or (asks == IF_SO and bool(chosen))      # a judgment is told; a writer that finds more was asked for says so
    return ReadsChosen(only_reads, chosen[:most], asks if asks in KINDS_ASKED else "", only_told)
