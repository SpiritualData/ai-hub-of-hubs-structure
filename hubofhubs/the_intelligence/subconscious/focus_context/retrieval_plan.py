"""Ranked, bounded reading for the subconscious: a model is never handed a whole collection (goals, notes, conversations, quests are unbounded).

Three steps, each in its own role, and a model only at the ends:

1. PLAN (``plan_retrieval``): one narrow fast-tier question over the *descriptions of the sources* and the request, never over their data, decides what to read: per source a
   time window, statuses, query terms and an order. Executed by code (``read_planned``), recorded, and replaced by a code plan (the request's own terms, no window) when the
   model cannot answer. A source that could not be read is ``None`` in the result, never an empty list: unread is not "none".
2. RELEVANT (``shortlist``): by cheap means only, the slice's window and statuses filter the candidates, then rarity-weighted words (BM25-style: a term rare in this
   collection counts for more than a common one) rank them against the request. This is what bears on the request.
3. REPRESENTATIVE (``shortlist`` again, only when the relevant set still exceeds the token budget): TF-DF-IDF (``select_representatives``, Schilder and Kondadadi 2008, the
   method of ``text_sampling``) picks the items that best represent each group of the relevant set (a week, a month, a status), so a large topic is shown by its typical
   members plus a code-written digest of the rest ("12 more like these, about: webinar, offer"), never by a truncation and never by everything.

``Shortlist.left_out`` and ``Shortlist.digest`` say how much was not shown and what it was about, so the mind (and critical thinking) can ask for more. Standard library plus
the hub; no model call except ``plan_retrieval``'s one narrow question."""
from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from datetime import date
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from hubofhubs.the_body.internal_context.card_store.text_sampling import compute_idf, extract_terms, select_representatives
from hubofhubs.the_intelligence.subconscious.context_retriever.units import tokens, tokens_of
from hubofhubs.the_intelligence.subconscious.focus_context.notes import Note

ORDERS = ("rank", "soonest", "latest")
MAX_STEPS = 6
DEFAULT_BUDGET = 1200          # tokens of notes one source may add to a brief
GROUP_PERIODS = ("week", "month")
TERMS_IN_DIGEST = 4


@dataclass(frozen=True)
class Slice:
    """What of one source is worth reading: an inclusive date window (``YYYY-MM-DD``, a note's day is its ``due`` else its ``timestamp``), the statuses wanted (empty is
    any), the words the request is about and the order of the result (``rank``, ``soonest`` due first, ``latest`` first). An empty slice is the whole source: a step
    that is that broad is marked so in the plan (``ReadStep.broad``)."""
    window_start: str = ""
    window_end: str = ""
    statuses: Tuple[str, ...] = ()
    terms: Tuple[str, ...] = ()
    order: str = "rank"

    def narrow(self) -> bool:
        return bool(self.window_start or self.window_end or self.statuses or self.terms)

    def day_of(self, note: Note) -> str:
        return (note.due or note.timestamp or "")[:10]

    def allows(self, note: Note) -> bool:
        if self.statuses and (note.status or "").lower() not in self.statuses:
            return False
        if self.window_start or self.window_end:
            day = self.day_of(note)
            if not day or (self.window_start and day < self.window_start) or (self.window_end and day > self.window_end):
                return False
        return True


@dataclass(frozen=True)
class ReadSource:
    """A place the subconscious can read: its ``name`` and what it holds, in words the planner can choose by (never its data)."""
    name: str
    description: str


@dataclass(frozen=True)
class ReadStep:
    source: str
    slice: Slice
    why: str = ""

    @property
    def broad(self) -> bool:
        return not self.slice.narrow()


@dataclass
class Plan:
    """What will be read, and by whom it was decided (``model`` or ``code``)."""
    steps: List[ReadStep] = field(default_factory=list)
    planned_by: str = "code"
    problem: str = ""


