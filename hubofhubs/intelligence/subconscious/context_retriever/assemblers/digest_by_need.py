"""Digest by need: a need reads a large body of records one group at a time, as sub-analyses, and receives cited findings.

A single prompt holding every entry of a big collection is neither affordable nor readable. The need (a question, plus the background it is asked in) goes to one
cheap sub-analysis per window of ONE source group, asked through the prompt solution ``find-what-records-say-about-a-need`` (its wording is its record, formed
by the Solution Prompts path); each returns the findings that bear on THIS need with the ids of the records they rest on, or none. Only ids that were in the
window survive (checked in code, never trusted from the model). The reduce step is plain code: findings are merged in a stable order (group id) and clipped
to a character cap, so the text handed on is a few cited lines, never the records.

Guards, all in code: windows and records are capped in size; a concurrency cap and a budget of sub-analyses per call (a window beyond the budget is
reported ``skipped``); a digest is cached under (need, background, content of the window), so an unchanged window is never read again and a different
need makes a different digest from the same records; a group that cannot be read or answered is reported ``failed`` with its reason, never dropped and
never failing the call; a body small enough to read whole (``direct_chars`` and ``direct_records``) is handed on as it is, with status ``direct``.

Nothing here knows where records live: a consumer turns its own collections and notes into ``SourceGroup`` values (a ``loader`` pages the records in
when the group is read) and declares its arm of its own solution on ``DigestByNeed``. Standard library plus the hub."""
from __future__ import annotations

import hashlib
import logging
import re
import threading
import typing
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

from hubofhubs.body.internal_context.context import AssembledContext
from hubofhubs.world.model_plumbing.model import STEP_SELECT, answer_with_reasoning
from hubofhubs.world.model_plumbing.vendor_model_caller.interface import ModelCalling

log = logging.getLogger(__name__)
FIND = "find-what-records-say-about-a-need"      # the prompt solution of one sub-analysis (records: solutions.csv of Context Retriever)
RECORDS = Path(__file__).resolve().parents[1]
VOLATILE = ("group", "records")      # the slots that change from window to window: they go after the shared head

STATUS_ANALYSED = "analysed"
STATUS_CACHED = "cached"
STATUS_NOTHING = "nothing_relevant"
STATUS_FAILED = "failed"
STATUS_SKIPPED = "skipped"
STATUS_DIRECT = "direct"
#: The statuses that mean a group was not fully read: the result is partial and says why.
UNREAD_STATUSES = (STATUS_FAILED, STATUS_SKIPPED)


@dataclass(frozen=True)
class Unit:
    """One record a finding can cite: ``source_id`` is the only identity the engine knows it by."""
    source_id: str
    title: str
    text: str


@dataclass
class SourceGroup:
    """One group of records read together (a collection, a batch of notes). ``units`` are ready, or ``loader`` returns them when the group is read."""
    group_id: str
    title: str
    units: List[Unit] = field(default_factory=list)
    loader: Optional[Callable[[], Sequence[Unit]]] = None


@dataclass
class GroupResult:
    """What reading one group for one need produced, and how far the reading got."""
    group_id: str
    title: str
    status: str
    reason: str = ""
    findings: List[Dict[str, Any]] = field(default_factory=list)
    units_read: int = 0
    units_total: int = 0
    titles: Dict[str, str] = field(default_factory=dict)

    def public(self) -> Dict[str, Any]:
        return {"source_group": self.group_id, "status": self.status, "reason": self.reason,
                "units_read": self.units_read, "units_total": self.units_total}


@dataclass
class DigestResult:
    """The reduced text, the result of every group, and what the run spent: ``analyses`` model calls made, ``reused`` windows served from the cache."""
    text: str
    groups: List[GroupResult]
    analyses: int = 0
    reused: int = 0


@typing.runtime_checkable
class DigestCache(typing.Protocol):
    """Where digests are kept between calls. The key already names the need and the content read, so a host may store the value anywhere durable."""

    def get(self, key: str) -> Optional[Dict[str, Any]]: ...

    def put(self, key: str, value: Dict[str, Any]) -> None: ...


