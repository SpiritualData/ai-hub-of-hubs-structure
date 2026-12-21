"""Hard cost guards on model calls, applied once in ``MultiProvider.routed`` (the one place plan, answer and web search pass).

A runaway loop is stopped by call COUNT, not only by token limits, and the strongest models are reached only on purpose:

  * ``max_per_job``: a job is a named scope (``with guard.job("index"):``). Past that many calls in one job ``CallBudgetExceeded`` is raised,
    logged once per job. Never retried, never a failover error.
  * ``max_per_hour``: calls of the whole guard in any rolling hour, in a job or not.
  * ``step_down_after``: inside a job, after that many calls a request above the balanced tier (quality, best, or an Opus model) runs on the
    balanced tier; fast stays fast. Logged once per job.
  * ``best_requires_person``: the ``best`` tier runs only inside ``with guard.person_asked_for_best():`` or inside ``with guard.role(name):``
    for a name in ``best_allowed_roles`` (default the structure watch); any other request for it runs on the quality tier.
  * ``keyless``: when True a call that would use an API key (``uses_key(model)``, given by the consumer) is refused with ``KeyedCallRefused``,
    so a lane that must be keyless fails loudly if a key ever appears.
  * ``never_models``: model ids containing one of these words (default none: the tier metric decides which model a tier is, the hub names no model) are refused with ``ModelNotAllowed``, logged once
    per model, unless the model is the best tier's and a person asked for best (an allowed role does not except it).

The guard reads no environment: a consumer builds ``CallLimits`` from its own settings. State lives in the guard instance, so two guards never
share counts. Standard library only.
"""
from __future__ import annotations

import contextlib
import contextvars
import logging
import threading
import time
from collections import deque
from dataclasses import dataclass
from typing import Callable, Deque, Iterator, List, Optional, Set, Tuple

log = logging.getLogger("hubofhubs.world.model_plumbing.vendor_model_caller.call_guard")

HOUR = 3600.0
ABOVE_BALANCED_FAMILIES = ("opus",)


class CallBudgetExceeded(RuntimeError):
    """The call budget of a job or of the hour is used up. Raised before any call is made; a caller must stop, not retry."""


class ModelNotAllowed(CallBudgetExceeded):
    """A model that automation never uses was asked for. Raised before any call is made; a caller must stop, not retry."""


class KeyedCallRefused(CallBudgetExceeded):
    """The guard is keyless and the call would use an API key. Raised before any call is made."""


@dataclass(frozen=True)
class CallLimits:
    """The limits of one guard. ``None`` (or 0) in a count field turns that count off."""
    max_per_job: Optional[int] = 200
    max_per_hour: Optional[int] = 600
    step_down_after: Optional[int] = 20
    best_requires_person: bool = True
    never_models: Tuple[str, ...] = ()
    best_allowed_roles: Tuple[str, ...] = ("watch-the-structure",)
    keyless: bool = False


