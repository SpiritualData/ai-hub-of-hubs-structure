"""The deep prompt budget: a consumer's own value wins, then the default it registers, then the library's; a model's window caps all of them (offline)."""
from hubofhubs.api import prompt_budget


def test_the_configured_value_then_the_registered_default_then_the_librarys_and_the_window_caps_them():
    try:
        assert prompt_budget.resolve_deep_prompt_budget() == prompt_budget.DEFAULT_DEEP_PROMPT_TOKEN_BUDGET
        prompt_budget.set_configured_budget(lambda: 90_000)
        assert prompt_budget.resolve_deep_prompt_budget() == 90_000
        assert prompt_budget.resolve_deep_prompt_budget(50_000) == 50_000
        prompt_budget.set_configured_budget(lambda: 10_000_000)
        assert prompt_budget.resolve_deep_prompt_budget(model="sonnet") <= prompt_budget.max_prompt_tokens_for("sonnet")
    finally:
        prompt_budget.set_configured_budget(None)


def test_blocks_are_counted_and_only_the_last_is_kept():
    start, end = prompt_budget.updates_markers()
    text = f"intro\n{start}\nold\n{end}\nmiddle\n{start}\nnew\n{end}\n"
    assert prompt_budget.count_blocks(text) == 2
    assert "old" not in prompt_budget.keep_last_block(text) and "new" in prompt_budget.keep_last_block(text)
