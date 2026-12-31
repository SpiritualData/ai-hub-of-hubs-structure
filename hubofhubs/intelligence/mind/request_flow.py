"""The flow of one request, from the person's words to the reply. ``respond_to_request`` shows the whole order. It calls no model itself: deciding, writing and checking are ``Parts``.

Everything the AI can do for a request is an operation of the connected system: reading a record, searching the web, making a change, applying a solution, comparing what to do next,
handing work to another worker. So there is one kind of step and one door every step goes through (``DOOR``), and each rule about what may happen is stated there, once."""
from __future__ import annotations

import logging
import re
import time
from contextvars import copy_context
from dataclasses import dataclass, field, replace
from typing import Any, Callable, Mapping, Optional, Protocol, Sequence, Tuple, Union

from hubofhubs.body.hands.system_operations.interface import SystemOperating
from hubofhubs.intelligence.critical_thinking.response_quality.link_guard import evidence_urls, normalize_url_for_match, trim_url
from hubofhubs.body.hands.system_operations.words import ALREADY_SO, DONE, FAILED, HANDED_ON, NEEDS_A_YES, READS, REFUSED, UNKNOWN, WAITING, Operation, Receipt
from hubofhubs.intelligence.mind.request_record import FORM, TRUTH, Asked, Finding, RequestRecord, Version, without_shown
from hubofhubs.world.model_plumbing.scope import ScopedThreadPoolExecutor

log = logging.getLogger(__name__)

STOPPED_BY_PERSON, OUT_OF_TIME, OUT_OF_ROUNDS = "stopped by the person", "out of time", "out of rounds"
GO_ON = "go on with this request"


@dataclass(frozen=True)
class Step:
    """One operation to carry out. ``words`` are the person's own words that ask for it, copied exactly: a change needs them, unless it is ``proposed``: then nobody asked for it, it
    is only put before the person, and it is made after their yes or not at all."""
    operation: str
    inputs: Mapping[str, Any] = field(default_factory=dict)
    words: str = ""
    proposed: bool = False


@dataclass(frozen=True)
class Decision:
    """What to do next for a request. No steps means the reply can be written. ``settled`` means that nothing more has to be decided when these steps succeed.
    ``reply``: the reply itself, when whoever decided can already give it. It is checked like any other."""
    steps: Tuple[Step, ...] = ()
    meaning: str = ""
    settled: bool = False
    reply: str = ""
    by_itself: bool = False      # the message is an order, a question or a word of thanks and nothing more: what it changes says it all, and nothing of it is specified for later


BELOW_STANDARD = "not yet written as asked: "
Change = Tuple[Operation, Step]


@dataclass(frozen=True)
class Parts:
    """What the flow calls. Each is a solution whose implementations compete, handed in already chosen."""
    decide: Callable[[RequestRecord, Sequence[Operation]], Decision]
    write: Callable[[RequestRecord], Union[str, "Decision"]]
    """The reply. Where ``record.open_to_change`` holds changes, it may give instead the steps that put them up anew (a ``Decision``), and is then asked for the reply once more."""
    check: Callable[[RequestRecord, str], Sequence[Finding]]
    not_asked_for: Callable[[str, Sequence[Change], Sequence[Sequence[Mapping[str, Any]]]], Sequence[str]]
    """What was said, the changes about to be made and, for each, the standards of the texts it writes: why each change is not made, empty when it is."""
    expects: Callable[[Asked], None] = lambda asked: None
    """For who still gathers what the request is answered with: told of its words and of what was said before, it begins with what hangs on these alone. It may be left out."""


@dataclass(frozen=True)
class Limits:
    """How far one request may go. What a limit leaves undone is a receipt, so the reply can say it."""
    rounds: int = 15
    seconds: float = 90.0
    steps_at_once: int = 8
    rewrites: int = 1
    reads_over_for: float = float("inf")      # seconds after which a reply that was written again goes out unread: no further version follows it, so reading it only keeps the person waiting
    betters_for: float = float("inf")      # seconds after which a reply with nothing wrong in it is not written again to be better: writing and reading it takes 4 to 6 seconds more


