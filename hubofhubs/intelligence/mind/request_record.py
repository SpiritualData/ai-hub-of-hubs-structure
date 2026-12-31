"""The one record of a request, from the person's words to the reply that is sent. Rules only; no model is called here.

A request goes through steps that read, act, write and check. When each step is handed its own summary of the others, what one of them found is lost on the way to the next. Here every
step is given the same record and adds to it:

* The person's words stay as they were written. ``meaning`` is added beside them and never stands in for them.
* What was read and done is kept as the receipts of the system that did it (``Receipt``), so who wrote something, when, whether a read failed and whether it gave only a part all
  reach the step that writes.
* Each version of the reply is kept with what was found wrong with it, and the one with the least against it is sent. A rewrite that is worse does not replace what it was meant to
  repair, and nothing is written into a reply after it was checked, since a later version is only ever another version.

``view`` is the one rendering of the record. A step that plans, writes or judges is given it whole. Standard library and the hub only."""
from __future__ import annotations

import re
from dataclasses import dataclass, replace
from typing import Any, List, Mapping, Optional, Sequence, Tuple

from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import SENTENCE_END
from hubofhubs.body.hands.system_operations.words import ALREADY_SO, DONE, FAILED, HANDED_ON, READS, REFUSED, UNKNOWN, WAITING, Receipt

#: What a finding is about. ``truth``: it says something the record does not hold, or that contradicts it. ``request``: something asked for, or said by the person, is not honoured.
#: ``form``: length, tone or layout. Any difference in the first two outweighs every difference in form.
TRUTH, REQUEST, FORM = "truth", "request", "form"
FINDINGS = (TRUTH, REQUEST, FORM)


@dataclass(frozen=True)
class Asked:
    """A request as it came in. ``conversation`` is what was said before it, oldest first, each with ``by`` and ``text``. ``attachments`` are only the ones that arrived.
    ``shared``: others read this conversation too. ``only_talk``: the person asked that nothing is changed for now.
    ``changes_wait``: the person's standing permission is that a change waits for their yes; otherwise it may be made at once.
    ``already_done``: (operation, inputs) of the changes an earlier, unfinished request made, which going on with it does not make again."""
    words: str
    person: str = ""
    subject: str = ""                                        # what it is about in the system's own terms, when that is known
    about: str = ""                                          # the same as a person names it
    conversation: Tuple[Mapping[str, Any], ...] = ()
    attachments: Tuple[Mapping[str, Any], ...] = ()
    now: str = ""
    added: Tuple[Mapping[str, Any], ...] = ()                # what the person said while the work ran, each with ``by`` and ``text``
    shared: bool = False
    only_talk: bool = False
    changes_wait: bool = False
    already_done: Tuple[Tuple[str, Mapping[str, Any]], ...] = ()
    specified: str = ""                                      # what is specified already that bears on this request, with how to use it


@dataclass(frozen=True)
class Finding:
    """One thing wrong with a version of the reply: ``about`` (one of ``FINDINGS``), ``why`` in a sentence, and the words of the reply it is about."""
    about: str
    why: str
    words: str = ""
    swaps: Tuple[Tuple[str, str], ...] = ()      # what mends it, when that is known to the word: words of the reply, each with what stands in their place
    sure: bool = False      # these words may go out whatever else is found, since nothing new comes in with them
    optional: bool = False      # nothing is wrong: the reply would only be better with it

    def __post_init__(self) -> None:
        if self.about not in FINDINGS:
            raise ValueError(f"a finding is about one of {', '.join(FINDINGS)}, not {self.about!r}")


@dataclass(frozen=True)
class Version:
    """One version of the reply and what was found. ``checked`` is False for one that no check has read, which is not the same as one with nothing wrong."""
    text: str
    findings: Tuple[Finding, ...] = ()
    checked: bool = False

    @property
    def rank(self) -> Tuple[int, int, int]:
        """Lower is better: a check that read it first, then what is untrue or unanswered, then form."""
        serious = sum(f.about != FORM for f in self.findings)
        return (0 if self.checked else 1, serious, len(self.findings) - serious)


