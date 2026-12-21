"""The call guard: per-job and hourly call counts, step-down, the best tier needing a person or an allowed role, never-models, keyless."""
import ast
import threading
from pathlib import Path

import pytest

from hubofhubs.world.model_plumbing.vendor_model_caller import call_guard as cg
from hubofhubs.world.model_plumbing.vendor_model_caller.call_guard import (
    CallBudgetExceeded, CallGuard, CallLimits, KeyedCallRefused, ModelNotAllowed)
from hubofhubs.world.model_plumbing.vendor_model_caller.router import MultiProvider, is_failover_error

TIERS = {"fast": "haiku-1", "balanced": "sonnet-1", "quality": "opus-1", "best": "top-1"}
BY_MODEL = {m: t for t, m in TIERS.items()}


def admit(guard, model):
    return guard.admit(model, BY_MODEL.get, TIERS.get)


class Registry:
    def top_models(self):
        return dict(TIERS)

    def resolve_tier(self, tier):
        return TIERS.get(tier)

    def lower_tier(self, tier):
        order = ["fast", "balanced", "quality", "best"]
        return order[order.index(tier) - 1] if order.index(tier) else None


class Echo:
    tokens_in = tokens_out = 0

    def __init__(self):
        self.models = []

    def answer(self, messages, *, model, **kw):
        self.models.append(model)
        return "ok"


def test_job_budget_stops_the_call_and_is_not_a_failover_error():
    guard = CallGuard(CallLimits(max_per_job=3, step_down_after=None))
    with guard.job("loop"):
        for _ in range(3):
            admit(guard, "haiku-1")
        with pytest.raises(CallBudgetExceeded) as caught:
            admit(guard, "haiku-1")
    assert not is_failover_error(caught.value)
    admit(guard, "haiku-1")        # outside the job only the hour counts


def test_hourly_budget_rolls():
    now = [0.0]
    guard = CallGuard(CallLimits(max_per_hour=2), clock=lambda: now[0])
    admit(guard, "haiku-1"), admit(guard, "haiku-1")
    with pytest.raises(CallBudgetExceeded):
        admit(guard, "haiku-1")
    now[0] = 3601.0
    admit(guard, "haiku-1")


def test_step_down_after_twenty_calls_above_balanced_only():
    guard = CallGuard()
    with guard.job("many"):
        for _ in range(20):
            assert admit(guard, "opus-1") == "opus-1"
        assert admit(guard, "opus-1") == "sonnet-1"
        assert admit(guard, "haiku-1") == "haiku-1"
        assert admit(guard, "sonnet-1") == "sonnet-1"


def test_best_without_a_request_goes_to_quality_and_with_one_stays():
    guard = CallGuard()
    assert admit(guard, "top-1") == "opus-1"
    with guard.person_asked_for_best():
        assert admit(guard, "top-1") == "top-1"
    assert admit(guard, "top-1") == "opus-1"


def test_best_is_allowed_for_a_listed_role_and_no_other():
    guard = CallGuard()
    with guard.role("watch-the-structure"):
        assert admit(guard, "top-1") == "top-1"
    with guard.role("something-else"):
        assert admit(guard, "top-1") == "opus-1"
    assert admit(guard, "top-1") == "opus-1"
    assert CallGuard(CallLimits(best_allowed_roles=())).admit("top-1", BY_MODEL.get, TIERS.get) == "opus-1"


def test_by_default_no_model_is_refused_so_the_tier_metric_decides():
    guard = CallGuard()
    assert CallLimits().never_models == ()
    for model in ("claude-fable-5", "x-Mythos-1"):
        assert guard.admit(model) == model
    with guard.role("watch-the-structure"):
        assert guard.admit("claude-fable-5", lambda m: "best", TIERS.get) == "claude-fable-5"


def test_a_consumer_supplied_never_model_is_refused_even_for_an_allowed_role():
    guard = CallGuard(CallLimits(never_models=("fable",)))
    with pytest.raises(ModelNotAllowed):
        guard.admit("claude-fable-5")
    assert guard.admit("x-Mythos-1") == "x-Mythos-1"
    with guard.role("watch-the-structure"):
        with pytest.raises(ModelNotAllowed):
            guard.admit("claude-fable-5", lambda m: "best", TIERS.get)
    with guard.person_asked_for_best():          # a person's own explicit best request may reach the best tier's model
        assert guard.admit("claude-fable-5", lambda m: "best", TIERS.get) == "claude-fable-5"


def test_keyless_refuses_a_keyed_call():
    guard = CallGuard(CallLimits(keyless=True), uses_key=lambda model: model.startswith("api-"))
    assert guard.admit("cli-model") == "cli-model"
    with pytest.raises(KeyedCallRefused):
        guard.admit("api-model")
    assert CallGuard(uses_key=lambda m: True).admit("api-model") == "api-model"     # not keyless: no refusal


def test_router_applies_the_guard_and_changes_nothing_without_it():
    plain, inner = MultiProvider(Echo(), registry=Registry()), Echo()
    assert plain.answer([], model="top-1") == "ok" and plain.primary.models == ["top-1"]
    guarded = MultiProvider(inner, registry=Registry(), call_guard=CallGuard(CallLimits(max_per_job=1)))
    with guarded.call_guard.job("j"):
        guarded.answer([], model="top-1")
        with pytest.raises(CallBudgetExceeded):
            guarded.answer([], model="haiku-1")
    assert inner.models == ["opus-1"]


def test_router_refuses_a_never_model_given_as_a_fallback():
    inner = Echo()
    guarded = MultiProvider(inner, registry=Registry(), fallback_models=("fable-9",), call_guard=CallGuard(CallLimits(never_models=("fable",))))
    with pytest.raises(ModelNotAllowed):
        guarded.answer([], model="fable-9")
    assert inner.models == []


def test_threads_share_one_count_exactly():
    guard = CallGuard(CallLimits(max_per_hour=100, step_down_after=None))
    ok, refused = [], []

    def work():
        for _ in range(20):
            try:
                guard.admit("haiku-1")
                ok.append(1)
            except CallBudgetExceeded:
                refused.append(1)
    threads = [threading.Thread(target=work) for _ in range(10)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    assert len(ok) == 100 and len(refused) == 100


def test_two_guards_share_no_state():
    a, b = CallGuard(CallLimits(max_per_hour=1)), CallGuard(CallLimits(max_per_hour=1))
    a.admit("m"), b.admit("m")
    with pytest.raises(CallBudgetExceeded):
        a.admit("m")


def test_the_guard_reads_no_environment():
    tree = ast.parse(Path(cg.__file__).read_text())
    names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} | {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
    assert not {"environ", "getenv", "os"} & names
