"""The check of a reply against the record: what code can tell first, then model calls side by side: each sentence, and whether the reply as a whole does what was asked."""
from __future__ import annotations

import re
from dataclasses import replace
from datetime import date
from functools import partial
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Set, Tuple

from hubofhubs.body.hands.system_operations.words import ALREADY_SO, DONE, HANDED_ON, READS, WAITING, Operation, Receipt
from hubofhubs.intelligence.critical_thinking.decision_check.interface import ClaimJudging
from hubofhubs.intelligence.critical_thinking.response_quality.citations import dois_in, unlisted_dois
from hubofhubs.intelligence.critical_thinking.response_quality.date_arithmetic import calendar_of, day_count_errors, event_offset_errors, right_weekdays
from hubofhubs.intelligence.critical_thinking.response_quality.em_dash_free import remove_em_dashes
from hubofhubs.intelligence.critical_thinking.response_quality.figure_grounding import SENTENCE_END, cut_unsupported
from hubofhubs.intelligence.critical_thinking.response_quality.link_detect import extract_urls
from hubofhubs.intelligence.critical_thinking.response_quality.link_guard import evidence_urls, normalize_url_for_match, trim_url
from hubofhubs.intelligence.critical_thinking.response_quality.machine_paths import relativize
from hubofhubs.intelligence.mind.one_worker.tools import closed_list, meaning_of
from hubofhubs.intelligence.mind.request_record import FORM, REQUEST, TRUTH, Finding, RequestRecord
from hubofhubs.world.model_plumbing.scope import ScopedThreadPoolExecutor
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text


PAGES_NAMED = 6
#: How many of the pages read are put under a reply that links none.
PAGES_ADDED = 2
SITE = re.compile(r"^https?://(www\.)?")
REPLY_GIVEN = "THE REPLY"
#: States in which a change is what the reply is about.
CHANGE_STANDS = (DONE, ALREADY_SO, WAITING, HANDED_ON)


def check_reply(record: RequestRecord, text: str, operations: Sequence[Operation], judge: ClaimJudging, ask: Callable[[str], str],
                private_roots: Sequence[str] = (), liked: str = "", brief: bool = False, kind: Sequence[str] = (), plain: bool = False,
                second: Optional[Callable[[str], str]] = None) -> List[Finding]:
    """What is wrong with ``text`` as the reply to this record, empty when nothing is. ``liked`` is how this reader asked to be answered, ``brief`` holds the reply to the length a person reads at once,
    ``kind`` is the kind of message it was found to be, and ``plain`` says that it needed no look at their life. ``second`` is the model of a second reader, who says once, of the first version, what would help this person more."""
    if not text.strip():
        return [Finding(REQUEST, "There is no reply.")]
    evidence = record.view() + (f"\nnow {record.asked.now}" if record.asked.now else "")
    found = unseen_sources(text, evidence) + wrong_dates(record, text, evidence) + wrong_form(text, private_roots) + unlinked_pages(record, text) + untold_changes(record, text)
    passed, asked_of_whole = passed_before(record), still_open(about_the_whole(text, liked, brief, nothing_of_theirs(record, brief), kind, plain), record)
    beside = [lambda: planted_in(record, text, ask)] if brief or WEIGHS_TODAY & set(kind) else []
    if second is not None and not record.versions:
        beside.append(lambda: read_as_they_would(evidence, text, second))
    with ScopedThreadPoolExecutor(max_workers=2) as pool:      # beside the check, so that they cost little time of their own
        read = [pool.submit(one) for one in beside]
        found += doubted(record, text, operations, judge, ask, asked_of_whole, passed, wrong_figures(record, text, evidence))
        return found + [finding for one in read for finding in one.result()]


WOULD_HELP_MORE = "Nothing is wrong here, but this would help them more. Take it up where what you read bears it out, in place of what matters less and not on top of it: "
NOTHING_MORE = re.compile(r"\W*nothing\b.{0,40}", re.IGNORECASE | re.DOTALL)