class MemoryDigestCache:
    """The default cache: a dictionary that lives as long as the object, safe to share between threads."""

    def __init__(self) -> None:
        self.rows: Dict[str, Dict[str, Any]] = {}
        self.lock = threading.Lock()

    def get(self, key: str) -> Optional[Dict[str, Any]]:
        with self.lock:
            return self.rows.get(key)

    def put(self, key: str, value: Dict[str, Any]) -> None:
        with self.lock:
            self.rows[key] = value


#: The defaults of every cap; a call overrides one by name in ``meta``.
DEFAULTS: Dict[str, int] = {
    "unit_chars": 600,            # one record is clipped to this many characters before it is read
    "window_chars": 6000,         # one sub-analysis reads at most this many characters of one group
    "max_units_per_group": 300,   # records of one group that are read at all
    "max_analyses": 16,           # sub-analyses (model calls) one call may spend; later windows are reported skipped
    "concurrency": 4,             # sub-analyses running at once
    "max_findings": 6,            # findings kept from one window
    "finding_chars": 300,
    "quote_chars": 200,
    "digest_chars": 9000,         # the reduced text is clipped to this
    "direct_chars": 3000,         # a body this small is handed on as it is (0 turns that off)
    "direct_records": 10,         # ...and so is a group of at most this many records
}
#: Changes when the prompts change, so a cached digest never outlives the wording that made it.
DIGEST_VERSION = "2"


def clip(text: Any, limit: int) -> str:
    text = " ".join(str(text or "").split())
    return text if len(text) <= limit else text[: max(0, limit - 3)].rstrip() + "..."


def plain(text: Any) -> str:
    """Model text with whitespace collapsed and no em dashes (a comma instead)."""
    return " ".join(re.sub(r"\s*\u2014\s*", ", ", str(text or "")).replace("\u2013", "-").split())


def windows_of(units: Sequence[Unit], caps: Mapping[str, int]) -> List[List[Unit]]:
    """The units cut, in order, into windows of at most ``window_chars`` characters, each unit clipped to ``unit_chars``."""
    windows: List[List[Unit]] = []
    current: List[Unit] = []
    used = 0
    for unit in list(units)[: caps["max_units_per_group"]]:
        text = clip(unit.text, caps["unit_chars"])
        if current and used + len(text) > caps["window_chars"]:
            windows.append(current)
            current, used = [], 0
        current.append(Unit(unit.source_id, unit.title, text))
        used += len(text)
    return windows + ([current] if current else [])


def window_hash(window: Sequence[Unit]) -> str:
    return hashlib.sha1("|".join(f"{unit.source_id}:{unit.text}" for unit in window).encode()).hexdigest()


def as_shown(cited: Any, valid: set) -> str:
    """An id as the model cites it, without the brackets it was shown in: "[7]" is record 7 and no invented one."""
    cited = str(cited).strip()
    return cited if cited in valid else cited.strip("[] ")


def clean_findings(raw: Any, valid: set, caps: Mapping[str, int]) -> List[Dict[str, Any]]:
    """The model's findings with only ids that were in the window (an invented id is dropped; a finding left with none is dropped), clipped."""
    out: List[Dict[str, Any]] = []
    for row in (raw.get("findings") if isinstance(raw, dict) else None) or []:
        if not isinstance(row, dict):
            continue
        cited = [source_id for source_id in dict.fromkeys(as_shown(x, valid) for x in row.get("source_ids") or []) if source_id in valid]
        text = clip(plain(row.get("text")), caps["finding_chars"])
        if text and cited:
            out.append({"text": text, "source_ids": cited, "quote": clip(plain(row.get("quote")), caps["quote_chars"])})
    return out[: caps["max_findings"]]


def records_block(records: Sequence[Sequence[str]]) -> str:
    """``records`` as ``(source_id, text)`` pairs, each under its id in square brackets."""
    return "\n\n".join(f"[{source_id}] {text}" for source_id, text in records)


