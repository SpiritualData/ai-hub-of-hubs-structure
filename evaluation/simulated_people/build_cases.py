"""Rebuild cases.json for Simulated People's offline stage (source tag ``invented-neutral``, no consumer data): about twenty invented
neutral populations, each cast at several counts (one person, five, thirty, and more people than the population's grid has cells), so a
case exercises the spread only: every stated value covered when the count allows it, no two people sharing a cell while one remains
unused, a repeated seed giving the same cast, and every person coming back marked simulated with the role it was cast for. Staying in
character and agreeing with real people are for the real tiers of the metric (one person, then thirty), not this stage.

    python3 evaluation/simulated_people/build_cases.py

Standard library only."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = "invented-neutral"

POPULATIONS = [
    {"id": "recipe-site-readers", "role": "reader of a recipe site",
     "description": "people who read a recipe website looking for something to cook",
     "differences": {"cooking_level": ["beginner", "intermediate", "advanced"], "device": ["phone", "laptop"]}},
    {"id": "notes-app-newcomers", "role": "newcomer to a notes app",
     "description": "people trying a notes app for the first time",
     "differences": {"habit": ["list maker", "free writer"], "goal": ["personal notes", "work notes"]}},
    {"id": "small-project-owners", "role": "owner of a small project",
     "description": "people who own a small side project they run in their spare time",
     "differences": {"team_size": ["solo", "small team"], "stage": ["idea", "building", "launched"]}},
    {"id": "forum-delegates", "role": "delegate acting on someone else's specifications",
     "description": "people handed another person's written specification to act on in a forum",
     "differences": {"familiarity": ["new to the topic", "regular", "moderator"], "purpose": ["asking", "answering"]}},
    {"id": "budget-app-users", "role": "user of a household budgeting app",
     "description": "people who track a household budget",
     "differences": {"income_pattern": ["steady", "variable"], "planning_style": ["detailed", "loose"], "device": ["phone", "laptop"]}},
]
COUNTS = (1, 5, 30)


def total_cells(differences):
    total = 1
    for values in differences.values():
        total *= len(values)
    return total


def main():
    cases = []
    for population in POPULATIONS:
        cells = total_cells(population["differences"])
        counts = list(COUNTS) + [cells + 3]       # the last count always exceeds the grid's own cells
        for count in counts:
            kind = "beyond_grid" if count > cells else "within_grid"
            cases.append({"id": f"simulated-people-{population['id']}-{count}", "kind": kind, "source": SOURCE,
                          "args": {"role": population["role"],
                                   "population": {"description": population["description"], "differences": population["differences"]},
                                   "count": count, "seed": len(cases)}})
    (HERE / "cases.json").write_text(json.dumps(cases, indent=1) + "\n")
    print(len(cases), "cases")


if __name__ == "__main__":
    main()