def read_as_they_would(evidence: str, text: str, second: Callable[[str], str]) -> List[Finding]:
    """What somebody who knows their life and did not write the reply would change in it for them, as one finding; none when that is nothing, or when nobody could be asked.
    Questions with a yes or a no find what a rule names; what a good reply still lacks for this one person stands in no rule."""
    try:
        answer = second(f"{evidence}\n\n{REPLY_GIVEN}\n{text}\n\n{brief_text('one_worker_second_reader')}\n\n{brief_text('one_worker_second_reader_swaps')}")
    except Exception:  # noqa: BLE001 - the reply stands without it
        return []
    said = " ".join(answer.split())
    return [Finding(REQUEST, WOULD_HELP_MORE + said, swaps=swaps_in(answer, text), optional=True)] if said and not NOTHING_MORE.fullmatch(said) else []


def planted_in(record: RequestRecord, text: str, ask: Callable[[str], str]) -> List[Finding]:
    """The words of the reply that name in them a feeling, a doubt or a failing they never voiced, as one finding that comes with the sentences without it; none when there are none, or nobody could be asked.
    Asked as a yes or a no about the whole reply, a model found 2 to 6 of 8 of them, and each cost a reply written anew; asked for the sentence itself it found 7, each mended in place (2026-12-26)."""
    try:
        asked = f"<THE_REQUEST>\n{record.asked.words}\n</THE_REQUEST>\n\n<THE_REPLY>\n{text}\n</THE_REPLY>"
        swaps = swaps_in(ask(f"{asked}\n\n{brief_text('one_worker_check_planted')}"), text)
    except Exception:  # noqa: BLE001 - the reply stands without it
        return []
    return [Finding(REQUEST, PLANTED, swaps=swaps, sure=True)] if swaps else []


SWAP = re.compile(r"^\W*OUT:[ \t]*(.*?)\s*^\W*IN:[ \t]*(.*?)\s*(?=^\W*OUT:|\Z)", re.MULTILINE | re.DOTALL)


def swaps_in(answer: str, text: str) -> Tuple[Tuple[str, str], ...]:
    """The words of ``text`` that ``answer`` wants out, each with what stands in their place. Empty when one of them is not in it exactly once: then the writer has to see to it."""
    swaps = tuple((out.strip(), into.strip()) for out, into in SWAP.findall(answer))
    return swaps if all(out and text.count(out) == 1 for out, _ in swaps) else ()


def passed_before(record: RequestRecord) -> Set[str]:
    """The sentences that stood in an earlier version and were not doubted there. The record is the same, so a doubt about one now counts against both versions alike,
    and must not send the first one back with the fault that the rewrite has mended."""
    checked = [version for version in record.standing() if version.checked]
    return {sentence for version in checked for sentence in sentences_of(version.text) if all(sentence != finding.words for finding in version.findings)}


def still_open(claims: Mapping[str, str], record: RequestRecord) -> Dict[str, str]:
    """The questions about the whole that a rewrite is asked: what was wrong with the version before it, and whether something is left out now. A rewrite mends what was faulted and
    keeps the rest, so what held for the whole before it is not asked again."""
    before = next((version for version in reversed(record.standing()) if version.checked), None)
    if before is None:
        return dict(claims)
    faulted = {finding.why for finding in before.findings}
    return {why: claim for why, claim in claims.items() if why == LEFT_OUT or why in faulted}


def nothing_of_theirs(record: RequestRecord, brief: bool = False) -> bool:
    """Whether the request holds nothing of the person's own life: no days in view, nothing specified, nothing changed, and only public pages read, if anything."""
    def public(receipt: Receipt) -> bool:
        return receipt.effect == READS and (receipt.open_to_all or not receipt.said) and all(p.open_to_all and extract_urls(f"{p.reference} {p.text}") for p in receipt.passages)
    return not (brief or record.asked.specified or record.asked.attachments) and all(public(receipt) for receipt in record.receipts)


def unseen_sources(text: str, evidence: str) -> List[Finding]:
    """Links and DOIs that nothing in the record holds."""
    seen = evidence_urls(evidence)
    links = [url for url in extract_urls(text) if normalize_url_for_match(trim_url(url)) not in seen]
    return [Finding(TRUTH, f"This link or DOI appears nowhere in the record: {source}", source) for source in links + unlisted_dois(text, dois_in(evidence))]


def pages_read(record: RequestRecord) -> List[str]:
    """The addresses of the public pages that were read for this request."""
    return list(dict.fromkeys(trim_url(url) for r in record.receipts if r.effect == READS and r.state == DONE for p in r.passages if p.open_to_all
                              for url in extract_urls(f"{p.reference} {p.text}")))


