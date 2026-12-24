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
TELLING_KINDS = ("going", "behind", "try", "upset")
KINDS_ASKED = (*TELLING_KINDS, "next", "text")
CHOOSE_PROMPT = """A person wrote to an assistant:

{message}
{conversation}
What the assistant already holds for this turn (nothing here needs a read):
{context}

Reads it can make. Each only reads; nothing is changed:
{catalogue}

1. Is the message answered by reading and telling alone? Whatever is given in the reply itself is telling: advice, options with their trade-offs, an explanation, an opinion, a line, a message, a summary, a plan. False when it asks for anything to be added, changed, completed, moved, removed, saved, sent, made or scheduled (a preference or rule to keep beyond this conversation is saved; how to answer within it is not), for a piece of work to be done for them (a document, a report, research over several outside sources), for the web when no read above reaches the web (opening a link they give or looking a fact up is reading when a read above does it), or for a computer or files the reads do not reach.
2. Which reads get what the answer needs and is not already held? Take each that could hold a part of it, at most {most}; when it turns on how often or when something was done, read the entries themselves, not a summary of them. For a plan or a schedule, read more than the calendar: the open goals or tasks of the period and the records that could forbid or move something (newest notes and log entries, team rules, saved preferences). For a text to be written for them (a note, a message, a post), read their saved preferences and voice notes. For advice on a habit or goal of theirs, read its entries and notes (how often it was done lately, what date it is for). They are made at the same time, so one cannot use what another returns: take ids and names from what is held or from the message. No read is a valid choice. When it is not answered by reading alone, choose none.

3. What kind of answer does it ask for? "going": how one quest, habit or practice of theirs is going, or whether it is working. "behind": whether they are behind, late or at risk, on several things. "try": what to do or try about one habit, difficulty or practice of theirs (asked for options or ways to choose from, it is "other"). "upset": they are upset, fed up or about to give up, whatever else they say (read the newest entries, notes and dates of what it is about). "next": what of their own goals to do next or first. "text": a text to write for them (a note, an email, a post, one line for a list), given in the reply. "other": everything else (a fact, a list, a plan, a text, several options to choose from).

Reply with JSON only: {{"only_reads": true or false, "asks": "going|behind|try|upset|next|text|other", "reads": [{{"name": "<a read above>", "args": {{}}}}]}}"""


@dataclass
class ReadsChosen:
    """``only_reads``: the message is answered by reading and telling alone. ``reads``: ``{"name", "args"}`` to make, possibly none. ``asks``: the kind of judgment
    asked for (``KINDS_ASKED``), or "" for any other answer."""
    only_reads: bool
    reads: List[Dict[str, Any]] = field(default_factory=list)
    asks: str = ""

    def tells(self, path: str) -> bool:
        """Reading and telling alone answers it: the choice says so, or the path judgment (made apart) says it is answered in the reply and the choice calls it a text to write."""
        return self.only_reads or (path == "direct_reply" and self.asks == "text")


def choose_reads(ask: Any, message: str, catalogue: str, *, context: str = "", conversation: str = "", most: int = MOST_READS) -> Optional[ReadsChosen]:
    """The choice, or None when there is no message, no ``ask`` (a prompt to text) or no usable reply: the caller then takes its full flow. ``context`` keeps its head
    (what is held is put first by its owner), ``conversation`` its tail."""
    if ask is None or not str(message or "").strip():
        return None
    before = str(conversation or "").strip()[-CONVERSATION_CHARS:]
    try:
        said = parsed(ask(CHOOSE_PROMPT.format(
            message=str(message).strip()[:MESSAGE_CHARS], most=most, catalogue=str(catalogue or "").strip()[:CATALOGUE_CHARS] or "(none)",
            context=str(context or "").strip()[:CONTEXT_CHARS] or "(nothing)",
            conversation=f"\nThe conversation before it, only to understand it:\n{before}\n" if before else "")))
    except Exception as error:      # noqa: BLE001  the caller's full flow stands
        log.info("reads not chosen: %s: %s", type(error).__name__, error)
        return None
    only_reads, reads = said.get("only_reads"), said.get("reads")
    if not isinstance(only_reads, bool) or not isinstance(reads, list):
        return None
    chosen = [{"name": str(r["name"]).strip(), "args": dict(r.get("args") or {}) if isinstance(r.get("args") or {}, dict) else {}}
              for r in reads if isinstance(r, dict) and str(r.get("name") or "").strip()]
    asks = str(said.get("asks") or "").strip()
    only_reads = only_reads or asks in TELLING_KINDS      # a judgment is told; a writer that finds more was asked for says so
    return ReadsChosen(only_reads, chosen[:most], asks if asks in KINDS_ASKED else "")