def valid_day(text: Any) -> str:
    try:
        return date.fromisoformat(str(text or "").strip()[:10]).isoformat()
    except ValueError:
        return ""


PROMPT = """You plan what to READ before answering. You are given the request, today's date and the sources that can be read (names and what each holds). You are never given the
sources' contents. Choose the few reads that could bear on the request; never read a whole source when a window, a status or words can narrow it.

Today: {today}
Request:
{request}

Sources:
{sources}

Reply with JSON only: {{"steps": [{{"source": "<a source name above>", "window_start": "YYYY-MM-DD or empty", "window_end": "YYYY-MM-DD or empty", "statuses": ["open"|"done"|"overdue"|...], "terms": ["words the request is about"], "order": "rank|soonest|latest", "why": "one short phrase"}}]}}
At most {most} steps. A source the request does not bear on is left out. Do not use em dashes."""


def code_plan(request: str, sources: Sequence[ReadSource]) -> Plan:
    """The fallback plan: every source read for the request's own words, no window (ranked and bounded afterwards)."""
    words = tuple(dict.fromkeys(t for t in tokens(request) if len(t) > 2))[:8]
    return Plan([ReadStep(s.name, Slice(terms=words), "the request's own words") for s in sources][:MAX_STEPS], "code")


def plan_retrieval(ask: Optional[Callable[[str], str]], request: str, sources: Sequence[ReadSource], today: Optional[date] = None) -> Plan:
    """The reads to make, decided by one narrow question on ``ask`` (a completion function) over source descriptions only; ``code_plan`` when there is no ``ask`` or it fails."""
    sources = list(sources)
    if not sources:
        return Plan([], "code")
    fallback = code_plan(request, sources)
    if ask is None:
        return fallback
    prompt = PROMPT.format(today=(today or date.today()).isoformat(), request=request.strip(), most=MAX_STEPS,
                           sources="\n".join(f"- {s.name}: {s.description}" for s in sources))
    try:
        raw = ask(prompt)
        data = json.loads(raw[raw.index("{"):raw.rindex("}") + 1])
    except (ValueError, TypeError, Exception) as error:      # noqa: BLE001 -- planning only chooses what to read; a failure falls back to the code plan
        fallback.problem = f"the read plan was not made ({type(error).__name__})"
        return fallback
    known = {s.name for s in sources}
    steps: List[ReadStep] = []
    for item in (data.get("steps") or [])[:MAX_STEPS]:
        if not isinstance(item, Mapping) or item.get("source") not in known:
            continue
        order = item.get("order") if item.get("order") in ORDERS else "rank"
        found = Slice(valid_day(item.get("window_start")), valid_day(item.get("window_end")),
                      tuple(str(s).lower() for s in (item.get("statuses") or []) if str(s).strip()),
                      tuple(str(t).lower() for t in (item.get("terms") or []) if str(t).strip())[:10], order)
        steps.append(ReadStep(str(item["source"]), found, str(item.get("why") or "")[:120]))
    if not steps and (data.get("steps") or []) == []:
        return Plan([], "model")          # the model judged that nothing here bears on the request
    return Plan(steps, "model") if steps else fallback


@dataclass
class PlannedRead:
    """What a plan read: ``found`` maps a source to its candidate notes, ``unread`` names the sources that could not be read (never shown as empty)."""
    found: Dict[str, List[Note]] = field(default_factory=dict)
    unread: List[str] = field(default_factory=list)


def read_planned(plan: Plan, readers: Mapping[str, Callable[[Slice], Optional[Sequence[Note]]]]) -> PlannedRead:
    """Run each step's reader with the step's slice. A reader returns the notes it could fetch for the slice (it may fetch less than the whole source: that is the point), or
    None when it could not read; an exception is None too. A step whose source has no reader is unread."""
    out = PlannedRead()
    for step in plan.steps:
        reader = readers.get(step.source)
        try:
            got = reader(step.slice) if reader is not None else None
        except Exception:      # noqa: BLE001 -- a source that fails is reported as unread, never as empty
            got = None
        if got is None:
            out.unread.append(step.source)
        else:
            out.found.setdefault(step.source, []).extend(got)
    return out


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------- shortlist