class Job:
    """One named scope's call count."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.calls = 0
        self.warned = False
        self.stepped = False


def _on(value: Optional[int]) -> Optional[int]:
    return value if value and value > 0 else None


class CallGuard:
    def __init__(self, limits: Optional[CallLimits] = None, clock: Callable[[], float] = time.monotonic,
                 uses_key: Callable[[str], bool] = lambda model: False) -> None:
        self.limits = limits or CallLimits()
        self.uses_key = uses_key
        self.clock = clock
        self.lock = threading.Lock()
        self.stamps: Deque[float] = deque()
        self.hour_warned = False
        self.refused: Set[str] = set()
        self.active: List[Job] = []        # worker threads do not inherit the context, so they fall back to the newest open job
        self.current = contextvars.ContextVar("hubofhubs_call_guard_job", default=None)
        self.person_best = contextvars.ContextVar("hubofhubs_call_guard_person_best", default=False)
        self.call_role = contextvars.ContextVar("hubofhubs_call_guard_role", default="")

    @contextlib.contextmanager
    def job(self, name: str) -> Iterator[Job]:
        """A named scope whose calls count against ``max_per_job``. Nested jobs count separately."""
        job = Job(name)
        token = self.current.set(job)
        with self.lock:
            self.active.append(job)
        try:
            yield job
        finally:
            with self.lock:
                if job in self.active:
                    self.active.remove(job)
            self.current.reset(token)

    @contextlib.contextmanager
    def person_asked_for_best(self) -> Iterator[None]:
        """Calls made inside this scope may use the best tier: a person explicitly asked for it. Nothing else may."""
        token = self.person_best.set(True)
        try:
            yield
        finally:
            self.person_best.reset(token)

    @contextlib.contextmanager
    def role(self, name: str) -> Iterator[None]:
        """Name the role of the calls made inside this scope (a role of ``best_allowed_roles`` may use the best tier)."""
        token = self.call_role.set(name)
        try:
            yield
        finally:
            self.call_role.reset(token)

    def best_allowed(self) -> bool:
        return self.person_best.get() or self.call_role.get() in self.limits.best_allowed_roles

    def current_job(self) -> Optional[Job]:
        job = self.current.get()
        if job is not None:
            return job
        with self.lock:
            return self.active[-1] if self.active else None

    def is_never(self, model: str) -> bool:
        low = (model or "").lower()
        return any(word.lower() in low for word in self.limits.never_models)

    def check_model(self, model: str, tier: Optional[str] = None) -> None:
        """Raise ``ModelNotAllowed`` for a never-model, or a keyed call of a keyless guard (only a person's explicit best request excepts the best tier's own model; an allowed role never does)."""
        if self.limits.keyless and self.uses_key(model):
            with self.lock:
                first = "key:" + model not in self.refused
                self.refused.add("key:" + model)
            if first:
                log.error("call guard: model %r would use an API key and this guard is keyless; refusing", model)
            raise KeyedCallRefused(f"model {model!r} would use an API key, and this lane must stay keyless")
        if not self.is_never(model):
            return
        if tier == "best" and self.person_best.get():
            return
        with self.lock:
            first = model not in self.refused
            self.refused.add(model)
        if first:
            log.error("call guard: model %r is one automation never uses (%s); refusing", model, ", ".join(self.limits.never_models))
        raise ModelNotAllowed(f"model {model!r} is not used by automation ({', '.join(self.limits.never_models)}); a person must choose it")

    def count_call(self) -> Optional[Job]:
        """Count one call against the hour and the current job. Raises ``CallBudgetExceeded`` past a limit. Returns the job or None."""
        limits, now = self.limits, self.clock()
        job = self.current_job()
        hourly, per_job = _on(limits.max_per_hour), _on(limits.max_per_job)
        with self.lock:
            while self.stamps and now - self.stamps[0] > HOUR:
                self.stamps.popleft()
            if not self.stamps:
                self.hour_warned = False
            if hourly is not None and len(self.stamps) >= hourly:
                if not self.hour_warned:
                    self.hour_warned = True
                    log.error("call guard: %d calls in the last hour reached max_per_hour=%d; refusing further calls (job: %s)",
                              len(self.stamps), hourly, job.name if job else "(none)")
                raise CallBudgetExceeded(f"hourly model call budget used up ({len(self.stamps)}/{hourly})")
            if job is not None:
                if per_job is not None and job.calls >= per_job:
                    if not job.warned:
                        job.warned = True
                        log.error("call guard: job %r made %d calls, max_per_job=%d reached; refusing further calls", job.name, job.calls, per_job)
                    raise CallBudgetExceeded(f"job {job.name!r} used its model call budget ({job.calls}/{per_job})")
                job.calls += 1
            self.stamps.append(now)
        return job

    def admit(self, model: str, tier_of: Callable[[str], Optional[str]] = lambda m: None,
              resolve_tier: Callable[[str], Optional[str]] = lambda t: None) -> str:
        """The model one call runs on, or an exception: counts the call, runs a best request with no person's ask on quality, steps a
        request above balanced down to balanced after ``step_down_after`` calls in the job, and refuses a never-model."""
        tier = tier_of(model)
        if tier == "best" and self.limits.best_requires_person and not self.best_allowed():
            lowered = resolve_tier("quality")
            if lowered:
                log.info("call guard: best tier asked for with no person's request; using the quality tier (%s)", lowered)
                model, tier = lowered, "quality"
        self.check_model(model, tier)
        job = self.count_call()
        step = _on(self.limits.step_down_after)
        if job is not None and step is not None and job.calls > step and self._above_balanced(model, tier):
            lowered = resolve_tier("balanced")
            if lowered and lowered != model:
                if not job.stepped:
                    job.stepped = True
                    log.warning("call guard: job %r passed %d calls; requests above the balanced tier now run on %s", job.name, step, lowered)
                return lowered
        return model

    @staticmethod
    def _above_balanced(model: str, tier: Optional[str]) -> bool:
        low = (model or "").lower()
        return tier in ("quality", "best") or any(f in low for f in ABOVE_BALANCED_FAMILIES)
