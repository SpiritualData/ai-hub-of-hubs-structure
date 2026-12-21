"""``StrReplaceEditRunner`` of the hub: one call in the exact string replacement format of Claude Code's Edit tool (old_string and new_string, each old_string occurring
exactly once), applied through the writer boundary, one retry. Same provider, tier rule and model as ``fast_edit``."""
from file_edit_goals.score import DayChooser, SandboxWriter, claude_provider, tier_of

PAID = True


def build(meter, tier=None):
    from hubofhubs.world.model_plumbing.model_tier_chooser.tier_registry import TierRegistry
    from hubofhubs.world.tools.file_editing.str_replace_edit import StrReplaceEditRunner
    tier = tier_of(tier)
    provider, model = claude_provider(meter, tier)

    def run(kind, args):
        runner = StrReplaceEditRunner(provider=provider, writer=SandboxWriter(args["root"]), registry=TierRegistry(DayChooser()))
        return runner.run_goal(goal=args["goal"], brief=args["goal"], model=model)
    return run