@dataclass
class Shortlist:
    """The notes to show, and what was not: ``left_out`` counts the relevant notes not shown, ``digest`` says in words what they were about (code-written, from the notes),
    ``method`` is ``all`` (everything relevant fit), ``representatives`` (TF-DF-IDF chose the typical members) and ``filtered_out`` counts what the slice removed."""
    notes: List[Note] = field(default_factory=list)
    considered: int = 0
    filtered_out: int = 0
    relevant: int = 0
    left_out: int = 0
    method: str = "all"
    digest: str = ""
    tokens: int = 0
    budget: int = 0


def rarity_scores(notes: Sequence[Note], terms: Sequence[str]) -> Dict[str, float]:
    """Rarity-weighted overlap of the request's ``terms`` with each note (title counts double): a term in few of these notes outweighs one in most of them."""
    sets = {n.id: set(tokens(n.body())) for n in notes}
    idf = compute_idf(list(sets.values()))
    wanted = {t for t in terms}
    scores: Dict[str, float] = {}
    for n in notes:
        title = set(tokens(n.title))
        have = sets[n.id]
        scores[n.id] = sum(idf.get(t, 1.0) * (2.0 if t in title else 1.0) for t in wanted if t in have)
    return scores


def topic_heads(notes: Sequence[Note]) -> Dict[str, str]:
    """The topic each note belongs to, by shared title words alone (no model): the title word that many notes share but not nearly all of them (a word in every note says
    nothing about which topic it is). The cluster the TF-DF-IDF choice then works inside."""
    sets = {n.id: [t for t in dict.fromkeys(tokens(n.title)) if len(t) > 2 and not t.isdigit()] for n in notes}
    df: Dict[str, int] = {}
    for words in sets.values():
        for t in words:
            df[t] = df.get(t, 0) + 1
    total = max(len(notes), 1)
    out: Dict[str, str] = {}
    for n in notes:
        usable = [t for t in sets[n.id] if df[t] >= 2 and df[t] / total <= 0.6]
        out[n.id] = max(usable, key=lambda t: (df[t], -len(t), t)) if usable else "other"
    return out


def period_of(note: Note, slice_: Slice, period: str) -> str:
    day = slice_.day_of(note)
    if not day:
        return note.status or "undated"
    if period == "month":
        return day[:7]
    try:
        year, week, _ = date.fromisoformat(day).isocalendar()
        return f"{year}-W{week:02d}"
    except ValueError:
        return day[:7]


def digest_of(rest: Sequence[Note], groups: Mapping[str, int]) -> str:
    """One line on the notes not shown: how many, over which periods, and the terms that distinguish them (TF-DF-IDF terms of the group: shared inside it, rare outside)."""
    if not rest:
        return ""
    terms = [extract_terms(n.body()) for n in rest]
    idf = compute_idf(terms)
    count: Dict[str, int] = {}
    for found in terms:
        for t in found:
            count[t] = count.get(t, 0) + 1
    top = sorted(count, key=lambda t: (-count[t] * idf.get(t, 1.0), t))[:TERMS_IN_DIGEST]
    spread = ", ".join(f"{k} ({v})" for k, v in sorted(groups.items())[:6])
    about = f", about: {', '.join(top)}" if top else ""
    return f"{len(rest)} more not shown{about}" + (f"; by group: {spread}" if spread else "")


