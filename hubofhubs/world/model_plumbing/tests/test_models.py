"""Offline tests of the model-provider arms, the router, retry and outage helpers: fake SDK clients, no network, no key."""
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.world.model_plumbing.vendor_model_caller import family, layers, outage, retry  # noqa: E402
from hubofhubs.world.model_plumbing.vendor_model_caller.anthropic import AnthropicProvider, build_cached_system, thinking_kwargs  # noqa: E402
from hubofhubs.world.model_plumbing.vendor_model_caller.gemini import GeminiProvider, split_layers_for_gemini  # noqa: E402
from hubofhubs.world.model_plumbing.vendor_model_caller.openai import DEEPSEEK_BASE_URL, DeepSeekProvider, OpenAIProvider  # noqa: E402
from hubofhubs.world.model_plumbing.vendor_model_caller.router import MultiProvider  # noqa: E402

BLOCKS = [{"text": "HEAD", "cache": True}, {"text": "CTX", "cache": True}, {"text": "TAIL", "cache": False}]
TOOL = {"name": "decide", "input_schema": {"type": "object"}}


class Obj(types.SimpleNamespace):
    pass


# ---- retry and outage -------------------------------------------------------------------------------------------------

def test_parse_json_retries_until_valid_and_then_raises():
    seq = iter(["not json", "{bad", '{"action": "deep"}'])
    assert retry.parse_json_with_retry(lambda: next(seq), max_retries=3, base_delay=0.0) == {"action": "deep"}
    with pytest.raises(ValueError):
        retry.parse_json_with_retry(lambda: "nope", max_retries=1, base_delay=0.0)
    assert retry.parse_json_with_retry(lambda: {"a": 1}) == {"a": 1}
    seq = iter(['{"x": 1}', '{"action": "answer"}'])
    assert retry.parse_json_with_retry(lambda: next(seq), base_delay=0.0, validate=lambda o: "action" in o) == {"action": "answer"}


def test_transient_errors_are_retried_and_a_give_up_records_an_outage(monkeypatch):
    monkeypatch.setattr(retry.time, "sleep", lambda s: None)
    outage.reset_for_tests()
    calls = []

    @retry.retry_transient(max_retries=2, base_delay=0.0)
    def flaky(fail):
        calls.append(1)
        if fail:
            raise type("ServerError", (Exception,), {})("503 service unavailable")
        return "ok"

    assert flaky(False) == "ok" and len(calls) == 1
    with pytest.raises(Exception, match="503"):
        flaky(True)
    assert len(calls) == 4 and outage.seen_since(0) is not None
    assert not retry.is_transient_error(ValueError("bad input")) and retry.is_transient_error(FileNotFoundError("claude"))
    assert "billing" in retry.format_provider_error(type("ClientError", (Exception,), {})("403 PERMISSION_DENIED dunning"))
    assert "Rate limit" in retry.format_provider_error(RuntimeError("429 slow down"))


def test_outage_wording_and_the_raised_from_chain():
    outage.reset_for_tests()
    assert outage.is_outage(RuntimeError("529 Overloaded")) and not outage.is_outage(RuntimeError("timeout reading"))
    try:
        try:
            raise RuntimeError("503 service unavailable")
        except RuntimeError as inner:
            raise ValueError("wrapped") from inner
    except ValueError as exc:
        assert outage.from_exception(exc) is not None
        outage.note(exc)
    assert outage.seen_since(0) is not None and outage.seen_since(2e12) is None


# ---- family and routing -----------------------------------------------------------------------------------------------