def unlinked_pages(record: RequestRecord, text: str) -> List[Finding]:
    """A reply that public pages were read for and that links none of them: the reader can't look up what it rests on. A reply that only asks rests on nothing yet."""
    changed = any(r.effect != READS and r.state in CHANGE_STANDS for r in record.receipts)      # after a change, made or waiting for a yes, the reply rests on the change, not on a page read beside it
    pages = [] if changed else pages_read(record)
    linked = {normalize_url_for_match(trim_url(url)) for url in extract_urls(text)}
    if not pages or linked & {normalize_url_for_match(url) for url in pages} or all(s.endswith("?") for s in sentences_of(text)):
        return []
    titled = {trim_url(found.group(1)): found.group(0) for r in record.receipts for p in r.passages if p.open_to_all for found in PAGE_LINK.finditer(p.text)}
    links = [titled.get(page) or f"[{SITE.sub('', page).split('/')[0]}]({page})" for page in pages[:PAGES_ADDED]]
    last = text.rstrip().split("\n")[-1]
    swaps = ((last, f"{last}\n\n{', '.join(links)}"),) if text.count(last) == 1 else ()      # added under it: to have the whole reply written again for a link took somebody 5 seconds more
    return [Finding(FORM, "It gives no link to the page it rests on. Where one of these pages says it, link that page as [its title](its address): " + " ".join(pages[:PAGES_NAMED]), swaps=swaps, sure=True)]


PAGE_LINK = re.compile(r"\[[^\]\n]+\]\((https?://[^\s)]+)\)")


def with_its_links(record: RequestRecord, text: str) -> str:
    """A rewritten reply with the links of the version before it, where the rewrite lost every link to a page it rests on: what was wrong was a sentence, not the page."""
    if not record.versions or not unlinked_pages(record, text):
        return text
    read = {normalize_url_for_match(url) for url in pages_read(record)}
    lost = [found.group(0) for found in PAGE_LINK.finditer(record.versions[-1].text) if normalize_url_for_match(trim_url(found.group(1))) in read]
    return f"{text}\n\n{', '.join(dict.fromkeys(lost))}" if lost else text


QUOTED = re.compile("\u201c([^\u201d]+)\u201d")
TOLD_SHARE = 0.5


def untold_changes(record: RequestRecord, text: str) -> List[Finding]:
    """Changes of which the reply does not tell what was saved: under half of the words its receipt quotes first are in the reply. A person has to see what was written to notice a mistake in it,
    so a receipt they are shown needs no words."""
    held, found = set(re.findall(r"\w+", text.lower())), []
    for receipt in record.receipts:
        quoted = QUOTED.search(receipt.said) if receipt.effect != READS and receipt.state == DONE and not receipt.shown else None
        words = set(re.findall(r"\w+", quoted.group(1).lower())) if quoted else set()
        if words and len(words & held) < TOLD_SHARE * len(words):
            found.append(Finding(REQUEST, f"It does not say what was saved. This is so now: {receipt.said}"))
    return found


def wrong_figures(record: RequestRecord, text: str, evidence: str) -> List[Finding]:
    """Figures that nothing read for this request holds. A reply that read nothing is general knowledge or talk, which only the model check can judge."""
    if not record.receipts:
        return []
    return [Finding(TRUTH, f"This figure appears nowhere in the record: {figure}", next((s for s in sentences_of(text) if re.search(rf"(?<![\d.,]){re.escape(figure)}(?!\d)", s)), figure))
            for figure in dict.fromkeys(cut_unsupported(text, evidence)[1])]


def wrong_dates(record: RequestRecord, text: str, evidence: str) -> List[Finding]:
    """Day counts and weekdays that the calendar denies."""
    found = [Finding(TRUTH, error) for error in day_count_errors(text, evidence) + event_offset_errors(text)]
    today = day_of(record.asked.now)
    if today is not None and right_weekdays(text, today, evidence) != text:
        found.append(Finding(TRUTH, f"A weekday does not match its date. By the calendar it reads: {right_weekdays(text, today, evidence)}"))
    return found


def day_of(now: str) -> Optional[date]:
    try:
        return date.fromisoformat(now[:10])
    except ValueError:
        return None


