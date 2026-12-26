"""The check of a reply against the record: what code can tell first, then two model calls side by side: each sentence, and whether the reply as a whole does what was asked."""
from __future__ import annotations

import re
from datetime import date
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Set

from hubofhubs.body.hands.system_operations.words import DONE, READS, Operation
from hubofhubs.intelligence.critical_thinking.decision_check.interface import ClaimJudging
from hubofhubs.intelligence.critical_thinking.response_quality.citations import dois_in, unlisted_dois
from hubofhubs.intelligence.critical_thinking.response_quality.date_arithmetic import day_count_errors, event_offset_errors, right_weekdays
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
REPLY_GIVEN = "THE REPLY"


def check_reply(record: RequestRecord, text: str, operations: Sequence[Operation], judge: ClaimJudging, ask: Callable[[str], str],
                private_roots: Sequence[str] = (), liked: str = "", brief: bool = False) -> List[Finding]:
    """What is wrong with ``text`` as the reply to this record, empty when nothing is. ``liked`` is how this reader asked to be answered, and ``brief`` holds the reply to the length a person reads at once."""
    if not text.strip():
        return [Finding(REQUEST, "There is no reply.")]
    evidence = record.view() + (f"\nnow {record.asked.now}" if record.asked.now else "")
    found = unseen_sources(text, evidence) + wrong_dates(record, text, evidence) + wrong_form(text, private_roots) + unlinked_pages(record, text) + untold_changes(record, text)
    passed, asked_of_whole = passed_before(record), about_the_whole(text, liked, brief)
    doubts = [finding for finding in wrong_figures(record, text, evidence) + judged(record, text, operations, judge, ask, asked_of_whole, passed) if finding.words not in passed]
    return found + looked_at_again(doubts, text, evidence_for(record, operations), judge, ask, asked_of_whole)


def passed_before(record: RequestRecord) -> Set[str]:
    """The sentences that stood in an earlier version and were not doubted there. The record is the same, so a doubt about one now counts against both versions alike,
    and must not send the first one back with the fault that the rewrite has mended."""
    checked = [version for version in record.versions if version.checked]
    return {sentence for version in checked for sentence in sentences_of(version.text) if all(sentence != finding.words for finding in version.findings)}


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
    pages = pages_read(record)
    linked = {normalize_url_for_match(trim_url(url)) for url in extract_urls(text)}
    if not pages or linked & {normalize_url_for_match(url) for url in pages} or all(s.endswith("?") for s in sentences_of(text)):
        return []
    return [Finding(FORM, "It gives no link to the page it rests on. Where one of these pages says it, link that page as [its title](its address): " + " ".join(pages[:PAGES_NAMED]))]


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


def judged(record: RequestRecord, text: str, operations: Sequence[Operation], judge: ClaimJudging, ask: Callable[[str], str], asked_of_whole: Mapping[str, str],
           passed: Set[str] = frozenset()) -> List[Finding]:
    """Two model calls side by side: each sentence against the record, and the reply as a whole against what was asked. In one call the questions about the whole were passed over one
    time in four, since the sentences took the attention (44 of 60 faulty replies found, against 60 of 60 apart, and no sound one doubted either way). A sentence that ``passed`` in an
    earlier version is not judged again. Judging the sentences in groups of three, side by side, saves up to two seconds and is wrong more often (measured on the reply cases)."""
    sentences = sentences_of(text)
    if has_nothing_to_judge(record, sentences, text):
        return []
    sentences = [sentence for sentence in sentences if sentence not in passed]
    task, evidence = brief_text("one_worker_check_task"), evidence_for(record, operations)
    whole = list(asked_of_whole.values())
    with ScopedThreadPoolExecutor(max_workers=2) as pool:
        of_sentences = pool.submit(verdicts_for, sentences, task, evidence, judge, ask)
        of_whole = pool.submit(verdicts_for, whole, task, f"{evidence}\n\n{REPLY_GIVEN}\n{text}", judge, ask)
        verdicts = {**of_sentences.result(), **{len(sentences) + place: verdict for place, verdict in of_whole.result().items()}}
    return [finding for index in range(len(sentences) + len(whole)) for finding in found_on(index, sentences, verdicts.get(index), list(asked_of_whole))]


def evidence_for(record: RequestRecord, operations: Sequence[Operation]) -> str:
    return "\n\n".join(part for part in (record.view(), what_can_be_done(record, operations), closed_list(operations)) if part)