def find_in_records(values: Mapping[str, Any], ask: Callable[[str], str]) -> Any:
    """One sub-analysis: the prompt formed from ``find-what-records-say-about-a-need``'s record with ``values``, asked through ``ask``, read in the standard shape.
    The group and its records go last (``VOLATILE``), so the part every window of one need shares is a cacheable head."""
    from hubofhubs.world.model_plumbing.solution_prompts.records import own_records
    from hubofhubs.world.model_plumbing.solution_prompts.render import COMPACT, run_prompt      # a window already fills its call's cap, so this caller asks for the compact form
    return run_prompt(own_records(RECORDS), "find-what-records-say-about-a-need", values, ask, volatile=VOLATILE, form=COMPACT)


def find_with_layers(values: Mapping[str, Any], provider: Any, model: Optional[str]) -> Any:
    """``find_in_records`` asked of ``provider`` with the prompt's layers, the shared head marked for the provider's prefix cache."""
    from hubofhubs.world.model_plumbing.solution_prompts.records import own_records
    from hubofhubs.world.model_plumbing.solution_prompts.render import COMPACT, parse, render
    shown = render(own_records(RECORDS), "find-what-records-say-about-a-need", values, volatile=VOLATILE, form=COMPACT)
    reply = answer_with_reasoning(provider, [{"role": "user", "content": shown.text}], model=model, reasoning="minimal", step=STEP_SELECT, layers=shown.layers())
    return parse(shown, reply)


@implementation(FIND, "formed_prompt")
class FormedPrompt:
    """Finds what one group of records says about a need through the Solution Prompts path with this solution's own record."""
    REQUIRES = ()

    def find(self, values: Mapping[str, Any], ask: Callable[[str], str]) -> Any:
        return find_in_records(values, ask)


class Window:
    """One window waiting to be read: where it came from, its cache key, and what the read produced."""

    def __init__(self, group: SourceGroup, units: List[Unit], key: str) -> None:
        self.group, self.units, self.key = group, units, key
        self.status, self.reason, self.findings = "", "", []   # type: str, str, List[Dict[str, Any]]


class Digester:
    """Reads source groups for one need. One instance serves one call: the budget and the counters are the call's."""

    def __init__(self, provider: Optional[ModelCalling], model: Optional[str], cache: DigestCache, caps: Mapping[str, int]) -> None:
        self.provider, self.model, self.cache, self.caps = provider, model, cache, caps
        self.analyses = 0
        self.reused = 0

    def read_window(self, need: str, background: str, window: Window) -> None:
        values = {"need": need, "background": background or "(none given)", "group": window.group.title, "records": records_block([(u.source_id, u.text) for u in window.units]),
                  "most_findings": self.caps["max_findings"], "finding_length": self.caps["finding_chars"]}
        try:
            read = find_with_layers(values, self.provider, self.model)
        except Exception as error:  # noqa: BLE001 - recorded on the group, never fails the call
            log.warning("digest_by_need: reading %s failed: %s", window.group.group_id, error)
            window.status, window.reason = STATUS_FAILED, clip(plain(error), 200) or type(error).__name__
            return
        if not isinstance(read.values.get("findings"), list):      # a slip in how sure it is, which nothing here uses, costs no finding
            window.status, window.reason = STATUS_FAILED, "the reply could not be read"
            return
        parsed = {"findings": read.values.get("findings") or [], "reason": read.values.get("reason") or ""}
        window.findings = clean_findings(parsed, {unit.source_id for unit in window.units}, self.caps)
        window.reason = "" if window.findings else clip(plain(parsed.get("reason")), 200) or "nothing in this group bears on the need"
        window.status = STATUS_ANALYSED if window.findings else STATUS_NOTHING

    def digest(self, need: str, background: str, need_key: str, groups: Sequence[SourceGroup]) -> DigestResult:
        prefix = hashlib.sha1(f"{DIGEST_VERSION}|{need_key}|{background}".encode()).hexdigest()
        loaded: List[Tuple[SourceGroup, List[Unit], Optional[GroupResult], List[Window]]] = []
        budget = self.caps["max_analyses"]
        to_read: List[Window] = []
        for group in groups:
            try:
                units = list(group.units or (group.loader() if group.loader else []))
            except Exception as error:  # noqa: BLE001 - recorded on the group, never fails the call
                log.warning("digest_by_need: loading %s failed: %s", group.group_id, error)
                loaded.append((group, [], GroupResult(group.group_id, group.title, STATUS_FAILED, f"could not be read: {type(error).__name__}"), []))
                continue
            windows = [Window(group, w, hashlib.sha1(f"{prefix}|{window_hash(w)}".encode()).hexdigest()) for w in windows_of(units, self.caps)]
            for window in windows:
                stored = self.cache.get(window.key)
                if stored is not None:
                    self.reused += 1
                    window.status, window.reason, window.findings = STATUS_CACHED, stored.get("reason", ""), list(stored.get("findings") or [])
                elif self.provider is None:
                    window.status, window.reason = STATUS_SKIPPED, "no model is available to read this group"
                elif budget <= 0:
                    window.status, window.reason = STATUS_SKIPPED, "over the budget of sub-analyses for one call"
                else:
                    budget -= 1
                    to_read.append(window)
            loaded.append((group, units, None, windows))
        self.analyses = len(to_read)
        with ThreadPoolExecutor(max_workers=max(1, self.caps["concurrency"])) as pool:
            list(pool.map(lambda window: self.read_window(need, background, window), to_read))
        for window in to_read:
            if window.status in (STATUS_ANALYSED, STATUS_NOTHING):
                self.cache.put(window.key, {"findings": window.findings, "reason": window.reason})
        results = [failed or group_result(group, units, windows) for group, units, failed, windows in loaded]
        return DigestResult(reduce_text(results, self.caps["digest_chars"]), results, self.analyses, self.reused)