@dataclass(frozen=True)
class RequestRecord:
    """What is known, done and said for one request. A step makes a new record with something added; nothing in it is replaced."""
    asked: Asked
    meaning: str = ""
    receipts: Tuple[Receipt, ...] = ()
    versions: Tuple[Version, ...] = ()
    since: int = 0                                           # how many versions were written before what waits beside the reply was put up anew
    open_to_change: Tuple[Receipt, ...] = ()                 # waiting changes that the step which writes the reply again may put up anew

    # ---- what the steps add ---------------------------------------------------------------------------------------------------------------------------------------------------

    def heard(self, turns: Sequence[Mapping[str, Any]]) -> RequestRecord:
        """With what the person said while the work ran."""
        return replace(self, asked=replace(self.asked, added=self.asked.added + tuple(turns))) if turns else self

    def meant(self, meaning: str) -> RequestRecord:
        """With what the words seem to mean, as last understood."""
        return replace(self, meaning=meaning) if meaning else self

    def received(self, receipts: Sequence[Receipt]) -> RequestRecord:
        """With what became of the calls just made."""
        return replace(self, receipts=self.receipts + tuple(receipts)) if receipts else self

    def version(self, text: str, findings: Optional[Sequence[Finding]] = None) -> RequestRecord:
        """With one more version of the reply. ``findings`` None means that nothing has checked it yet."""
        return replace(self, versions=self.versions + (Version(text, tuple(findings or ()), findings is not None),))

    # ---- what the steps ask of it ---------------------------------------------------------------------------------------------------------------------------------------------

    def said_by_person(self, words: str) -> bool:
        """Whether the person used these words in this request, or earlier in the conversation."""
        own = [self.asked.words] + [str(turn.get("text") or "") for turn in self.asked.added]
        own += [str(turn.get("text") or "") for turn in self.asked.conversation if self.asked.person and turn.get("by") == self.asked.person]
        wanted = plain_words(words)
        return bool(wanted) and any(f" {wanted} " in f" {plain_words(text)} " for text in own)

    def settled_change(self, operation: str, inputs: Mapping[str, Any]) -> bool:
        """Whether this change was already sent."""
        return any(r.operation == operation and r.effect != READS and dict(r.inputs) == dict(inputs) and r.state not in (REFUSED, FAILED) for r in self.receipts)

    def unanswered(self) -> bool:
        """Whether a change was sent and nobody knows whether it happened."""
        return any(r.effect != READS and r.state == UNKNOWN for r in self.receipts)

    def changed(self) -> List[Receipt]:
        """What the reply has to account for: every change made, already true, waiting for a yes or handed on."""
        return [r for r in self.receipts if r.effect != READS and r.state in (DONE, ALREADY_SO, WAITING, HANDED_ON)]

    def not_done(self) -> List[Receipt]:
        """Changes that were tried and did not happen, and for which no later call of the same operation succeeded."""
        return [r for i, r in enumerate(self.receipts) if r.effect != READS and r.state in (REFUSED, FAILED, UNKNOWN) and not self.succeeded_after(i)]

    def not_read(self) -> List[Receipt]:
        """Reads that could not be made, or gave only a part, and that no later read made good. A reply may not say "there is none" while one of these stands."""
        return [r for i, r in enumerate(self.receipts) if r.effect == READS and (r.state != DONE or r.partial) and not self.succeeded_after(i)]

    def succeeded_after(self, index: int) -> bool:
        tried = self.receipts[index]
        return any(r.operation == tried.operation and r.state in (DONE, ALREADY_SO, WAITING, HANDED_ON) and not r.partial for r in self.receipts[index + 1:])

    def standing(self) -> Tuple[Version, ...]:
        """The versions written beside what waits now."""
        return self.versions[self.since:]

    def reply(self) -> Optional[Version]:
        """The version to send: the one with the least against it, and the earlier of two that are equal, since a rewrite has to earn its place."""
        return min(self.standing() or self.versions, key=lambda v: v.rank) if self.versions else None

    # ---- what every step reads --------------------------------------------------------------------------------------------------------------------------------------------------

    def speaker(self, turn: Mapping[str, Any]) -> str:
        """Who said an earlier turn, with the person themselves named as such."""
        by = str(turn.get("by") or "unknown")
        return "the person" if self.asked.person and by == self.asked.person else by

    def said(self) -> str:
        """What was said, by whom and on what day, and nothing that was read: what decides whether a change was asked for."""
        return "\n\n".join(self.said_parts() + (["NOW\n" + self.asked.now] if self.asked.now else []))

    def said_parts(self) -> List[str]:
        parts = ["THE PERSON'S WORDS\n" + self.asked.words]
        if self.asked.added:
            parts.append("SAID SINCE\n" + "\n".join(str(turn.get("text") or "") for turn in self.asked.added))
        if self.asked.conversation:
            parts.append("SAID BEFORE\n" + "\n".join(f"{self.speaker(turn)}: {turn.get('text') or ''}" for turn in self.asked.conversation))
        return parts

    def view(self) -> str:
        """The record as text, whole. It is not cut here: a caller that has to stay within a size reads less, or asks for less, and says so in a receipt."""
        parts = self.said_parts()
        if self.meaning:
            parts.append("WHAT IT SEEMS TO MEAN (a reading of the person's words, which decide)\n" + self.meaning)
        if self.asked.about or self.asked.subject:
            parts.append("WHERE THEY ARE (context, which may not be what they mean)\n" + (self.asked.about or self.asked.subject))
        if self.asked.specified:
            parts.append(self.asked.specified)
        parts.append("ATTACHED\n" + ("\n".join(str(a.get("name") or a) for a in self.asked.attachments) if self.asked.attachments else "Nothing arrived with this message."))
        parts += [told(receipt) for receipt in self.receipts]
        if self.asked.now:
            parts.append("NOW\n" + self.asked.now)
        return "\n\n".join(parts)


