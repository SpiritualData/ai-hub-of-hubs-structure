"""Rate implementations for structure fit with the cheapest model tier and keep the ratings. Run it after recording metric results.

By default it rates the contenders of every near tie that have no rating, after which ``esoi select`` settles the tie by itself. ``--selected`` rates
every selected implementation that has none. ``--root`` names another project that keeps ESOI records. Each implementation is one model call.

    PYTHONPATH=../evolvable-structure/implementations/python python3 scripts/rate_structure.py
    PYTHONPATH=../evolvable-structure/implementations/python python3 scripts/rate_structure.py --selected --root ../another-project"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from esoi.optimization.leaderboard import arm_selection, tier_one  # noqa: E402
from esoi.structure.intent_registry import config as config_module, registry as registry_module  # noqa: E402

import hubofhubs  # noqa: E402
from hubofhubs.intelligence.critical_thinking.esoi_application import structure_fit  # noqa: E402
from hubofhubs.world.model_plumbing.interface import ModelPlumbing  # noqa: E402


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--selected", action="store_true", help="every selected implementation, not only those in a near tie")
    args = parser.parse_args(argv)
    config = config_module.load(Path(args.root).resolve())
    calls, plumbing = [], hubofhubs.run(ModelPlumbing)

    def ask(prompt: str) -> str:
        calls.append(prompt)
        return plumbing.ask(prompt, structure_fit.CHEAPEST_TIER)

    if args.selected:
        loaded = registry_module.load(config)
        chosen = [i for s in loaded.solutions if (i := arm_selection.selected_implementation(config, s, loaded))]
        outcome = structure_fit.rate_missing(config, chosen, ask)
    else:
        outcome = structure_fit.rate_ties(config, ask)
    loaded = registry_module.load(config)
    passed, refused, unrated = [], [], []
    for implementation_id, how in outcome.items():
        found = tier_one.structure_rating(config, implementation_id, loaded)
        if found is None:
            unrated.append(f"{implementation_id}: {how}")
        elif found.passed:
            passed.append(implementation_id)
        else:
            refused.append(f"{implementation_id}: " + "; ".join(f"{a.area} {a.level}: {a.reason}" for a in found.answers))
    for line in refused:
        print("refused", line)
    for line in unrated:
        print("not rated", line)
    print(f"{len(outcome)} implementations: {len(passed)} pass, {len(refused)} refused, {len(unrated)} not rated; {len(calls)} model calls")
    return 0


if __name__ == "__main__":
    sys.exit(main())