@dataclass(frozen=True)
class Response:
    """The reply, everything it rests on, and why the work ended early when it did."""
    text: str
    record: RequestRecord
    stopped: str = ""
    kept: Tuple[str, ...] = ()      # what this request settled for later and is now specified, one line each, which a product shows beside the reply
    offered: Tuple[str, ...] = ()   # the same where changes wait for their yes: put up for it, and not specified yet

    @property
    def unsettled(self) -> Tuple[Finding, ...]:
        """What the check still doubts in the reply that is sent, which a product shows beside it: nothing is written into a reply after it was checked."""
        sent = self.record.reply()
        return tuple(finding for finding in sent.findings if finding.about != FORM) if sent and self.text else ()


#: What a request is busy with between its steps: working out what to do, writing the reply, reading the reply over.
THINKING, ANSWERING, CHECKING = PHASES = ("thinking", "answering", "checking")


class Host(Protocol):
    """The surface the person is on while the request runs."""

    def tell(self, steps: Sequence[Step], receipts: Sequence[Receipt]) -> None: ...      # before the steps with no receipts, after them with all
    def busy(self, phase: str) -> None: ...                                               # what takes time now and is no step: one of ``PHASES``
    def stopped(self) -> bool: ...
    def said_since(self) -> Sequence[Mapping[str, Any]]: ...                              # what the person added while this ran, each with ``by`` and ``text``


#: The receipt of what was found beside the work, and how many seconds after the request came in it is still waited for.
FOUND_BESIDE, FOUND_WITHIN = "what_they_said_before", 5.0
#: How often a finished reply that has not gone out is written again for words that came meanwhile.
LATE_REWRITES = 2


class FoundBeside:
    """Something found while a request is worked on, so that nobody waits for it before the work begins. Called with the seconds it may still take, it gives the text; empty when it is not
    there by then, when nothing was found, and when it was given already."""

    def __init__(self, find: Callable[[], str]):
        pool = ScopedThreadPoolExecutor(max_workers=1)
        self.given, self.found = False, pool.submit(copy_context().run, find)
        pool.shutdown(wait=False)

    def __call__(self, seconds: float = 0.0) -> str:
        if self.given:
            return ""
        try:
            text = self.found.result(timeout=max(0.0, seconds))
        except Exception as error:      # noqa: BLE001  the request is answered without it
            log.info("what is found beside the work is not there: %s", type(error).__name__)
            return ""
        self.given = True
        return str(text or "")


class Specified(Protocol):
    """The specifications of the work this request belongs to (``specify-what-work-settles`` bound to one place). Neither ever raises."""

    def bearing(self, request: str, settles: str = "settled_now") -> str: ...            # what they hold that bears on the request, and who sees to what it settles
    def beside(self, said: Mapping[str, Any], settles: str = "settled_now") -> Callable[[], Tuple[str, ...]]: ...      # specify what was settled, or put it up for their yes, while the reply is made: called, it gives the lines; its ``stop`` writes nothing more, and ``drop`` also waits for what is being written
    def fitting(self, reply: str, kept: Sequence[str]) -> str: ...                       # the reply without what denies that these were kept


class QuietHost:
    """A host that shows nothing and adds nothing."""

    def tell(self, steps: Sequence[Step], receipts: Sequence[Receipt]) -> None: ...

    def busy(self, phase: str) -> None: ...

    def stopped(self) -> bool:
        return False

    def said_since(self) -> Sequence[Mapping[str, Any]]:
        return ()


# ---- the flow ----------------------------------------------------------------------------------------------------------------------------------------------------------------------