def group_result(group: SourceGroup, units: Sequence[Unit], windows: Sequence[Window]) -> GroupResult:
    statuses = [window.status for window in windows]
    findings = [f for window in windows for f in window.findings]
    read = sum(len(window.units) for window in windows if window.status in (STATUS_ANALYSED, STATUS_CACHED, STATUS_NOTHING))
    titles = {unit.source_id: unit.title for window in windows for unit in window.units}
    for bad in UNREAD_STATUSES:
        if bad in statuses:
            return GroupResult(group.group_id, group.title, bad, next(w.reason for w in windows if w.status == bad), findings, read, len(units), titles)
    if not windows:
        return GroupResult(group.group_id, group.title, STATUS_NOTHING, "the group has no records", [], 0, 0)
    status = STATUS_CACHED if all(s == STATUS_CACHED for s in statuses) else STATUS_ANALYSED if findings else STATUS_NOTHING
    reason = "" if findings else next((w.reason for w in windows if w.reason), "")
    return GroupResult(group.group_id, group.title, status, reason, findings, read, len(units), titles)


def reduce_text(results: Sequence[GroupResult], cap: int) -> str:
    """The reduce step, in code: every group's findings in a stable order (group id), each citing its record ids, within ``cap`` characters."""
    blocks = []
    for result in sorted(results, key=lambda r: r.group_id):
        if not result.findings:
            continue
        lines = [f"- {f['text']} [sources: {', '.join(f['source_ids'])}]" + (f' (quote: "{f["quote"]}")' if f.get("quote") else "") for f in result.findings]
        blocks.append(f"{result.title}\n" + "\n".join(lines))
    return clip_blocks("\n\n".join(blocks), cap)


def clip_blocks(text: str, cap: int) -> str:
    """``text`` cut at ``cap`` characters on a line boundary, keeping its line breaks."""
    if len(text) <= cap:
        return text
    cut = text[:cap]
    return cut[: cut.rfind("\n")] if "\n" in cut else cut


def direct_result(groups: Sequence[SourceGroup], units: Mapping[str, List[Unit]]) -> DigestResult:
    """A body small enough to read whole: its records as they are, under their ids, with status ``direct``."""
    results, blocks = [], []
    for group in sorted(groups, key=lambda g: g.group_id):
        rows = units[group.group_id]
        results.append(GroupResult(group.group_id, group.title, STATUS_DIRECT, "", [], len(rows), len(rows), {u.source_id: u.title for u in rows}))
        if rows:
            blocks.append(f"{group.title}\n" + "\n".join(f"[{u.source_id}] {u.text}" for u in rows))
    return DigestResult("\n\n".join(blocks), results)


