"""The ranked report with a fast-tier model finding the risk tags of each step the rules cannot settle. The model is the fast tier on the operator's Claude CLI login: no key, no API, no tools."""
from hubofhubs.intelligence.nervous_system.class_detector import ModelClassDetector
from hubofhubs.intelligence.nervous_system.ranked_report import RankedReport

PAID = True


def build(meter):
    from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
    from hubofhubs.world.tools.delegated_agent_sessions import providers
    from watch_for_risk import score
    model = providers.model_for("anthropic", "fast")
    meter.model = model
    provider = meter.wrap(ClaudeCliProvider(claude_path="claude"), ("plan",))
    return score.adapt(lambda: RankedReport(detector=ModelClassDetector(provider, model=model)), meter)