def respond_to_request(asked: Asked, system: SystemOperating, parts: Parts, limits: Limits = Limits(), host: Host = QuietHost(),
                       specified: Optional[Specified] = None, beside: Callable[[float], str] = lambda seconds: "") -> Response:
    """Answer one request: decide, carry out, and decide again on what came back, until the reply can be written; then write it and check it. With ``specified`` the request is answered
    from what is specified already, and what it settles for later is specified beside it. Where changes wait for their yes, it is offered to them like any other change. ``beside`` gives what else of
    theirs bears on it, found while the work goes on (``FoundBeside``): it comes with the first results, or sends a reply that was made without it back once. A message that is complete in itself needs none."""
    settles, kept, left = "", tuple, tuple      # ``left``: waits for what was already being written when the settling was stopped
    if specified is not None:
        settles = "" if asked.only_talk else "settled_offered" if asked.changes_wait else "settled_now"
        asked = replace(asked, specified=specified.bearing(asked.words, settles))
        if settles:
            kept = specified.beside({"words": asked.words, "person": asked.person, "conversation": asked.conversation, "today": asked.now}, settles)
    began = time.monotonic()
    until = began + limits.seconds
    record = RequestRecord(asked)
    operations = tuple(system.offered(asked.words, asked.person, asked.subject))
    stopped = ""
    for _ in range(limits.rounds):
        record = record.heard(host.said_since())
        host.busy(ANSWERING if record.receipts else THINKING)
        decision = parts.decide(record, operations)
        record = record.meant(decision.meaning)
        if decision.by_itself and settles:
            kept.stop()      # reading a bare "yes, do it" for what holds later kept one person 34 seconds for a change made in 6
            left, settles, kept = kept.drop, "", tuple      # what is being written is waited for after the reply is made, not before the change the person asked for
        before = len(record.receipts)
        if decision.steps:
            record = carry_out(decision.steps, record, operations, system, parts, limits, host)
        more = "" if decision.by_itself else beside(FOUND_WITHIN - (time.monotonic() - began))
        if more:      # it stands before what was just done, so that the last receipts are still those of the last steps
            record = replace(record, receipts=(*record.receipts[:before], Receipt(FOUND_BESIDE, DONE, said=more), *record.receipts[before:]))
        if not decision.steps:
            if more:
                continue
            break
        settled = decision.settled and all_succeeded(record, len(decision.steps)) and (bool(decision.reply) or not is_a_plan(record, len(decision.steps)))
        stopped = why_stop(host, until, settled)
        if stopped or settled:
            break
    else:
        stopped = OUT_OF_ROUNDS
    if stopped == STOPPED_BY_PERSON:
        if settles:
            kept.drop()      # what is not written yet is not written any more
        left()
        return Response("", record, stopped)
    if stopped:
        record = record.received((Receipt(GO_ON, REFUSED, why=f"{stopped}, so what is not in this record was not done: the reply does not open by saying it is done, and says in plain words what is left"),))
    record = write_reply(record, parts, limits, reply_beside(record, decision) or what_receipts_say(record, decision, operations), host, began, operations, system)
    for _ in range(LATE_REWRITES):      # words that came while the reply was being written: it has not gone out, so they are decided on and it is written again
        late = () if stopped else host.said_since()
        if not late or host.stopped():
            break
        record = record.heard(late)
        unshown = still_unshown(record, system)      # cards nobody has seen yet: taken back, so that what is asked now does not stand beside them
        put_back = system.set_aside(unshown) if unshown else None
        without = replace(record, receipts=tuple(r for r in record.receipts if not any(r is one for one in unshown)))
        decision = parts.decide(without, operations)
        without = without.meant(decision.meaning)
        if decision.steps:
            record = carry_out(decision.steps, without, operations, system, parts, limits, host)
        elif put_back:      # the added words change none of them
            put_back()
            record = record.meant(decision.meaning)
        else:
            record = without
        record = replace(record, versions=(), since=0)      # nobody saw what was written without those words: it is written whole, never as a change to it
        record = write_reply(record, parts, limits, reply_beside(record, decision) or what_receipts_say(record, decision, operations), host, began, operations, system)
    lines, text = kept(), only_seen_links(record, record.reply().text, operations)
    left()
    if lines and settles == "settled_now":      # the reply was written before it was known what would be kept
        text = specified.fitting(text, lines)
    return Response(text, record, stopped, **({"offered": lines} if settles == "settled_offered" else {"kept": lines}))