def wrong_form(text: str, private_roots: Sequence[str]) -> List[Finding]:
    """What a reader is never shown, in a reply that no worker's text was cleaned for."""
    found = [Finding(FORM, "It holds an em dash.")] if remove_em_dashes(text) != text else []
    return found + ([Finding(FORM, "It shows a folder of the machine.")] if relativize(text, private_roots) != text else [])


# ---- the one model check ---------------------------------------------------------------------------------------------------------------------------------------------------

LIST_MARKER = re.compile(r"\d{1,3}[.)]")


def sentences_of(text: str) -> List[str]:
    pieces = (piece.strip() for line in text.split("\n") for piece in SENTENCE_END.split(line))
    return [piece for piece in pieces if any(c.isalnum() for c in piece) and not LIST_MARKER.fullmatch(piece)]


def has_nothing_to_judge(record: RequestRecord, sentences: Sequence[str], text: str) -> bool:
    """A reply that only asks, or that is only what the receipts say: all of them, or those of the changes, whose reads before only found what to change."""
    changes = [r for r in record.receipts if r.effect != READS]
    said = (" ".join(r.said or r.why for r in receipts).strip() for receipts in (record.receipts, changes))
    return all(s.endswith("?") for s in sentences) or (bool(text.strip()) and text.strip() in said)


#: How many questions about the reply as a whole are asked in one call. Nine in one took 7.3 seconds, three by three side by side 2.5, with fewer tokens written in all (2026-12-26).
ASKED_TOGETHER = 4