def test_prefix_routing_is_data_and_a_family_name_means_the_newest_release():
    assert [family.provider_name_for_model(m) for m in ("claude-haiku-5-5", "gemini-3.1-flash-lite", "models/x", "gpt-4o", "deepseek-chat", "llama")] \
        == ["anthropic", "gemini", "gemini", "openai", "deepseek", None]
    assert family.provider_name_for_model("gpt-4o", {"anthropic"}) is None
    assert family.provider_name_for_model("llama-3", None, {"llama": "openai"}) == "openai"
    live = ["claude-opus-9", "claude-sonnet-9-1", "claude-sonnet-9", "claude-haiku-9"]
    assert family.resolve_model_name("sonnet", live) == "claude-sonnet-9-1" and family.resolve_model_name("claude-opus", live) == "claude-opus-9"
    assert family.resolve_model_name("claude-sonnet-9", live) == "claude-sonnet-9" and family.resolve_model_name("sonnet", []) == "sonnet"
    assert family.newest_in_family("gemini-flash-lite", ["gemini-3.1-flash", "gemini-3.1-flash-lite", "gemini-3.0-flash-lite"]) == "gemini-3.1-flash-lite"


def test_layer_helpers_cap_breakpoints_and_keep_the_last():
    assert layers.cache_control_indices([{"cache": True}] * 5 + [{"cache": False}], max_breakpoints=4) == [1, 2, 3, 4]
    assert layers.blocks_to_prompt(BLOCKS) == "HEAD\n\nCTX\n\nTAIL" and layers.join_layers("a", "", "b") == "a\n\nb"


# ---- Anthropic -------------------------------------------------------------------------------------------------------

class Messages:
    def __init__(self, thinking_param=True):
        self.last, self.thinking_param = None, thinking_param
        if not thinking_param:
            self.create = self.create_old

    def create(self, *, model, max_tokens, messages, system=None, tools=None, tool_choice=None, thinking=None):
        self.last = dict(model=model, messages=messages, system=system, tools=tools, tool_choice=tool_choice, thinking=thinking)
        block = Obj(type="tool_use", name="decide", input={"mode": "answer"}) if tool_choice else Obj(type="text", text="ok")
        return Obj(content=[block], usage=Obj(input_tokens=7, output_tokens=3))

    def create_old(self, *, model, max_tokens, messages, system=None, tools=None, tool_choice=None):
        self.last = dict(messages=messages)
        return Obj(content=[Obj(type="text", text="ok")])


def anthropic(messages=None, **kw):
    p = AnthropicProvider(api_key="offline", **kw)
    p.client = Obj(messages=messages or Messages())
    p.resolve_model = lambda m: m
    return p


def test_anthropic_turns_thinking_off_unless_enabled_or_unsupported():
    m = Messages()
    p = anthropic(m)
    assert p.plan("pick", model="haiku", tool_schema=TOOL) == {"mode": "answer"} and m.last["thinking"] == {"type": "disabled"}
    assert m.last["tool_choice"] == {"type": "tool", "name": "decide"}
    p.answer([{"role": "user", "content": "hi"}], model="haiku")
    assert m.last["thinking"] == {"type": "disabled"} and (p.tokens_in, p.tokens_out, p.call_count) == (14, 6, 2)
    on = Messages()
    anthropic(on, thinking=True).answer([], model="haiku")
    assert on.last["thinking"] is None
    old = Messages(thinking_param=False)
    assert anthropic(old).answer([{"role": "user", "content": "hi"}], model="haiku") == "ok" and thinking_kwargs(old.create) == {}


def test_a_model_that_always_thinks_is_asked_to_think_least_and_remembered():
    m, asked = Messages(), []
    real = m.create

    def create(*, model, thinking=None, **kwargs):
        asked.append(thinking)
        if thinking == {"type": "disabled"}:
            raise RuntimeError('"thinking.type.disabled" is not supported for this model.')
        assert kwargs.pop("extra_body") == {"output_config": {"effort": "low"}}
        return real(model=model, thinking=thinking, **kwargs)
    m.create = create
    p = anthropic(m)
    assert [p.answer([{"role": "user", "content": "hi"}], model="new") for _ in range(2)] == ["ok", "ok"]
    p = anthropic(m)      # a caller made anew knows it too
    assert p.answer([{"role": "user", "content": "hi"}], model="new") == "ok"
    assert asked == [{"type": "disabled"}, {"type": "adaptive"}, {"type": "adaptive"}, {"type": "adaptive"}]


