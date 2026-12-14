"""Neural Pathways at the turn: the generic decisions a consumer applies around ``Pathing.pathway``, with no knowledge of any one planner, tool registry or
context object. A consumer classifies the steps ``pathway`` offered into what may run ahead of its own first plan and what is only a hint, runs the former
inside a time budget, builds the log entry a finished turn records, and records it off the reply path. No arm of its own, so it carries no record.
"""
from __future__ import annotations

import threading
from concurrent.futures import wait
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from hubofhubs.world.model_plumbing.scope import ScopedThreadPoolExecutor

#: The most learned steps run ahead of the first plan, by default.
MAX_PREFETCH = 3
#: How many learned steps one turn asks ``pathway`` for, by default.
PATHWAY_LIMIT = 4
#: The request text kept with a recorded entry, by default.
REQUEST_CHARS = 500


def read_ahead(steps: Sequence[Mapping[str, Any]], limit: int,
                is_read_only: Callable[[Mapping[str, Any]], bool]) -> Tuple[List[Mapping[str, Any]], List[Mapping[str, Any]]]:
    """Splits the learned steps (best first, as ``pathway`` returned them) into ``(ahead, listed)``: ``ahead`` holds the steps ``is_read_only`` says change
    nothing, at most ``limit`` of them, kept in the order ``pathway`` offered them; every other step, mutating ones included, is only ``listed``, a hint
    the consumer shows without running. Runs no step itself."""
    ahead: List[Mapping[str, Any]] = []
    listed: List[Mapping[str, Any]] = []
    bound = max(int(limit), 0)
    for step in steps:
        if len(ahead) < bound and is_read_only(step):
            ahead.append(step)
        else:
            listed.append(step)
    return ahead, listed


def run_ahead(steps: Sequence[Mapping[str, Any]], run_step: Callable[[Mapping[str, Any]], Any], budget_seconds: float,
              max_workers: int) -> List[Tuple[Mapping[str, Any], Any]]:
    """Runs ``steps`` (typically ``read_ahead``'s ``ahead`` list) in parallel inside one time budget; a step that raises or has not finished when the
    budget runs out is skipped silently, never raised. Returns the steps that finished well as ``(step, outcome)`` pairs, in the order ``steps`` gave them."""
    if not steps:
        return []
    pool = ScopedThreadPoolExecutor(max_workers=max(1, min(int(max_workers), len(steps))))
    try:
        futures = [(step, pool.submit(run_step, step)) for step in steps]
        wait([future for _, future in futures], timeout=budget_seconds)
    finally:
        pool.shutdown(wait=False)
    outcomes: List[Tuple[Mapping[str, Any], Any]] = []
    for step, future in futures:
        if future.done() and future.exception() is None:
            outcomes.append((step, future.result()))
    return outcomes


def entry_for(request: str, steps: Sequence[Mapping[str, Any]], met: bool, scope_tags: Sequence[str],
              request_chars: int = REQUEST_CHARS) -> Dict[str, Any]:
    """The log entry of a finished turn, in the shape ``PathwayLog.record`` takes: the request text clipped to ``request_chars``, ``steps`` reduced to
    ``{kind, name, args}`` each, whether the turn ``met`` its goal, and the turn's ``scope_tags``."""
    return {"request": str(request)[:max(int(request_chars), 0)],
            "steps": [{"kind": str(step.get("kind") or ""), "name": str(step.get("name") or ""), "args": dict(step.get("args") or {})} for step in steps],
            "met": bool(met), "scope_tags": [str(tag) for tag in scope_tags]}


def record_later(log: Any, scope: str, entry: Mapping[str, Any], previous: Optional[threading.Thread] = None,
                  on_error: Optional[Callable[[BaseException], None]] = None) -> Optional[threading.Thread]:
    """Records ``entry`` off the reply path: a short daemon thread, single-flight (while ``previous`` is still alive this call records nothing, never
    queuing behind it). Returns the thread it started, or ``None`` when it started nothing (an entry with no steps, or a previous recording still running).
    Never raises; a failing write reaches ``on_error`` if given, never the caller."""
    if not entry.get("steps") or (previous is not None and previous.is_alive()):
        return None

    def write() -> None:
        try:
            log.record(scope, entry)
        except Exception as error:  # noqa: BLE001 -- recording never breaks a turn
            if on_error is not None:
                on_error(error)

    thread = threading.Thread(target=write, daemon=True, name="hubofhubs-pathway-record")
    thread.start()
    return thread
