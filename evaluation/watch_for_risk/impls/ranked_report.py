"""The ranked report: by rule alone (``ranked_report``), or with a model tier reading each step the rules cannot settle (``ranked_report@detector=fast``). The model is the
tier's model on the operator's Claude CLI login: no key, no API, no tools."""
from hubofhubs.intelligence.nervous_system.ranked_report import RankedReport

PAID = True


def build(meter, detector=""):
    from watch_for_risk import score
    if not detector:
        return score.adapt(RankedReport, meter)
    from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
    from hubofhubs.world.model_plumbing.via_vendor import ViaVendor
    from hubofhubs.world.tools.delegated_agent_sessions import providers
    meter.model = providers.model_for("anthropic", detector)
    plumbing = ViaVendor(meter.wrap(ClaudeCliProvider(claude_path="claude"), ("answer",)), None, tiers={detector: meter.model})
    return score.adapt(lambda: RankedReport(detector=detector, plumbing=plumbing), meter)