def test_calls_sent_side_by_side_to_a_model_that_always_thinks_all_get_their_answer():
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier
    m, together = Messages(), Barrier(3, timeout=10)
    real = m.create

    def create(*, model, thinking=None, extra_body=None, **kwargs):
        if thinking == {"type": "disabled"}:
            together.wait()      # all three are refused before any of them has noted the model
            raise RuntimeError('"thinking.type.disabled" is not supported for this model.')
        return real(model=model, thinking=thinking, **kwargs)
    m.create = create
    p = anthropic(m)
    with ThreadPoolExecutor(max_workers=3) as pool:
        said = list(pool.map(lambda _: p.answer([{"role": "user", "content": "hi"}], model="newer"), range(3)))
    assert said == ["ok"] * 3


def test_a_model_that_cannot_be_made_to_use_a_tool_is_asked_for_it_in_words():
    m, asked = Messages(), []
    real = m.create

    def create(*, tool_choice=None, thinking=None, **kwargs):
        asked.append(tool_choice["type"])
        if tool_choice["type"] == "tool":
            raise RuntimeError('tool_choice: type "tool" and "any" are not supported for this model.')
        return real(tool_choice=tool_choice, thinking=thinking, **kwargs)
    m.create = create
    p = anthropic(m)
    assert [p.plan("pick", model="unforced", tool_schema=TOOL) for _ in range(2)] == [{"mode": "answer"}] * 2
    assert asked == ["tool", "auto", "auto"] and "decide" in m.last["messages"][-1]["content"]


def test_anthropic_layers_become_a_cached_system_array_and_plain_calls_are_unchanged():
    m = Messages()
    p = anthropic(m)
    assert p.answer([{"role": "user", "content": "ignored"}], model="x", system="voice", layers=BLOCKS) == "ok"
    assert m.last["system"] == [{"type": "text", "text": "voice"}, {"type": "text", "text": "HEAD", "cache_control": {"type": "ephemeral"}},
                                {"type": "text", "text": "CTX", "cache_control": {"type": "ephemeral"}}]
    assert m.last["messages"] == [{"role": "user", "content": "TAIL"}]
    p.plan("fallback", model="x", tool_schema=TOOL, layers=BLOCKS)
    assert m.last["tools"] == [TOOL] and m.last["messages"] == [{"role": "user", "content": "TAIL"}]
    p.answer([{"role": "user", "content": "hello"}], model="x", system="be brief")
    assert m.last["messages"] == [{"role": "user", "content": "hello"}] and m.last["system"] == "be brief"
    p.plan("PLAIN", model="x", tool_schema=TOOL)
    assert m.last["messages"] == [{"role": "user", "content": "PLAIN"}] and m.last["system"] is None
    system, tail = build_cached_system(None, [{"text": f"b{i}", "cache": True} for i in range(6)] + [{"text": "t", "cache": False}])
    assert [b["text"] for b in system if "cache_control" in b] == ["b2", "b3", "b4", "b5"] and tail == "t"


def test_anthropic_web_search_collects_citations_and_family_names_resolve():
    p = anthropic()
    reply = Obj(content=[Obj(type="text", text="a", citations=[Obj(title="T", url="u1", cited_text="c")]),
                         Obj(type="web_search_tool_result", content=[Obj(type="web_search_result", title="T2", url="u2"),
                                                                     Obj(type="web_search_result", title="dup", url="u1")])])
    p.client.messages.create = lambda **kw: reply
    found = p.web_search("q", model="x")
    assert found["answer"] == "a" and [{k: r[k] for k in ("title", "url", "snippet")} for r in found["results"]] == [{"title": "T", "url": "u1", "snippet": "c"}, {"title": "T2", "url": "u2", "snippet": ""}]
    assert [(r["passages"], r["passage_kind"]) for r in found["results"]] == [(["c"], "verbatim"), ([], "")]      # a cited text is a verbatim passage; a bare result has none
    q = AnthropicProvider(api_key="k")
    q.listing.models, q.listing.at = ["claude-opus-9", "claude-sonnet-9-1", "claude-sonnet-9"], float("inf")
    assert q.resolve_model("sonnet") == "claude-sonnet-9-1" and q.resolve_model("claude-sonnet-9") == "claude-sonnet-9"
    assert AnthropicProvider().supports_web_search() is False and AnthropicProvider(api_key="k").supports_web_search()