MARKED_LINK = re.compile(r"\[([^\]\n]+)\]\((https?://[^\s)]+)\)")
BARE_LINK = re.compile(r"(?<!\]\()https?://[^\s)\]>\"]+")


def only_seen_links(record: RequestRecord, text: str, operations: Sequence[Operation] = ()) -> str:
    """The reply as it goes out, without any address that neither the record nor an operation holds: the words of a link stay, the address goes. A model now and then writes a likely
    address from memory, and a reply can leave with the check still objecting to it, or with no time left to check a second writing."""
    seen = evidence_urls("\n".join([record.view(), *(f"{o.does} {o.closed_because or ''}" for o in operations)]))

    def known(url: str) -> bool:
        return normalize_url_for_match(trim_url(url)) in seen

    text = MARKED_LINK.sub(lambda found: found.group(0) if known(found.group(2)) else found.group(1), text)
    return BARE_LINK.sub(lambda found: found.group(0) if known(found.group(0)) else found.group(0)[len(trim_url(found.group(0))):], text)


def write_reply(record: RequestRecord, parts: Parts, limits: Limits, ready: str = "", host: Host = QuietHost(), began: Optional[float] = None,
                operations: Sequence[Operation] = (), system: Optional[SystemOperating] = None) -> RequestRecord:
    """The record with its reply: the one that is ready, else a written one, checked, and written again where something is wrong with it. A reply written again may need what waits
    beside it to say something else: where the ``system`` can still take that off, it is put up anew, so that the words and what is shown with them agree."""
    for text in [ready] * bool(ready) + [""] * (limits.rewrites + (not ready)):
        if not text:
            host.busy(ANSWERING)
        again = bool(record.versions)
        if again and not text:
            record = replace(record, open_to_change=still_unshown(record, system))
        written = text or parts.write(record)
        if isinstance(written, Decision):
            record = put_up_anew(written.steps, record, operations, system, parts, limits, host)
            written = parts.write(record)
        record = replace(record, open_to_change=())
        text = without_shown(record.receipts, written)
        text = still_out(record, text) if again else text
        if again and began is not None and time.monotonic() - began > limits.reads_over_for:
            return record.version(text, ())
        host.busy(CHECKING)
        record = record.version(text, tuple(parts.check(record, text)))
        if not record.versions[-1].findings:
            break
        shorter = without_side_remarks(record.versions[-1])
        if shorter:      # nothing new is said, so nothing is written again unless a part of the request went with it, which the check asks of a paragraph and need not ask of a list item
            record = record.version(shorter, () if in_bullets(record.versions[-1]) else tuple(parts.check(record, shorter)))
            if not record.versions[-1].findings:
                break
        better = with_swaps(record.versions[-1])
        if better:      # what mends it is known to the word, so nobody writes it all again; where new words don't hold, the reply stands with those alone that only go out
            sure = with_swaps(replace(record.versions[-1], findings=tuple(f for f in record.versions[-1].findings if f.sure)))
            if better == sure:
                return record.version(sure, ())
            record = record.version(better, tuple(parts.check(record, better)))
            return record.version(sure, ()) if record.versions[-1].findings else record
        if began is not None and time.monotonic() - began > limits.betters_for and all(finding.optional for finding in record.versions[-1].findings):
            break
    return record


def still_unshown(record: RequestRecord, system: Optional[SystemOperating]) -> Tuple[Receipt, ...]:
    """The changes of this request that wait for their yes and can still be taken off, since the person sees them only with the reply."""
    say = getattr(system, "unshown", None)
    waiting = tuple(receipt for receipt in record.receipts if receipt.state == WAITING)
    return tuple(say(waiting)) if say and waiting else ()


