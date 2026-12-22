"""A consumer states its deployment's settings once and every runner, prompt composition and session lookup uses them (offline)."""
from hubofhubs.world.tools.delegated_agent_sessions import contract, session
from hubofhubs.world.tools.delegated_agent_sessions.settings import GoalSettings, resolve_goal_settings, set_default_goal_settings
from hubofhubs.world.tools.delegated_agent_sessions.subprocess_runner import SubprocessConfig, SubprocessGoalRunner


def test_the_registered_settings_are_used_when_none_is_passed_and_clearing_restores_the_defaults():
    try:
        set_default_goal_settings(lambda: GoalSettings(deep_timeout_seconds=123.0, claude_config_dir="/cfg"))
        assert contract.resolve_deep_timeout_seconds(None) == 123.0
        assert SubprocessGoalRunner(SubprocessConfig(working_dir="/w")).goal_settings().claude_config_dir == "/cfg"
        assert str(session.claude_project_bases("/w")[0]) == "/cfg/projects"
        assert contract.resolve_deep_timeout_seconds(5.0) == 5.0, "a value the caller passes still wins"
    finally:
        set_default_goal_settings(None)
    assert resolve_goal_settings(None).claude_config_dir is None and resolve_goal_settings(None).deep_timeout_seconds is None


def test_the_registered_translator_is_used_when_none_is_passed():
    try:
        contract.set_cli_model_translator(lambda model: "sonnet" if model == "label" else None)
        assert contract.cli_safe_model("label") == "sonnet"
        assert contract.cli_safe_model("label", lambda m: "opus") == "opus"
    finally:
        contract.set_cli_model_translator(None)
    assert contract.cli_safe_model("label") is None