# ---- Gemini ----------------------------------------------------------------------------------------------------------

class GeminiModels:
    def __init__(self, response):
        self.response, self.last = response, None

    def generate_content(self, **kwargs):
        self.last = kwargs
        return self.response


def gemini(text="ok", **extra):
    p = GeminiProvider(api_key="offline")
    p.client = Obj(models=GeminiModels(Obj(text=text, usage_metadata=Obj(prompt_token_count=5, candidates_token_count=2), **extra)))
    p.resolve_model = lambda m: m
    return p


def test_gemini_layers_become_system_instruction_and_stable_contents():
    assert split_layers_for_gemini("voice", BLOCKS) == ("voice\n\nHEAD", "CTX\n\nTAIL")
    assert split_layers_for_gemini(None, [{"text": "only tail", "cache": False}]) == (None, "only tail")
    p = gemini()
    assert p.answer([{"role": "user", "content": "ignored"}], model="m", system="voice", layers=BLOCKS) == "ok"
    assert p.client.models.last["config"] == {"system_instruction": "voice\n\nHEAD"} and p.client.models.last["contents"] == "CTX\n\nTAIL"
    assert p.plan("fallback", model="m", tool_schema=TOOL, layers=BLOCKS) == {}      # "ok" is not JSON: the safe empty decision
    assert p.client.models.last["config"]["response_mime_type"] == "application/json" and (p.tokens_in, p.tokens_out, p.call_count) == (20, 8, 4)