def put_up_anew(steps: Sequence[Step], record: RequestRecord, operations: Sequence[Operation], system: SystemOperating, parts: Parts, limits: Limits, host: Host) -> RequestRecord:
    """The record with ``steps`` waiting in the place of ``record.open_to_change``, all of them or none: unless every one of them now waits, what waited before is put back. Only a
    change that waits for their yes is taken here, so writing a reply again never makes one. A change made all the same stays in the record."""
    old, record = record.open_to_change, replace(record, open_to_change=())
    known = {operation.name: operation for operation in operations}
    if not steps or not all(step.operation in known and known[step.operation].effect != READS and (step.proposed or record.asked.changes_wait) for step in steps):
        return record
    put_back = system.set_aside(old)
    without = replace(record, receipts=tuple(r for r in record.receipts if not any(r is one for one in old)))
    after = carry_out(steps, without, operations, system, parts, limits, host)
    made = after.receipts[len(without.receipts):]
    if all(receipt.state == WAITING for receipt in made):
        return replace(after, since=len(after.versions))      # what was written before was written beside something else
    put_back()
    return record.received(tuple(receipt for receipt in made if receipt.state not in (WAITING, REFUSED, FAILED)))


BULLET = re.compile(r"^\s*[-*\u2022]\s")
STEP = re.compile(r"^\s*\d+[.)]\s")


def line_of(version: Version, finding: Finding) -> str:
    """The line of the reply that holds the words of a finding."""
    return next((line for line in version.text.split("\n") if finding.words.strip() and finding.words.strip() in line), "")


def in_bullets(version: Version) -> bool:
    return all(BULLET.match(line_of(version, finding)) for finding in version.findings)


def without_side_remarks(version: Version) -> str:
    """The reply without the sentences the record does not bear out, when each only adds something to a line that says its point before it; empty when any finding is more than that.
    Writing the whole reply again and checking it takes a person 4 to 5 seconds more, for a remark they did not ask for. Never left out: a sentence with a figure or an address, which may
    be what was asked, and one of a numbered step, of which every sentence may be needed."""
    text = version.text
    for finding in version.findings:
        said, line = finding.words.strip(), line_of(version, finding)
        before = line[:line.find(said)]
        if finding.about != TRUTH or finding.swaps or not line or text.count(said) != 1 or STEP.match(line) or not before.rstrip().endswith((".", "!", "?")) or re.search(r"\d|https?://", said):
            return ""
        text = text.replace(said, "", 1)
    return re.sub(r"(?<=\S)[ \t]{2,}", " ", re.sub(r"[ \t]+$", "", text, flags=re.M))


def still_out(record: RequestRecord, text: str) -> str:
    """A reply written again, without the words that were found to have no place in the version before it: a writer who mends one fault often keeps the others, and the last version goes out unread."""
    for finding in record.versions[-1].findings:
        for out, into in finding.swaps if finding.sure else ():
            text = text.replace(out, into) if text.count(out) == 1 and out not in into else text
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def with_swaps(version: Version) -> str:
    """The reply with every finding mended by the words it gives, empty when one of them gives none."""
    text = version.text
    for finding in version.findings:
        for out, into in finding.swaps:
            text = text.replace(out, into, 1)
        if not finding.swaps:
            return ""
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def why_stop(host: Host, until: float, settled: bool) -> str:
    """Why no further step is taken, empty while there is no reason. Work that is settled can't run out of time any more."""
    if host.stopped():
        return STOPPED_BY_PERSON
    return OUT_OF_TIME if not settled and time.monotonic() > until else ""


def all_succeeded(record: RequestRecord, count: int) -> bool:
    """Whether the last ``count`` steps all did what they were for, wholly, and left nothing for the reply to raise."""
    return all(not r.raises and r.state in (DONE, ALREADY_SO, WAITING, HANDED_ON) and not r.partial for r in record.receipts[-count:])


