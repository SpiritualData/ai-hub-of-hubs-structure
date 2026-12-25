"""The check of a reply against the record: what code can tell first, then one model call that judges each sentence and whether anything asked was left out."""
from __future__ import annotations

import re
from datetime import date
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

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
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text


PAGES_NAMED = 6


def check_reply(record: RequestRecord, text: str, operations: Sequence[Operation], judge: ClaimJudging, ask: Callable[[str], str],
                private_roots: Sequence[str] = ()) -> List[Finding]:
    """What is wrong with ``text`` as the reply to this record, empty when nothing is."""
    if not text.strip():
        return [Finding(REQUEST, "There is no reply.")]
    evidence = record.view() + (f"\nnow {record.asked.now}" if record.asked.now else "")
    found = unseen_sources(text, evidence) + wrong_figures(record, text, evidence) + wrong_dates(record, text, evidence) + wrong_form(text, private_roots) + unlinked_pages(record, text)
    return found + judged(record, text, operations, judge, ask)


def unseen_sources(text: str, evidence: str) -> List[Finding]:
    """Links and DOIs that nothing in the record holds."""
    seen = evidence_urls(evidence)
    links = [url for url in extract_urls(text) if normalize_url_for_match(trim_url(url)) not in seen]
    return [Finding(TRUTH, f"This link or DOI appears nowhere in the record: {source}", source) for source in links + unlisted_dois(text, dois_in(evidence))]


def unlinked_pages(record: RequestRecord, text: str) -> List[Finding]:
    """A reply that public pages were read for and that links none of them: the reader can't look up what it rests on. A reply that only asks rests on nothing yet."""
    pages = list(dict.fromkeys(trim_url(url) for r in record.receipts if r.effect == READS and r.state == DONE for p in r.passages if p.open_to_all
                               for url in extract_urls(f"{p.reference} {p.text}")))
    linked = {normalize_url_for_match(trim_url(url)) for url in extract_urls(text)}
    if not pages or linked & {normalize_url_for_match(url) for url in pages} or all(s.endswith("?") for s in sentences_of(text)):
        return []
    return [Finding(FORM, "It gives no link to the page it rests on. Where one of these pages says it, link that page as [its title](its address): " + " ".join(pages[:PAGES_NAMED]))]


def wrong_figures(record: RequestRecord, text: str, evidence: str) -> List[Finding]:
    """Figures that nothing read for this request holds. A reply that read nothing is general knowledge or talk, which only the model check can judge."""
    if not record.receipts:
        return []
    return [Finding(TRUTH, f"This figure appears nowhere in the record: {figure}", figure) for figure in dict.fromkeys(cut_unsupported(text, evidence)[1])]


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


class FailuresNamed:
    """The reply check's judge: the answer names only the claims that fail and says how many were read, so what is written grows with what is wrong and not with the reply.
    Fewer read than asked means none of them counts as checked."""

    def judge(self, task: str, claims: Sequence[str], evidence: str, ask: Callable[[str], str], standards: Any = None) -> Dict[int, Dict[str, Any]]:
        numbered = "\n".join(f"{place}. {claim}" for place, claim in enumerate(claims, 1))
        from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json
        found = parse_json(ask(f"{task}\n\n<claims>\n{numbered}\n</claims>\n\n<evidence>\n{evidence}\n</evidence>\n\n{brief_text('one_worker_check_form')}"))
        failing, judged = (found.get("failing"), found.get("judged")) if isinstance(found, Mapping) else (None, None)
        if not isinstance(failing, list) or not isinstance(judged, int) or judged < len(claims):
            return {}
        named = {int(n) - 1 for n in failing if str(n).isdigit()}
        return {index: {"fails": index in named} for index in range(len(claims))}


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


def judged(record: RequestRecord, text: str, operations: Sequence[Operation], judge: ClaimJudging, ask: Callable[[str], str]) -> List[Finding]:
    """One model call: each sentence against the record, and whether the reply leaves part of the request out."""
    sentences = sentences_of(text)
    if has_nothing_to_judge(record, sentences, text):
        return []
    evidence = "\n\n".join(part for part in (record.view(), what_can_be_done(record, operations), closed_list(operations)) if part)
    claims = sentences + [brief_text("one_worker_check_whole")]
    verdicts = verdicts_for(claims, brief_text("one_worker_check_task"), evidence, judge, ask)
    return [finding for index in range(len(claims)) for finding in found_on(index, sentences, verdicts.get(index))]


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
    verdicts = dict(judge.judge(task, claims, evidence, ask))
    missing = [index for index in range(len(claims)) if index not in verdicts]
    if missing:
        again = judge.judge(task, [claims[index] for index in missing], evidence, ask)
        verdicts.update({missing[place]: verdict for place, verdict in again.items()})
    return verdicts


def found_on(index: int, sentences: Sequence[str], verdict: Optional[Mapping[str, Any]]) -> List[Finding]:
    """What one verdict says is wrong. The place after the last sentence is the question whether part of the request was left out."""
    whole = index == len(sentences)
    if verdict is None:
        return [Finding(TRUTH, "Whether part of the request was left out could not be checked.") if whole
                else Finding(TRUTH, f"This could not be checked against the record: {sentences[index]}", sentences[index])]
    if not verdict["fails"]:
        return []
    return [Finding(REQUEST, "Part of what they asked is neither answered, done nor declined with a reason.") if whole
            else Finding(TRUTH, f"The record does not show this, or says otherwise: {sentences[index]}", sentences[index])]
