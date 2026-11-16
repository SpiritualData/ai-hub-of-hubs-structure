"""The Claude CLI child runs on the subscription: billing credentials, and a base URL that points at the local spend proxy, are removed."""
import json

from hubofhubs.world.model_plumbing.vendor_model_caller import claude_cli as ccp
from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import (
    ClaudeCliProvider, forced_out_names, points_at_spend_proxy, subscription_env)

BILLING = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "CLAUDECODE")
PROXY_URLS = ("http://127.0.0.1:18770", "http://localhost:18770/v1")


def test_a_base_url_is_removed_only_when_it_points_at_the_spend_proxy():
    for url in PROXY_URLS:
        assert points_at_spend_proxy(url)
        assert "ANTHROPIC_BASE_URL" in forced_out_names({"ANTHROPIC_BASE_URL": url})
    for url in ("http://127.0.0.1:18764", "https://gateway.example.test", "", None):
        assert not points_at_spend_proxy(url)
    assert "ANTHROPIC_BASE_URL" not in forced_out_names({"ANTHROPIC_BASE_URL": "http://127.0.0.1:18764"})
    assert "ANTHROPIC_BASE_URL" not in forced_out_names(None)


def test_subscription_env_drops_the_credentials_and_keeps_the_rest():
    for url in PROXY_URLS:
        env = {"PATH": "/bin", "KEEP": "1", "ANTHROPIC_API_KEY": "a", "ANTHROPIC_AUTH_TOKEN": "b", "CLAUDECODE": "1", "ANTHROPIC_BASE_URL": url}
        out = subscription_env(env)
        assert out == {"PATH": "/bin", "KEEP": "1"}
        assert "ANTHROPIC_API_KEY" in env   # the input is not changed
    own = {"PATH": "/bin", "ANTHROPIC_BASE_URL": "http://127.0.0.1:18764", "ANTHROPIC_API_KEY": "a"}
    assert subscription_env(own) == {"PATH": "/bin", "ANTHROPIC_BASE_URL": "http://127.0.0.1:18764"}


def _provider_run(monkeypatch, **kwargs):
    seen = {}

    def fake_run(cmd, **kw):
        seen.update(cmd=cmd, env=kw.get("env"))

        class Done:
            stdout = json.dumps({"result": "ok", "usage": {}}).encode()
            stderr = b""
            returncode = 0
        return Done()

    monkeypatch.setattr(ccp, "_supported_flags", lambda binary: frozenset(ccp._ONE_SHOT_FLAGS))
    monkeypatch.setattr(ccp, "run_in_group", fake_run)
    ClaudeCliProvider(**kwargs).answer([{"role": "user", "content": "hi"}], model="haiku")
    return seen


def test_a_given_environment_reaches_the_child_without_the_credentials(monkeypatch):
    given = {"PATH": "/bin", "ANTHROPIC_API_KEY": "a", "ANTHROPIC_AUTH_TOKEN": "b", "CLAUDECODE": "1", "ANTHROPIC_BASE_URL": PROXY_URLS[0]}
    env = _provider_run(monkeypatch, environment=given)["env"]
    assert not set(BILLING) & set(env) and "ANTHROPIC_BASE_URL" not in env


def test_a_gateway_base_url_stays_in_a_given_environment(monkeypatch):
    env = _provider_run(monkeypatch, environment={"PATH": "/bin", "ANTHROPIC_BASE_URL": "http://127.0.0.1:18764"})["env"]
    assert env["ANTHROPIC_BASE_URL"] == "http://127.0.0.1:18764"


def test_an_inherited_environment_is_cleaned_through_env_words(monkeypatch):
    monkeypatch.setattr(ccp.shutil, "which", lambda name: "/usr/bin/env" if name == "env" else None)
    words = ClaudeCliProvider().inherit_prefix(None, {"ANTHROPIC_BASE_URL": PROXY_URLS[1]})
    removed = [words[i + 1] for i, w in enumerate(words) if w == "-u"]
    assert set(BILLING) | {"ANTHROPIC_BASE_URL"} == set(removed)
    plain = ClaudeCliProvider().inherit_prefix(None, {"ANTHROPIC_BASE_URL": "http://127.0.0.1:18764"})
    assert "ANTHROPIC_BASE_URL" not in plain and set(BILLING) <= set(plain)