def plain_words(text: str) -> str:
    """The words alone, in lower case, so that a comma or a curly quote does not make them different ones."""
    return " ".join(re.findall(r"\w+", text.lower()))


#: What a worker is told of a change the person sees beside its reply.
SHOWN_BESIDE = ("They see this beside your reply, and what is asked next, so repeat neither and don't ask the next question. When their message also asks or needs something else, "
                "your reply is the answer to that, in full, and nothing about this. Only when it holds nothing else, reply with exactly this sentence: {}")

#: What a worker is told of a change that waits for the person's yes.
WAITS_BESIDE = ("They see it in full with your reply: each item with its day and hour, and the button that carries it out. So your reply lists none of these items, names none of their days or hours again and "
                "does not explain the button. One sentence says what it does for them and why, and the rest of the reply is what only you can say: to the person, about what matters most.")


#: What a change may leave out of step: it is looked at, and only what does not fit any more is offered.
RAISES = ("Look at this before you reply: {} Name each one that no longer fits, say what it would become, and offer to change it. Change none of them yourself, except what is only proposed and still waits for their yes: "
          "correct that where it waits, never by proposing it again, and say what it holds now. If all of them still fit, say nothing about "
          "them.")


def plain_quotes(text: str) -> str:
    return text.translate({0x201c: '"', 0x201d: '"', 0x2018: "'", 0x2019: "'"})


#: What a receipt quotes: what was saved, and where.
QUOTED_PART = re.compile("\u201c([^\u201d]+)\u201d")
RETOLD_FROM = 2


def without_shown(receipts: Sequence[Receipt], text: str) -> str:
    """A reply without the sentences the person sees beside it already: the receipt's own, and one in other words, which names two or more of the parts a receipt quotes. One that says nothing else is
    those sentences, exactly as the receipts say them."""
    said = [r.said for r in receipts if r.shown and r.state == DONE and r.said]
    left = text
    for sentence in said:
        at = plain_quotes(left).find(plain_quotes(sentence))
        if at >= 0:
            left = left[:at].rstrip() + "\n\n" + left[at + len(sentence):].lstrip()
    for parts in ({plain_words(part) for part in QUOTED_PART.findall(sentence)} for sentence in said):
        retold = [one for line in left.split("\n") for one in SENTENCE_END.split(line) if one.strip() and sum(f" {part} " in f" {plain_words(one)} " for part in parts if part) >= RETOLD_FROM]
        for one in retold:
            left = left.replace(one, "", 1)
    if left == text:
        return text
    return re.sub(r"\n{3,}", "\n\n", "\n".join(line.rstrip() for line in left.split("\n"))).strip() or " ".join(said)


def told(receipt: Receipt) -> str:
    """One receipt as text: what was called, what became of it, and each passage with who wrote it and when."""
    if receipt.effect != READS:
        head = f"CHANGE {receipt.operation}: {receipt.state}"
    elif receipt.state == FAILED:
        head = f"READ {receipt.operation}: could not be read. This is not the same as finding nothing"
    else:
        head = f"READ {receipt.operation}: {receipt.state}"
        if receipt.partial:
            head += f", {len(receipt.passages)} of {receipt.total}. The rest was not read"
        elif receipt.state == DONE and not (receipt.passages or receipt.said or receipt.why):
            head += ", nothing found"
    asked = f'They asked for it with: "{receipt.words}"' if receipt.words else ""
    lines = [head] + [text for text in (asked, receipt.said, receipt.why, "missing: " + ", ".join(receipt.missing) if receipt.missing else "",
                                       SHOWN_BESIDE.format(receipt.said) if receipt.shown and receipt.state == DONE else "",
                                       WAITS_BESIDE if receipt.state == WAITING else "",
                                       RAISES.format(receipt.raises) if receipt.raises else "") if text]
    for passage in receipt.passages:
        source = [passage.where, f"written by {passage.written_by}" if passage.written_by else "writer not recorded",
                  f"about {passage.about}" if passage.about else "", f"written on {passage.written_on}" if passage.written_on else "",
                  f"reference {passage.reference}" if passage.reference else ""]
        lines.append("- [" + "; ".join(s for s in source if s) + "] " + passage.text)
    return "\n".join(lines)