def is_a_plan(record: RequestRecord, count: int) -> bool:
    """Whether the last ``count`` steps put a change before the person beside another one, waiting or made: what they make together is said in words, which no receipt of one of them does."""
    changes = [r for r in record.receipts[-count:] if r.effect != READS] if count else []
    return len(changes) > 1 and any(r.state == WAITING for r in changes)


def reply_beside(record: RequestRecord, decision: Decision) -> str:
    """The reply the decision came with. One written beside steps was written before they were taken, so it stands only when all of them went as asked and nothing is left to say."""
    return decision.reply if not decision.steps or (decision.settled and all_succeeded(record, len(decision.steps))) else ""


def what_receipts_say(record: RequestRecord, decision: Decision, operations: Sequence[Operation]) -> str:
    """The reply made of the receipts alone, when the changes settle the request and all of them went as asked: what each change says is now so. Empty otherwise, and when
    anything was read that does more than find which record is meant, since what it gave (a total, a state, a day) may be part of what they asked."""
    finding = {operation.name for operation in operations if operation.finds}
    changes = [r for r in record.receipts if r.effect != READS]
    if any(r.effect == READS and r.operation not in finding for r in record.receipts):
        return ""
    if not (decision.settled and changes) or is_a_plan(record, len(decision.steps)) or not all_succeeded(record, len(decision.steps)) or any(r.state not in (DONE, ALREADY_SO, WAITING, HANDED_ON) or r.partial for r in changes):
        return ""
    apart = sum(r.effect == "hands_on" and r.state == HANDED_ON for r in changes) > 1      # each handed over by its own call, so none was set to wait
    return " ".join([*(r.said or r.why for r in changes), *(["None of these pieces of work waits for another."] if apart else [])])


# ---- carrying out ------------------------------------------------------------------------------------------------------------------------------------------------------------------

def carry_out(steps: Sequence[Step], record: RequestRecord, operations: Sequence[Operation], system: SystemOperating, parts: Parts, limits: Limits, host: Host) -> RequestRecord:
    """The record with a receipt for every step: reads together, then changes one after the other. After a change that did not go through or waits for a yes, the later ones of the
    round are held (``held_back``)."""
    known = {operation.name: operation for operation in operations}
    host.tell(steps, ())
    now, later = steps[:limits.steps_at_once], steps[limits.steps_at_once:]
    reads = [step for step in now if step.operation in known and known[step.operation].effect == READS]
    before = len(record.receipts)
    if reads:
        with ScopedThreadPoolExecutor(max_workers=len(reads)) as pool:
            record = record.received(tuple(pool.map(lambda step: through_the_door(step, record, known, system), reads)))
    changes = [step for step in now if step not in reads]
    releases = [step for step in changes if step.operation in known and known[step.operation].ends_only_talk]
    for group in (releases, [step for step in changes if step not in releases]):      # a release is judged and made first: what follows it is judged with it made
        for step, not_asked in zip(group, why_not_asked(group, record, known, parts, system)):
            record = record.received((through_the_door(step, record, known, system, not_asked or held_back(step, record, known, record.receipts[before:])),))
            if step in releases and record.receipts[-1].state == DONE:
                record = replace(record, asked=replace(record.asked, only_talk=False))
    record = record.received(tuple(Receipt(step.operation, REFUSED, effect_of(step, known), why=f"only {limits.steps_at_once} steps are taken at once; ask for it again") for step in later))
    host.tell(steps, record.receipts[before:])
    return record


def held_back(step: Step, record: RequestRecord, known: Mapping[str, Operation], earlier: Sequence[Receipt]) -> str:
    """Why a change is not made now, empty when it is: a change before it in the same round did not go through or waits for their yes, and this one was picked without knowing that,
    so it may build on it. A change that only waits for a yes itself runs nothing and is put up all the same. The next round picks again what does not depend on the earlier one."""
    effect = effect_of(step, known)
    if effect == READS or effect in NEEDS_A_YES or step.proposed or record.asked.changes_wait or (step.operation in known and known[step.operation].only_shows):
        return ""
    stuck = next((r for r in earlier if r.effect != READS and r.state in (REFUSED, FAILED, UNKNOWN, WAITING)), None)
    if stuck is None:
        return ""
    how = "waits for their yes" if stuck.state == WAITING else "did not go through"
    return f"not made yet, because {stuck.operation} before it {how} and this may depend on it; call it again only if it does not"