def shortlist(notes: Sequence[Note], slice_: Slice = Slice(), request: str = "", budget_tokens: int = DEFAULT_BUDGET, period: str = "topic",
              today: Optional[date] = None, recency_days: float = 30.0) -> Shortlist:
    """The bounded set of ``notes`` to show a model. The slice's window and statuses filter first (structure, no model); rarity-weighted words (``slice_.terms``, else the
    request's own) rank what is left; when the relevant set exceeds ``budget_tokens`` TF-DF-IDF picks the representatives of each period group, and the rest is summarised in
    ``digest``. A request with no words ranks by the slice's order (soonest or latest) so a window read of dated items is bounded by its dates, not by chance."""
    today = today or date.today()
    out = Shortlist(budget=budget_tokens, considered=len(notes))
    kept = [n for n in notes if slice_.allows(n)]
    out.filtered_out = len(notes) - len(kept)
    terms = list(slice_.terms) or [t for t in tokens(request) if len(t) > 2]
    scores = rarity_scores(kept, terms) if terms else {}
    structural = bool(slice_.window_start or slice_.window_end or slice_.statuses)
    if structural or not terms:
        relevant = kept                      # a window or a status already says what is wanted (the words only order it); with no words there is nothing to rank by
    else:
        relevant = [n for n in kept if scores.get(n.id, 0.0) > 0]      # words decide: a note sharing none of them bears on nothing
    out.relevant = len(relevant)

    def order_key(n: Note) -> tuple:
        day = slice_.day_of(n)
        if slice_.order == "soonest":
            return (not day, day, -scores.get(n.id, 0.0), n.id)
        if slice_.order == "latest":
            return (not day, "".join(chr(255 - ord(c)) for c in day), -scores.get(n.id, 0.0), n.id)
        return (-scores.get(n.id, 0.0), n.id)
    ranked = sorted(relevant, key=order_key)
    cost = {n.id: tokens_of(n.body()) for n in ranked}
    if sum(cost.values()) <= budget_tokens:
        out.notes, out.method = ranked, "all"
    else:
        by_id = {n.id: n for n in ranked}
        top = max(scores.values(), default=0.0) or 1.0

        def boost(ident: str) -> float:
            day = slice_.day_of(by_id[ident])
            try:
                age = abs((today - date.fromisoformat(day)).days)
            except ValueError:
                age = recency_days
            return (1.0 + scores.get(ident, 0.0) / top) * (1.0 + 1.0 / (1.0 + age / recency_days))
        groups_of = topic_heads(ranked) if period == "topic" else {n.id: period_of(n, slice_, period) for n in ranked}
        per_group = max(1, int(budget_tokens / max(1, (sum(cost.values()) / len(ranked))) / max(1, len(set(groups_of.values())))))
        chosen = select_representatives([n.id for n in ranked], lambda i: extract_terms(by_id[i].body()), samples_per_group=per_group,
                                        get_group=groups_of.get, get_score_boost=boost)
        picked: List[Note] = []
        used = 0
        lanes: Dict[str, List[str]] = {}
        for ident in dict.fromkeys(chosen):      # each group's picks keep their TF-DF-IDF order; groups take turns so no one topic fills the budget
            lanes.setdefault(groups_of[ident], []).append(ident)
        turn = 0
        while any(lanes.values()):
            for key in sorted(lanes):
                if lanes[key]:
                    ident = lanes[key].pop(0)
                    if used + cost[ident] <= budget_tokens:
                        picked.append(by_id[ident])
                        used += cost[ident]
            turn += 1
        picked.sort(key=lambda n: order_key(n))
        out.notes, out.method = picked, "representatives"
        shown = {n.id for n in picked}
        rest = [n for n in ranked if n.id not in shown]
        spread: Dict[str, int] = {}
        for n in rest:
            spread[groups_of[n.id]] = spread.get(groups_of[n.id], 0) + 1
        out.digest = digest_of(rest, spread)      # how many were left out of each group (a topic, or a period when asked to group by one)
    out.left_out = out.relevant - len(out.notes)
    out.tokens = sum(tokens_of(n.body()) for n in out.notes)
    return out


__all__ = ["Slice", "ReadSource", "ReadStep", "Plan", "PlannedRead", "Shortlist", "plan_retrieval", "code_plan", "read_planned", "shortlist", "rarity_scores"]