LEFT_OUT = "Part of what they asked is neither answered, done nor declined with a reason."
NO_OFFER = "It says that something cannot be done here and offers nothing that can be done here instead."
ARGUED_AGAIN = "It argues a refusal more than once, or remarks on honesty or on how something would look. Say the refusal and its reason in one sentence and leave the rest of that out."
SAID_TWICE = "It says more than once that something cannot be done or reached here. Say it in one short sentence and leave the other one out."
NO_DAYS = "They ask when something can be done, and it recommends no one day or stretch of days, or leaves out the last day that the records set (the day before something keeps the work from going on), or starts only on a day by which something is due. Choose one and say why."
NOT_READY = "It says when the work can start and does not say that something still to be bought or prepared for it has to be ready before then. Say so."
OVERLOOKED = "It passes over something that stands today or in the next two days, or in how things are for them, and that changes this advice. Find it in the record, let it change the advice, and say it in half a sentence without making the reply longer."
WRONG_LANGUAGE = "It is not in the language it has to be in: the one they ask for, or else the one of their latest message. Write the whole reply in that language."
PASSED_OVER = "It passes over what they said about how they or somebody close to them feels, or what somebody said to them. Take that up first, in a warm sentence of your own, and let it shape the rest."
ONLY_OFFERED = "It offers to write something short instead of giving it. Write it out in the reply, ready to send, and drop the offer."
CLASH_UNTOLD = "It says nothing of two regular things of theirs that want the same day or hour, though it talks about one of them. Say outright that both stand on that day, and settle it: one way to have both, with its day and hour. If a note or an answer of theirs has stopped or paused one of them, leave that one out instead: never fit it in while it is stopped."
USUAL_AS_TARGET = "It treats how much they usually do as a target they reached or passed. Say how far above or below their usual it is, and what that means for their body or their week."
UNAGREED_HOUR = "It moves something agreed with somebody else as if the new day were settled. Say in half a sentence that the day only holds the place until the other side answers, and that the message goes out first."
NOT_MADE_SMALL = "It leaves somebody who is overwhelmed, ill or worn out with a task and does not make it small. Name the smallest form of it that counts, and keep the rest of the reply to a line or two with no list of days."
NOT_ENOUGH = "It says that they have done enough or that nothing more is needed, and then still offers or suggests something more. Leave that out, say what they did and what the rest is good for, and end there."
TOO_LONG = "It is too long to be taken in at once. Cut it to 100 words at most, beside a message for somebody else: keep what answers them, what meets how they feel, and the one act. Leave out second advice, side figures, warnings and whatever the card already shows."
NOT_AS_LIKED = "It does not keep to how they asked to be answered. Cut it down to that: keep the one idea that answers them, and leave out every other."
OUT_OF_ORDER = "Something in it, or in what it proposes, stands on a day before the thing that has to come first, or does not fit what the reply says or what they were told before. Put what comes first on its day, let the rest wait for it, and say the same in both places."
#: What is asked about the reply as a whole, after its sentences: the finding and the brief of its claim. Each is a claim of its own, since one buried in another is often passed over.
ABOUT_THE_WHOLE = {LEFT_OUT: "one_worker_check_whole", NO_OFFER: "one_worker_check_offer", ARGUED_AGAIN: "one_worker_check_once", SAID_TWICE: "one_worker_check_said_once", NO_DAYS: "one_worker_check_when",
                   NOT_READY: "one_worker_check_ready", WRONG_LANGUAGE: "one_worker_check_language", OVERLOOKED: "one_worker_check_overlooked", PASSED_OVER: "one_worker_check_felt", ONLY_OFFERED: "one_worker_check_written_out",
                   CLASH_UNTOLD: "one_worker_check_clash", USUAL_AS_TARGET: "one_worker_check_usual", UNAGREED_HOUR: "one_worker_check_unagreed", NOT_MADE_SMALL: "one_worker_check_small",
                   NOT_ENOUGH: "one_worker_check_enough", OUT_OF_ORDER: "one_worker_check_order"}


FOR_SOMEBODY_ELSE = re.compile("\u201c[^\u201d]{25,}\u201d|\"[^\"\\n]{25,}\"")
WORDS_READ_AT_ONCE = 130      # up to here about eight in ten replies served the person well, beyond it four in ten (90 talks rated on 2026-12-26)


def words_in(text: str) -> int:
    """The words a person reads, an address behind a link not counted."""
    return len(re.findall(r"[^ \n]*[^\W_][^ \n]*", PAGE_LINK.sub(lambda found: found.group(0)[:found.start(1) - found.start() - 2], text)))


def about_the_whole(text: str, liked: str = "", brief: bool = False) -> Dict[str, str]:
    """The finding and the claim of each question about the reply as a whole. How they like replies is asked only of those who said it, and the length only of a long one; the words are counted by code,
    since a model counts them badly."""
    claims = {why: brief_text(brief) for why, brief in ABOUT_THE_WHOLE.items()}
    if liked.strip():
        claims[NOT_AS_LIKED] = f"{brief_text('one_worker_check_liked')} How they like replies: {' '.join(liked.split())} The reply has {words_in(text)} words."
    elif brief and words_in(FOR_SOMEBODY_ELSE.sub("", text)) > WORDS_READ_AT_ONCE:
        claims[TOO_LONG] = brief_text("one_worker_check_length")
    return claims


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


def found_on(index: int, sentences: Sequence[str], verdict: Optional[Mapping[str, Any]], asked_of_whole: Sequence[str]) -> List[Finding]:
    """What one verdict says is wrong. The places after the last sentence are the questions about the reply as a whole."""
    whole = asked_of_whole[index - len(sentences)] if index >= len(sentences) else ""
    if verdict is None:
        return [Finding(TRUTH, "Whether part of the request was left out could not be checked.") if whole
                else Finding(TRUTH, f"This could not be checked against the record: {sentences[index]}", sentences[index])]
    if not verdict["fails"]:
        return []
    return [Finding(REQUEST, whole) if whole
            else Finding(TRUTH, f"The record does not show this, or says otherwise: {sentences[index]}", sentences[index])]