def test_gemini_plain_answer_flattens_and_sends_images_as_inline_parts():
    p = gemini()
    p.answer([{"role": "user", "content": "hello"}], model="m", system="be brief")
    assert p.client.models.last["contents"] == "System: be brief\nUser: hello" and p.client.models.last["config"] is None
    image = {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": "AAA"}}
    p.answer([{"role": "user", "content": [{"type": "text", "text": "see"}, image, {"type": "image", "source": {"type": "url"}}]}], model="m")
    parts = p.client.models.last["contents"][0]["parts"]
    assert parts[1] == {"inline_data": {"mime_type": "image/jpeg", "data": "AAA"}} and "[Image included]" in parts[0]["text"]


def test_gemini_minimal_reasoning_retries_without_the_thinking_config_when_rejected():
    p = gemini()
    seen = []
    real = p.client.models.generate_content

    def generate_content(**kw):
        seen.append(kw["config"])
        if kw["config"] and "thinking_config" in kw["config"]:
            raise RuntimeError("model does not support thinking")
        return real(**kw)
    p.client.models.generate_content = generate_content
    assert p.answer([{"role": "user", "content": "x"}], model="m", reasoning="minimal") == "ok"
    assert seen[0] == {"thinking_config": {"thinking_level": "minimal"}} and seen[1] is None


def test_gemini_url_fetch_reads_the_retrieval_status_and_fails_loudly():
    entry = Obj(url_retrieval_status="URL_RETRIEVAL_STATUS_SUCCESS", retrieved_url="https://example.org/final")
    ok = gemini("page text", candidates=[Obj(url_context_metadata=Obj(url_metadata=[entry]))])
    assert ok.supports_url_fetch() and not GeminiProvider().supports_url_fetch()
    assert ok.fetch_url("https://example.org/a", model="m") == {"text": "page text", "url": "https://example.org/final",
                                                                "status": "URL_RETRIEVAL_STATUS_SUCCESS"}
    bad = Obj(url_retrieval_status="URL_RETRIEVAL_STATUS_ERROR", retrieved_url="")
    with pytest.raises(RuntimeError, match="could not retrieve"):
        gemini("x", candidates=[Obj(url_context_metadata=Obj(url_metadata=[bad]))]).fetch_url("https://example.org/a", model="m")
    with pytest.raises(RuntimeError, match="no content"):
        gemini("  ", candidates=[]).fetch_url("https://example.org/a", model="m")


def test_gemini_model_list_is_cached_filtered_and_falls_back():
    p = GeminiProvider(api_key="k")
    names = [Obj(name=n) for n in ("models/gemini-3.1-flash", "models/gemini-exp-1", "models/other")]
    p.client = Obj(models=Obj(list=lambda: names))
    assert p.list_models() == ["models/gemini-3.1-flash"]
    p.client.models.list = lambda: (_ for _ in ()).throw(RuntimeError("down"))
    assert p.list_models() == ["models/gemini-3.1-flash"]                      # cached
    p.listing.at = -1e9
    assert p.list_models() == ["gemini-2.0-flash", "gemini-1.5-pro"]


# ---- OpenAI and DeepSeek ---------------------------------------------------------------------------------------------

def fake_openai(monkeypatch, captured):
    mod = types.ModuleType("openai")
    mod.OpenAI = lambda **kw: captured.update(kw) or Obj()
    monkeypatch.setitem(sys.modules, "openai", mod)


def test_openai_and_deepseek_clients_take_their_settings_as_arguments(monkeypatch):
    captured = {}
    fake_openai(monkeypatch, captured)
    DeepSeekProvider(api_key="k-test").get_client()
    assert captured == {"api_key": "k-test", "base_url": DEEPSEEK_BASE_URL}
    DeepSeekProvider(api_key="k", base_url="https://example.invalid").get_client()
    assert captured["base_url"] == "https://example.invalid"
    with pytest.raises(RuntimeError, match="API key"):
        DeepSeekProvider().get_client()
    OpenAIProvider(base_url="http://localhost:8000/v1", keyless=True).get_client()
    assert captured == {"api_key": "not-needed", "base_url": "http://localhost:8000/v1"}
    assert DeepSeekProvider(api_key="k").create_kwargs == {"extra_body": {"thinking": {"type": "disabled"}}}
    assert DeepSeekProvider(api_key="k", thinking=True).create_kwargs == {} and DeepSeekProvider().model_marker == "deepseek"


def test_openai_answer_counts_tokens_and_plan_falls_back_to_an_empty_decision(monkeypatch):
    p = OpenAIProvider(api_key="k")
    reply = lambda text: Obj(choices=[Obj(message=Obj(content=text))], usage=Obj(prompt_tokens=4, completion_tokens=2))
    create = Obj(calls=[])
    create.completions = Obj(create=lambda **kw: create.calls.append(kw) or reply('{"a": 1}'))
    p.client = Obj(chat=create)
    p.resolve_model = lambda m: m
    assert p.plan("x", model="m", tool_schema=TOOL) == {"a": 1} and create.calls[0]["response_format"] == {"type": "json_object"}
    assert p.answer([{"role": "user", "content": "hi"}], model="m", system="s") == '{"a": 1}'
    assert create.calls[1]["messages"] == [{"role": "system", "content": "s"}, {"role": "user", "content": "hi"}]
    assert (p.tokens_in, p.tokens_out) == (8, 4)
    create.completions.create = lambda **kw: reply("not json")
    monkeypatch.setattr(retry.time, "sleep", lambda s: None)
    assert p.plan("x", model="m", tool_schema=TOOL) == {}


# ---- the router ------------------------------------------------------------------------------------------------------

class Registry:
    def __init__(self, top):
        self.top = dict(top)
        self.order = {"best": "quality", "quality": "balanced", "balanced": "fast"}

    def top_models(self):
        return dict(self.top)

    def resolve_tier(self, tier):
        return self.top[tier]

    def lower_tier(self, tier):
        return self.order.get(tier)


class Flaky:
    def __init__(self, fail=None):
        self.fail, self.tokens_in, self.tokens_out, self.calls = dict(fail or {}), 0, 0, []

    def check(self, model):
        self.calls.append(model)
        self.tokens_in += 10
        self.tokens_out += 5
        if model in self.fail:
            raise self.fail[model]

    def plan(self, prompt, *, model, tool_schema, layers=None):
        self.check(model)
        return {"model": model}

    def answer(self, messages, *, model, system=None, layers=None):
        self.check(model)
        return f"answered by {model}"

    def web_search(self, query, *, model, max_results=5):
        self.check(model)
        return {"answer": model, "results": []}

    def list_models(self):
        return list(self.fail)


TOP = {"fast": "m-fast", "balanced": "m-balanced", "quality": "m-quality", "best": "m-best"}
QUOTA = Exception("429 RESOURCE_EXHAUSTED: quota exceeded")


def test_a_quota_error_steps_down_tier_by_tier_and_other_errors_do_not():
    flaky = Flaky({"m-best": QUOTA, "m-quality": QUOTA})
    mp = MultiProvider(flaky, registry=Registry(TOP))
    assert mp.plan("p", model="m-best", tool_schema={}) == {"model": "m-balanced"}
    assert mp.web_search("q", model="m-quality")["answer"] == "m-balanced"
    for fail, registry in (({"m-fast": QUOTA}, Registry(TOP)), ({"pinned": QUOTA}, Registry(TOP)), ({"m-best": QUOTA}, None),
                           ({"m-best": ValueError("blocked")}, Registry(TOP))):
        with pytest.raises(Exception):
            MultiProvider(Flaky(fail), registry=registry).answer([], model="pinned" if "pinned" in fail else next(iter(fail)))


def test_an_exhausted_model_is_skipped_during_its_cooldown():
    flaky = Flaky({"m-quality": QUOTA})
    mp = MultiProvider(flaky, {"gemini": flaky}, registry=Registry(TOP))
    mp.answer([], model="m-quality")
    mp.answer([], model="m-quality")
    assert flaky.calls == ["m-quality", "m-balanced", "m-balanced"]


def test_the_router_routes_by_prefix_counts_the_delta_and_stops_at_the_limit():
    anthropic_p, gemini_p, primary = Flaky(), Flaky(), Flaky()
    seen = []

    class Tracker:
        def over_limit(self):
            return bool(seen) and seen[-1][0] > 10

        def record(self, tokens_in, tokens_out, spec_id="", seconds=0.0):
            seen.append((tokens_in, tokens_out, spec_id))

    mp = MultiProvider(primary, {"anthropic": anthropic_p, "gemini": gemini_p}, usage_tracker=Tracker(), spec_of=lambda: "spec-1",
                       limit_message=lambda: "limit reached")
    assert mp.answer([], model="gemini-3.1-flash-lite") == "answered by gemini-3.1-flash-lite" and gemini_p.calls and not anthropic_p.calls
    mp.answer([], model="unknown-model")
    assert primary.calls == ["unknown-model"] and (mp.tokens_in, mp.tokens_out, mp.call_count) == (20, 10, 2)
    assert seen == [(10, 5, "spec-1"), (10, 5, "spec-1")]
    seen.append((11, 0, ""))
    assert mp.answer([], model="claude-haiku-5-5") == "limit reached" and mp.plan("p", model="m", tool_schema={})["action"] == "answer"
    assert mp.web_search("q", model="m")["results"] == [] and sorted(mp.list_models()) == []


# ---- a missing key or library is an error the router can fail over on, never an empty decision --------------------------

def test_plan_raises_when_the_key_is_missing_so_the_router_can_fail_over(monkeypatch):
    monkeypatch.setattr(retry.time, "sleep", lambda s: None)
    fake_openai(monkeypatch, {})
    google = types.ModuleType("google")
    google.genai = types.ModuleType("google.genai")
    google.genai.Client = lambda **kw: Obj()
    monkeypatch.setitem(sys.modules, "google", google)
    monkeypatch.setitem(sys.modules, "google.genai", google.genai)
    fake_anthropic = types.ModuleType("anthropic")
    fake_anthropic.Anthropic = lambda **kw: Obj()
    monkeypatch.setitem(sys.modules, "anthropic", fake_anthropic)
    for provider in (GeminiProvider(), OpenAIProvider(), DeepSeekProvider(), AnthropicProvider()):
        provider.resolve_model = lambda m: m
        with pytest.raises(RuntimeError, match="key"):
            provider.plan("p", model="m", tool_schema=TOOL)


def test_plan_raises_when_the_library_is_missing(monkeypatch):
    for name in ("openai", "google", "google.genai", "anthropic"):
        monkeypatch.setitem(sys.modules, name, None)       # None in sys.modules makes the import fail
    for provider in (GeminiProvider(api_key="k"), OpenAIProvider(api_key="k"), AnthropicProvider(api_key="k")):
        provider.resolve_model = lambda m: m
        with pytest.raises((RuntimeError, ImportError), match="install|No module|import"):
            provider.plan("p", model="m", tool_schema=TOOL)


def test_a_missing_key_names_the_variable_the_consumer_passed(monkeypatch):
    fake_openai(monkeypatch, {})
    google = types.ModuleType("google")
    google.genai = types.ModuleType("google.genai")
    google.genai.Client = lambda **kw: Obj()
    monkeypatch.setitem(sys.modules, "google", google)
    monkeypatch.setitem(sys.modules, "google.genai", google.genai)
    fake_anthropic = types.ModuleType("anthropic")
    fake_anthropic.Anthropic = lambda **kw: Obj()
    monkeypatch.setitem(sys.modules, "anthropic", fake_anthropic)
    for provider, name in ((GeminiProvider(env_name="MY_GOOGLE_KEY"), "MY_GOOGLE_KEY"), (OpenAIProvider(env_name="MY_OPENAI_KEY"), "MY_OPENAI_KEY"),
                           (DeepSeekProvider(env_name="MY_DS_KEY"), "MY_DS_KEY"), (AnthropicProvider(env_name="MY_ANTHROPIC_KEY"), "MY_ANTHROPIC_KEY")):
        with pytest.raises(RuntimeError, match=name):
            provider.get_client()
    with pytest.raises(RuntimeError, match="API key"):
        GeminiProvider().get_client()                      # no name given: the message still says what is missing


# ---- calls the first version of the suite covered and the move dropped ---------------------------------------------------

def test_anthropic_web_search_keeps_thinking_off_and_caps_the_server_side_searches():
    m = Messages()
    p = anthropic(m)
    p.web_search("q", model="x", max_results=9)
    assert m.last["thinking"] == {"type": "disabled"} and p.call_count == 1
    assert m.last["tools"] == [{"type": "web_search_20250305", "name": "web_search", "max_uses": 5}]
    p.web_search("q", model="x", max_results=0)
    assert m.last["tools"][0]["max_uses"] == 1
    on = Messages()
    anthropic(on, thinking=True).web_search("q", model="x")
    assert on.last["thinking"] is None


def test_gemini_fetch_url_and_web_search_count_their_calls_and_tokens(monkeypatch):
    types_module = types.ModuleType("google.genai.types")
    types_module.GenerateContentConfig = lambda **kw: Obj(**kw)
    types_module.Tool = lambda **kw: Obj(**kw)
    types_module.GoogleSearch = lambda: "search"
    types_module.UrlContext = lambda: "context"
    google = types.ModuleType("google")
    google.genai = types.ModuleType("google.genai")
    google.genai.types = types_module
    monkeypatch.setitem(sys.modules, "google", google)
    monkeypatch.setitem(sys.modules, "google.genai", google.genai)
    monkeypatch.setitem(sys.modules, "google.genai.types", types_module)
    entry = Obj(url_retrieval_status="URL_RETRIEVAL_STATUS_SUCCESS", retrieved_url="https://example.org/final")
    p = gemini("page text", candidates=[Obj(url_context_metadata=Obj(url_metadata=[entry]))])
    p.fetch_url("https://example.org/a", model="m", instruction="copy it")
    assert (p.call_count, p.tokens_in, p.tokens_out) == (1, 5, 2)
    assert p.client.models.last["contents"] == "copy it\n\nhttps://example.org/a"
    chunk = Obj(web=Obj(title="T", uri="https://example.org/r"))
    searcher = gemini("found", candidates=[Obj(grounding_metadata=Obj(grounding_chunks=[chunk, chunk]))])
    found = searcher.web_search("q", model="m", max_results=1)
    assert found["answer"] == "found" and [{k: r[k] for k in ("title", "url", "snippet")} for r in found["results"]] == [{"title": "T", "url": "https://example.org/r", "snippet": ""}]
    assert (searcher.call_count, searcher.tokens_in) == (1, 5)


# ---- prompt specs (collaborators injected) ----------------------------------------------------------------------------

def test_prompt_spec_renders_with_injected_tiers_and_hook_and_the_no_em_dash_rule():
    from hubofhubs.world.model_plumbing.prompt_spec import NO_EM_DASH_RULE, US_SPELLING_RULE, PromptRegistry, bind_spec_class, with_us_spelling_rule
    seen = []
    spec_class = bind_spec_class(("fast", "best"), seen.append)
    registry = PromptRegistry(spec_class)
    spec = registry.declare("t.demo", solution="s", metric="m", tier="fast", cache_layer="none", template="Say hi to {name}.")
    assert spec.inputs == ("name",) and registry.get("t.demo") is spec
    text = registry.render("t.demo", name="Ann")
    assert text.endswith(NO_EM_DASH_RULE + "\n\n" + US_SPELLING_RULE) and text.count(NO_EM_DASH_RULE) == 1 and seen == ["t.demo"]
    assert text.count(US_SPELLING_RULE) == 1 and "English" in US_SPELLING_RULE and seen == ["t.demo"]
    assert with_us_spelling_rule(text) == text
    quiet = registry.declare("t.quiet", solution="s", metric="m", tier="fast", cache_layer="none", template="Reply yes or no.", writes_text=False)
    assert registry.render("t.quiet") == "Reply yes or no."
    with pytest.raises(ValueError):
        spec.render()
    with pytest.raises(ValueError):
        spec_class(id="t.bad", solution="s", metric="m", tier="huge", cache_layer="none", template="x")
    with pytest.raises(ValueError):
        registry.register(spec_class(id="t.demo", solution="s", metric="m", tier="best", cache_layer="none", template="y"))
    with pytest.raises(KeyError):
        registry.get("t.none")


# ---- failover beyond a quota: no credit, timeout, outage, and a fallback model of another provider -------------------------

CREDIT = Exception("Error code: 400 - Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing.")


def test_no_credit_timeout_and_outage_fail_over_to_a_configured_fallback_model_of_another_provider():
    for failure in (CREDIT, TimeoutError("request timed out"), Exception("503 Service Unavailable"), QUOTA):
        down, up = Flaky({"claude-x": failure}), Flaky()
        mp = MultiProvider(down, {"anthropic": down, "gemini": up}, fallback_models=("gemini-y",))
        assert mp.answer([], model="claude-x") == "answered by gemini-y" and down.calls == ["claude-x"] and up.calls == ["gemini-y"]


def test_failover_stops_at_a_bad_request_and_raises_when_no_configured_model_is_healthy():
    down, up = Flaky({"claude-x": ValueError("invalid request: messages")}), Flaky()
    with pytest.raises(ValueError):
        MultiProvider(down, {"anthropic": down, "gemini": up}, fallback_models=("gemini-y",)).answer([], model="claude-x")
    assert not up.calls
    both = Flaky({"claude-x": CREDIT, "gemini-y": Exception("503 overloaded")})
    with pytest.raises(Exception, match="overloaded"):
        MultiProvider(both, {"anthropic": both, "gemini": both}, fallback_models=("gemini-y",)).answer([], model="claude-x")
    assert both.calls == ["claude-x", "gemini-y"]


def test_the_solution_order_rule_is_shared_text_without_em_dashes():
    from hubofhubs.world.model_plumbing.prompt_spec import SOLUTION_ORDER_RULE
    assert "priority order for the intent" in SOLUTION_ORDER_RULE and "sub-intent" in SOLUTION_ORDER_RULE
    assert "—" not in SOLUTION_ORDER_RULE and "quest" not in SOLUTION_ORDER_RULE.lower()