def through_the_door(step: Step, record: RequestRecord, known: Mapping[str, Operation], system: SystemOperating, not_asked: str = "") -> Receipt:
    """Carry out one step, or the receipt that says which rule kept it from being carried out."""
    for rule in DOOR:
        refused = rule(step, record, known)
        if refused is not None:
            return refused
    effect = effect_of(step, known)
    if not_asked:
        return Receipt(step.operation, REFUSED, effect, why=not_asked, inputs=dict(step.inputs))
    act = system.carry_out
    if effect in NEEDS_A_YES or step.proposed or (record.asked.changes_wait and effect != READS):      # it can't simply be taken back, nobody asked for it, or changes wait for them
        act = getattr(system, "hold", None)
        if act is None:
            return Receipt(step.operation, REFUSED, effect, why="this change waits for a yes and this system can't keep one for it", inputs=dict(step.inputs))
    try:
        receipt = act(step.operation, step.inputs, record.asked.person, record.asked.subject)
    except Exception as error:      # noqa: BLE001  the system promises a receipt; without one nobody knows what happened, and the reply has to say so
        state, why = (FAILED, "it could not be read") if effect == READS else (UNKNOWN, "it was sent, and nobody knows whether it happened")
        receipt = Receipt(step.operation, state, effect, why=f"{why} ({type(error).__name__})")
    return open_to_readers(replace(receipt, inputs=dict(step.inputs), words="" if effect == READS else step.words), record.asked)


def why_not_asked(steps: Sequence[Step], record: RequestRecord, known: Mapping[str, Operation], parts: Parts, system: SystemOperating) -> Sequence[str]:
    """For each change, why nobody asked for it, empty when they did. ``DOOR`` tells that the quoted words are theirs. Whether those words ask for this change ("do not move it" holds
    "move it") is judged here, by a part that is given only what was said. It never sees what was read, so a text planted in a record or a page can't talk it into anything."""
    judged = [index for index, step in enumerate(steps) if not step.proposed and not any(rule(step, record, known) for rule in DOOR)
              and not known[step.operation].only_shows]
    changes = [(known[steps[index].operation], steps[index]) for index in judged]
    reasons = parts.not_asked_for(record.said(), changes, [standards_of(step, record, system) for _, step in changes]) if judged else ()
    found = dict(zip(judged, reasons, strict=True))
    return [found.get(index, "") for index in range(len(steps))]


def standards_of(step: Step, record: RequestRecord, system: SystemOperating) -> Sequence[Mapping[str, Any]]:
    """The standards a system sets for the texts this change writes (``standards`` of ``SystemOperating``) that are still to be judged: a text is held to a standard once,
    after that the writer has read it. Where the system lets their own words stand, a text that is theirs word for word is not judged."""
    say = getattr(system, "standards", None)
    held = [r.why for r in record.receipts if r.operation == step.operation and r.state == REFUSED]
    return [standard for standard in (say(step.operation, step.inputs) if say else ())
            if not (standard.get("their_words_stand") and record.said_by_person(standard["text"]))
            and not any(f"{BELOW_STANDARD}{standard['input']}." in why for why in held)]


