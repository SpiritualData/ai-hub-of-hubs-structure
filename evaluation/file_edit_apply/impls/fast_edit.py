"""The hub's selected arm, ``fast_edit``, on these cases: whole-file rewrite up to 400 lines, Aider SEARCH/REPLACE blocks above that, one model call and
one retry. Same provider, tier rule and model as ``file_edit_goals``; the arm name carries a tier other than fast (``fast_edit@tier=balanced``)."""
from file_edit_goals.score import DayChooser, SandboxWriter, claude_provider, tier_of

PAID = True


def build(meter, tier=None):
    from hubofhubs.world.model_plumbing.model_tier_chooser.tier_registry import TierRegistry
    from hubofhubs.world.tools.file_editing.fast_edit import FastEditRunner
    tier = tier_of(tier)
    provider, model = claude_provider(meter, tier)

    def run(kind, args):
        runner = FastEditRunner(provider=provider, writer=SandboxWriter(args["root"]), registry=TierRegistry(DayChooser()))
        return runner.run_goal(goal=args["goal"], brief=args["goal"], model=model)
    return run