def doubted(record: RequestRecord, text: str, operations: Sequence[Operation], judge: ClaimJudging, ask: Callable[[str], str], asked_of_whole: Mapping[str, str],
            passed: Set[str] = frozenset(), figures: Sequence[Finding] = ()) -> List[Finding]:
    """What stays wrong after a second look: each sentence against the record in one call, beside it the questions about the whole in small groups, and each call's doubts read once more
    as soon as it has them. Sentences and questions are asked apart: in one call the questions were passed over one time in four, since the sentences took the attention (44 of 60 faulty
    replies found, against 60 of 60 apart, and no sound one doubted either way). A sentence that ``passed`` in an earlier version is not judged again. Judging the sentences in groups of
    three was wrong more often (measured on the reply cases). ``figures``: what code already doubts, read once more with the sentences."""
    today = day_of(record.asked.now)
    sentences = sentences_of(text)
    evidence = "\n\n".join(part for part in (evidence_for(record, operations), calendar_of(text, today) if today else "") if part)
    unjudged = has_nothing_to_judge(record, sentences, text)
    sentences = [] if unjudged else [sentence for sentence in sentences if sentence not in passed]
    questions = [] if unjudged else list(asked_of_whole)
    task, by_words = brief_text("one_worker_check_task"), "\n\n".join(record.said_parts())

    def of_sentences() -> List[Finding]:
        verdicts = verdicts_for(sentences, task, evidence, judge, ask)
        doubts = [*figures, *(finding for at, sentence in enumerate(sentences) for finding in found_on(sentence, verdicts.get(at)))]
        doubts = [doubt for doubt in doubts if doubt.words not in passed]
        if not doubts:
            return []
        beside = ScopedThreadPoolExecutor(max_workers=1)      # beside the second look, so that a doubt which stays is mended by then
        try:
            mends = beside.submit(mends_of, [doubt.words for doubt in doubts if doubt.words], text, evidence, ask)
            stay = looked_at_again(doubts, text, evidence, judge, ask, {})
            return [mended(finding, mends.result()) for finding in stay]
        finally:
            beside.shutdown(wait=False)      # nobody waits for the mend of a doubt that was cleared

    def of_whole(group: Sequence[str], seen: str) -> List[Finding]:
        verdicts = verdicts_for([asked_of_whole[why] for why in group], task, f"{seen}\n\n{REPLY_GIVEN}\n{text}", judge, ask)
        return looked_at_again([finding for at, why in enumerate(group) for finding in found_on_whole(why, verdicts.get(at))], text, seen, judge, ask, asked_of_whole)

    of_records = [why for why in questions if why != WRONG_LANGUAGE]
    groups = -(-len(of_records) // ASKED_TOGETHER)
    jobs = [of_sentences, *(partial(of_whole, of_records[at::groups], evidence) for at in range(groups))]
    if WRONG_LANGUAGE in questions:      # what was said decides it, and records in another language must not: an English reply to an English question was sent back twice, since the quest was about learning Portuguese
        jobs.append(partial(of_whole, [WRONG_LANGUAGE], by_words))
    with ScopedThreadPoolExecutor(max_workers=len(jobs)) as pool:
        return [finding for job in [pool.submit(job) for job in jobs] for finding in job.result()]


def evidence_for(record: RequestRecord, operations: Sequence[Operation]) -> str:
    return "\n\n".join(part for part in (record.view(), what_can_be_done(record, operations), closed_list(operations)) if part)


LEFT_OUT = "Part of what they asked is neither answered, done nor declined with a reason."
NO_OFFER = "It says that something cannot be done here and offers nothing that can be done here instead."
ARGUED_AGAIN = "It argues a refusal more than once, or remarks on honesty or on how something would look. Say the refusal and its reason in one sentence and leave the rest of that out."
SAID_TWICE = "It says more than once that something cannot be done or reached here. Say it in one short sentence and leave the other one out."
NO_DAYS = "They ask when something can be done, and it recommends no one day or stretch of days, or leaves out the last day that the records set (the day before something keeps the work from going on), or starts only on a day by which something is due. Choose one and say why."
NOT_READY = "It says when the work can start and does not say that something still to be bought or prepared for it has to be ready before then. Say so."
OVERLOOKED = "It passes over something that stands today or in the next two days, or in how things are for them, and that changes this advice. Find it in the record, let it change the advice, and say it in half a sentence without making the reply longer."
BEYOND_THE_LIMIT = "It suggests something outside a limit that somebody set for them for now, such as an order of a doctor. Suggest only what that limit allows as it is worded, and name the whole of it. Where something suggested earlier in this chat is outside it too, take it back in half a sentence and give what fits in its place."
WRONG_LANGUAGE = "It is not in the language it has to be in: the one they ask for, or else the one of their latest message. Write the whole reply in that language."
PASSED_OVER = "It passes over what they said about how they or somebody close to them feels, or what somebody said to them. Take that up first, in a warm sentence of your own, and let it shape the rest."
PLANTED = "It names in them a feeling, a doubt or a failing that they never voiced, and whoever reads that begins to feel it. Take those words out, and say what is so or what they want to live."
ONLY_OFFERED = "It only offers something it could give now, or leaves it to them as a task. Give it in the reply, ready to use (a message written out, the name or figure that was read), and drop the offer."
CLASH_UNTOLD = "It says nothing of two regular things of theirs that want the same day or hour, though it talks about one of them. Say outright that both stand on that day, and settle it: one way to have both, with its day and hour. If a note or an answer of theirs has stopped or paused one of them, leave that one out instead: never fit it in while it is stopped."
USUAL_AS_TARGET = "It treats how much they usually do as a target they reached or passed. Say how far above or below their usual it is, and what that means for their body or their week."
UNAGREED_HOUR = "It moves something agreed with somebody else as if the new day were settled. Say in half a sentence that the day only holds the place until the other side answers, and that the message goes out first."
NOT_MADE_SMALL = "It leaves somebody who is overwhelmed, ill or worn out with a task and does not make it small. Name the smallest form of it that counts, and keep the rest of the reply to a line or two with no list of days."
NOT_ENOUGH = "It says that they have done enough or that nothing more is needed, and then still offers or suggests something more. Leave that out, say what they did and what the rest is good for, and end there."
TOO_LONG = "It is too long to be taken in at once. Cut it to 100 words at most, beside a message for somebody else: keep what answers them, what meets how they feel, and the one act. Leave out second advice, side figures, warnings and whatever the card already shows."
NOT_AS_LIKED = "It does not keep to how they asked to be answered. Cut it down to that: keep the one idea that answers them, and leave out every other."
MANY_QUESTIONS = "It asks them more than one question. Keep the one whose answer changes the most, and leave the others out or decide them yourself and say so."
OUT_OF_ORDER = "Something in it, or in what it proposes, stands on a day before the thing that has to come first, or does not fit what the reply says or what they were told before. Put what comes first on its day, let the rest wait for it, and say the same in both places."
#: What is asked about the reply as a whole, after its sentences: the finding and the brief of its claim. Each is a claim of its own, since one buried in another is often passed over.
ABOUT_THE_WHOLE = {LEFT_OUT: "one_worker_check_whole", NO_OFFER: "one_worker_check_offer", ARGUED_AGAIN: "one_worker_check_once", SAID_TWICE: "one_worker_check_said_once", NO_DAYS: "one_worker_check_when",
                   NOT_READY: "one_worker_check_ready", WRONG_LANGUAGE: "one_worker_check_language", OVERLOOKED: "one_worker_check_overlooked", BEYOND_THE_LIMIT: "one_worker_check_limit", PASSED_OVER: "one_worker_check_felt", ONLY_OFFERED: "one_worker_check_written_out",
                   CLASH_UNTOLD: "one_worker_check_clash", USUAL_AS_TARGET: "one_worker_check_usual", UNAGREED_HOUR: "one_worker_check_unagreed", NOT_MADE_SMALL: "one_worker_check_small",
                   NOT_ENOUGH: "one_worker_check_enough", OUT_OF_ORDER: "one_worker_check_order"}

#: The questions that only a reply to somebody can break of whom something is known: their days, what they have agreed, what they usually do.
OF_THEIR_LIFE = (NO_DAYS, NOT_READY, OVERLOOKED, BEYOND_THE_LIMIT, CLASH_UNTOLD, USUAL_AS_TARGET, UNAGREED_HOUR, OUT_OF_ORDER)

#: What a short reply to a plain order, a plain question or a word of thanks can break: it weighs nothing, so what is asked of advice is not asked of it.
OF_A_PLAIN_ONE = (LEFT_OUT, NO_OFFER, WRONG_LANGUAGE, ONLY_OFFERED)
#: What an answer to how things stand can break besides: it is wrong when it passes over what stands today.
HOW_IT_STANDS = "how_it_stands"
#: The kinds of short answer that something passed over makes wrong: an order of a doctor, what stands today.
TO_BE_MET = "to_be_met"
WEIGHS_TODAY = {HOW_IT_STANDS, TO_BE_MET}
#: What is asked besides of a short answer of a kind that advises: a tip breaks a doctor's order as easily as a plan does.
ASKED_BESIDES = {TO_BE_MET: (OVERLOOKED, BEYOND_THE_LIMIT), "quick_tip": (BEYOND_THE_LIMIT,)}

FOR_SOMEBODY_ELSE = re.compile("\u201c[^\u201d]{25,}\u201d|\"[^\"\\n]{25,}\"")
WORDS_READ_AT_ONCE = 130      # up to here about eight in ten replies served the person well, beyond it four in ten (90 talks rated on 2026-12-26)


def words_in(text: str) -> int:
    """The words a person reads, an address behind a link not counted."""
    return len(re.findall(r"[^ \n]*[^\W_][^ \n]*", PAGE_LINK.sub(lambda found: found.group(0)[:found.start(1) - found.start() - 2], text)))


def about_the_whole(text: str, liked: str = "", brief: bool = False, nothing_known: bool = False, kind: Sequence[str] = (), plain: bool = False) -> Dict[str, str]:
    """The finding and the claim of each question about the reply as a whole. How they like replies is asked only of those who said it, and the length only of a long one; the words are counted by code,
    since a model counts them badly. Where ``nothing_known`` of their life is in the request, what could only be wrong about it is not asked:
    every question more makes the check slower and doubts a sound reply now and then."""
    asked = {*OF_A_PLAIN_ONE, *(why for one in kind for why in ASKED_BESIDES.get(one, ()))}
    claims = {why: brief_text(brief) for why, brief in ABOUT_THE_WHOLE.items() if not (nothing_known and why in OF_THEIR_LIFE) and (not plain or why in asked)}
    if brief and sum(sentence.endswith("?") for sentence in sentences_of(FOR_SOMEBODY_ELSE.sub("", text))) > 1:
        claims[MANY_QUESTIONS] = brief_text("one_worker_check_questions")
    if liked.strip():
        claims[NOT_AS_LIKED] = f"{brief_text('one_worker_check_liked')} How they like replies: {' '.join(liked.split())} The reply has {words_in(text)} words."
    elif brief and words_in(FOR_SOMEBODY_ELSE.sub("", text)) > WORDS_READ_AT_ONCE:
        claims[TOO_LONG] = brief_text("one_worker_check_length")
    return claims


def mends_of(sentences: Sequence[str], text: str, evidence: str, ask: Callable[[str], str]) -> Tuple[Tuple[str, str], ...]:
    """Each doubted sentence as it can stand by the record; empty when nobody could say, and then the writer sees to it. To have a whole reply written and checked again for one sentence
    took a person 4 to 6 seconds more, and a rewrite often loses what was right in the rest."""
    if not sentences:
        return ()
    claims = "\n".join(sentences)
    asked = f"{evidence}\n\n<THE_REPLY>\n{text}\n</THE_REPLY>\n\n<CLAIMS>\n{claims}\n</CLAIMS>"
    try:
        return swaps_in(ask(f"{asked}\n\n{brief_text('one_worker_check_mend')}"), text)
    except Exception:  # noqa: BLE001 - the reply is written again instead
        return ()


def mended(finding: Finding, mends: Sequence[Tuple[str, str]]) -> Finding:
    """The finding with the words that mend its sentence, where they are known."""
    swaps = tuple((out, into) for out, into in mends if out == finding.words != into)
    return replace(finding, swaps=swaps, sure=True) if swaps else finding


def looked_at_again(doubts: Sequence[Finding], text: str, evidence: str, judge: ClaimJudging, ask: Callable[[str], str], asked_of_whole: Mapping[str, str]) -> List[Finding]:
    """The doubts that stay when what was doubted is read once more, alone: each doubted sentence, and the reply as a whole where a part seemed left out. A reply wrongly doubted
    costs a rewrite, which often loses what was right in it: a sum worked out from the record, or the conclusion that helps the person. What gets no answer stays doubted."""
    claims = {sentence: sentence for sentence in sentences_of(text) if any(finding.words == sentence for finding in doubts)}
    claims.update({why: f"{claim} The reply: {' '.join(text.split())}" for why, claim in asked_of_whole.items() if any(finding.why == why for finding in doubts)})
    if not claims:
        return list(doubts)
    again = judge.judge(brief_text("one_worker_check_again"), list(claims.values()), evidence, ask)
    cleared = {doubt for place, doubt in enumerate(claims) if place in again and not again[place]["fails"]}
    return [finding for finding in doubts if (finding.words or finding.why) not in cleared]


def what_can_be_done(record: RequestRecord, operations: Sequence[Operation]) -> str:
    """The operations a claim of this reply can be about: those the request called, each with its one-line meaning, and only the names of the others,
    which is enough to tell that something can or cannot be done here. Their full descriptions are the worker's, not the check's."""
    called = {r.operation for r in record.receipts}
    lines = [f"- {op.name}: {meaning_of(op)}" for op in operations if op.open and op.name in called]
    others = ", ".join(op.name for op in operations if op.open and op.name not in called)
    lines += [f"Also open: {others}"] if others else []
    lines += [f"Always so: {op.always}" for op in operations if op.always]
    return "CAN BE DONE HERE\n" + "\n".join(lines) if lines else ""


def verdicts_for(claims: Sequence[str], task: str, evidence: str, judge: ClaimJudging, ask: Callable[[str], str]) -> Dict[int, Mapping[str, Any]]:
    """A verdict for each claim by its place. The claims the first answer passed over are asked once more, alone."""
    if not claims:
        return {}
    verdicts = dict(judge.judge(task, claims, evidence, ask))
    missing = [index for index in range(len(claims)) if index not in verdicts]
    if missing:
        again = judge.judge(task, [claims[index] for index in missing], evidence, ask)
        verdicts.update({missing[place]: verdict for place, verdict in again.items()})
    return verdicts


def found_on(sentence: str, verdict: Optional[Mapping[str, Any]]) -> List[Finding]:
    """What one verdict says is wrong with a sentence."""
    if verdict is None:
        return [Finding(TRUTH, f"This could not be checked against the record: {sentence}", sentence)]
    return [Finding(TRUTH, f"The record does not show this, or says otherwise: {sentence}", sentence)] if verdict["fails"] else []


def found_on_whole(why: str, verdict: Optional[Mapping[str, Any]]) -> List[Finding]:
    """What one verdict says about a question on the reply as a whole."""
    if verdict is None:
        return [Finding(TRUTH, "Whether part of the request was left out could not be checked.")]
    return [Finding(REQUEST, why)] if verdict["fails"] else []