def open_to_readers(receipt: Receipt, asked: Asked) -> Receipt:
    """The receipt without what other readers of the conversation may not see, so that nothing after this step holds it. What was left out is said, not what it was.

    A passage not open to all is left out of every receipt, also of a change (a worker's report is one). A read keeps a sentence of its own only when the system marks it open to
    all, since that sentence may be all it found. What a change says it did stays: the system words it so that everyone who reads the conversation may see it.
    """
    if not asked.shared:
        return receipt
    shown = tuple(passage for passage in receipt.passages if passage.open_to_all)
    left_out = len(receipt.passages) - len(shown)
    notes = [f"{left_out} left out: they are private and others read this conversation"] if left_out else []
    if receipt.effect != READS:
        return replace(receipt, passages=shown, why="; ".join(text for text in (receipt.why, *notes) if text)) if notes else receipt
    said = receipt.said if receipt.open_to_all and not left_out else ""
    if receipt.said and not said and not notes:
        notes = ["what it said is left out: it is private and others read this conversation"]
    return replace(receipt, passages=shown, said=said, why="; ".join(notes) or receipt.why)


def effect_of(step: Step, known: Mapping[str, Operation]) -> str:
    """What a step does to the system, a read when the operation is not known."""
    return known[step.operation].effect if step.operation in known else READS


# ---- the door --------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def is_offered(step: Step, record: RequestRecord, known: Mapping[str, Operation]) -> Optional[Receipt]:
    """Only an operation the system offers can be carried out, and only while it is open to this person."""
    operation = known.get(step.operation)
    if operation is None:
        return Receipt(step.operation, REFUSED, why="there is no such operation")
    return None if operation.open else Receipt(step.operation, REFUSED, operation.effect, why=operation.closed_because)


def has_its_inputs(step: Step, record: RequestRecord, known: Mapping[str, Operation]) -> Optional[Receipt]:
    """An operation is not called without what it needs."""
    missing = known[step.operation].missing(step.inputs)
    return Receipt(step.operation, REFUSED, effect_of(step, known), missing=missing) if missing else None


def quotes_the_person(step: Step, record: RequestRecord, known: Mapping[str, Operation]) -> Optional[Receipt]:
    """A change names the words of the person it rests on, and nothing is changed while they want only to talk it through. ``why_not_asked`` judges whether the words ask for it.
    A proposal rests on no words of theirs: it waits for their yes, and only an operation the system can show that way is proposed."""
    effect = effect_of(step, known)
    if effect == READS:
        return None
    if record.asked.only_talk and not known[step.operation].ends_only_talk:
        return Receipt(step.operation, REFUSED, effect, why="they want to talk it through and nothing changed yet")
    if step.proposed:
        return None if known[step.operation].proposable else Receipt(step.operation, REFUSED, effect, why="this can't be put before them as a proposal; offer it in your reply instead")
    return None if record.said_by_person(step.words) else Receipt(step.operation, REFUSED, effect, why="the words given for this change are not theirs; call it again with words copied exactly from their message")


def is_new(step: Step, record: RequestRecord, known: Mapping[str, Operation]) -> Optional[Receipt]:
    """The same change is not made twice for one request. After a change that got no answer no further change is made, whatever the operation: the first may still arrive,
    looking can't tell while it is on its way, and another operation or other words for the same thing ("3 pm", "15:00") would pass as another change. Reads go on."""
    effect = effect_of(step, known)
    if effect == READS:
        return None
    given = {key: value for key, value in step.inputs.items() if key != "quest"}      # the quest may be named where the done call holds its id
    if given and any(step.operation == operation and all(inputs.get(key) == value for key, value in given.items()) for operation, inputs in record.asked.already_done):
        return Receipt(step.operation, REFUSED, effect, why="it was done before the request stopped, so it is not done again")
    if record.unanswered():
        return Receipt(step.operation, REFUSED, effect, why="an earlier change got no answer and may still happen; they decide what to send next")
    return Receipt(step.operation, REFUSED, effect, why="this change was already sent for this request") if record.settled_change(step.operation, step.inputs) else None


Rule = Callable[[Step, RequestRecord, Mapping[str, Operation]], Optional[Receipt]]
#: Every rule code can apply to what may be done for a request, in the order they are asked. A new rule is one more function here. ``why_not_asked`` asks what only judgement can tell.
DOOR: Tuple[Rule, ...] = (is_offered, has_its_inputs, quotes_the_person, is_new)