def caps_from(meta: Mapping[str, Any], base: Mapping[str, int]) -> Dict[str, int]:
    caps = dict(base)
    for name in DEFAULTS:
        if isinstance(meta.get(name), int) and not isinstance(meta.get(name), bool):
            caps[name] = meta[name]
    return caps


def assembled(result: DigestResult) -> AssembledContext:
    """The hub's context value for a digest: the text, the cited ids with their titles, and the coverage of every group."""
    cited = list(dict.fromkeys(i for r in result.groups for f in r.findings for i in f["source_ids"]))
    if any(r.status == STATUS_DIRECT for r in result.groups):
        cited = [i for r in sorted(result.groups, key=lambda r: r.group_id) for i in r.titles]
    titles = {i: t for r in result.groups for i, t in r.titles.items()}
    owner = {i: r.group_id for r in result.groups for i in r.titles}
    sources = [{"adapter": "digest_by_need", "label": "coverage", "items": [], "analyses": result.analyses, "reused": result.reused}]
    sources += [{"adapter": "digest_by_need", "label": r.title, "items": [i for f in r.findings for i in f["source_ids"]], **r.public()} for r in result.groups]
    return AssembledContext(context_view=result.text, card_ids=cited, sources=sources,
                            card_metadata=[{"id": i, "title": titles.get(i, ""), "group": owner.get(i, ""), "adapter": "digest_by_need"} for i in cited],
                            partial=any(r.status in UNREAD_STATUSES for r in result.groups))


class DigestByNeed:
    """Reads a large body of records one source group at a time for one need and hands on cited findings (module docstring). The model is given at
    construction; with none, every group that is not cached is reported skipped and nothing is invented. A consumer declares its arm on this class."""
    REQUIRES = ()

    def __init__(self, provider: ModelCalling, model: Optional[str] = None, cache: Optional[DigestCache] = None) -> None:
        self.provider, self.model = provider, model
        self.cache: DigestCache = cache if cache is not None else MemoryDigestCache()

    def digest(self, need: str, groups: Sequence[SourceGroup], *, background: str = "", need_key: Optional[str] = None,
               cache: Optional[DigestCache] = None, **caps: int) -> DigestResult:
        """The typed form of ``choose``: the same read, returning every group's result and the calls made."""
        settings = caps_from(caps, DEFAULTS)
        groups = list(groups)
        if settings["direct_chars"] > 0:
            loaded: Dict[str, List[Unit]] = {}
            try:
                for group in groups:
                    loaded[group.group_id] = list(group.units or (group.loader() if group.loader else []))
            except Exception:  # noqa: BLE001 - a group that cannot be read is reported by the full path below
                loaded = {}
            if loaded and sum(len(u.text) for rows in loaded.values() for u in rows) <= settings["direct_chars"] \
                    and all(len(rows) <= settings["direct_records"] for rows in loaded.values()):
                return direct_result(groups, loaded)
            groups = [SourceGroup(g.group_id, g.title, loaded[g.group_id]) if g.group_id in loaded else g for g in groups]
        key = need_key or hashlib.sha1(need.encode()).hexdigest()[:16]
        return Digester(self.provider, self.model, cache if cache is not None else self.cache, settings).digest(clip(need, 1500), clip(background, 600), key, groups)

    def digest_need(self, task_text: str, *, meta: Optional[Dict[str, Any]] = None) -> AssembledContext:
        meta = dict(meta or {})
        groups = meta.get("source_groups")
        if not groups:
            return AssembledContext()
        result = self.digest(task_text, groups, background=str(meta.get("background") or ""), need_key=meta.get("need_key"), cache=meta.get("cache"),
                             **{name: meta[name] for name in DEFAULTS if name in meta})
        return assembled(result)
