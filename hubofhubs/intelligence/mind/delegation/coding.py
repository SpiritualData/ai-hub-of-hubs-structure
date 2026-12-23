"""The arm of Change a project's code: what applies is worked out from the files, handed to whoever writes, and read again when the work is judged.

The parts are ESOI's: which solution a file belongs to, which rules and measures apply (``change_selection``) and how they make one result (``measure-change-quality``). A project has nothing to write for
this except its own records: the files its solutions are made of, its standards and their tags, and the pictures of its screens. The model calls are made here."""
import re
from pathlib import Path
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

STRUCTURE_FIT, SCREEN_QUALITY = "measure-structure-fit", "measure-screen-quality"
NEW_STRUCTURE = re.compile(r"^(?:async def|def|class|export (?:default )?(?:async )?(?:function|class|const|interface|type)|function) \w+", re.M)
SHOWN_CHARS = 24000          # of the lines written, what a judge is shown
ROUNDS = 2                   # how often work is sent back before it is reported as it stands
Made = Tuple[bool, str]


def files_in(goal: str, root: Path) -> List[str]:
    """The files a goal names that the project has: what is known to change before anything is written."""
    named = [n.rstrip(".") for n in re.findall(r"[\w@()./-]+\.\w{1,5}\b", goal)]
    inside = [str(Path(n).relative_to(root)) if n.startswith(f"{root}/") else n for n in named]
    return list(dict.fromkeys(n for n in inside if not n.startswith("/") and (root / n).is_file()))


def changed_in(root: Path) -> List[str]:
    from esoi.understanding.spec_search.standards_check import git
    return list(dict.fromkeys([*git(root, "diff", "--name-only", "--diff-filter=ACMR", "HEAD").splitlines(), *git(root, "ls-files", "--others", "--exclude-standard").splitlines()]))


@implementation("change-a-projects-code", "rules_then_rating")
class RulesThenRating:
    """``brief`` before, ``rate`` after, and ``change`` for the whole of it with the caller's worker. ``measures`` replaces or adds what makes a measure: ``{measuring solution id: (root, selection, lines) ->
    (passed, why)}``. Only a measure that a tag of the project calls for can stop the work: on real changes of code, with a brief filled by code, structure fit refused nearly everything, good work included.
    ``deciding``: the rules a project has shown its judge to be right about; a model's word on any other rule is advice."""
    REQUIRES = ()     # git and the project's own records; a model only when a measure needs one

    def __init__(self, ask: Optional[Callable[[str], str]] = None, measures: Optional[Mapping[str, Callable[..., Made]]] = None, deciding: Sequence[str] = ()):
        self.ask, self.deciding = ask, tuple(deciding)
        self.measures = {SCREEN_QUALITY: self.screens, STRUCTURE_FIT: self.structure, **(measures or {})}

    def model(self) -> Callable[[str], str]:
        if self.ask is None:
            import hubofhubs
            from hubofhubs.intelligence.critical_thinking.esoi_application.structure_fit import CHEAPEST_TIER
            from hubofhubs.world.model_plumbing.interface import ModelPlumbing
            plumbing = hubofhubs.run(ModelPlumbing)
            self.ask = lambda prompt: plumbing.ask(prompt, CHEAPEST_TIER)
        return self.ask

    def brief(self, root: str, files: Sequence[str] = (), goal: str = "") -> str:
        """What whoever writes is told first: whose solution it is, the rules, and how it will be judged. When no file is known yet, the standards the goal's words point to."""
        from esoi.understanding.spec_search import change_selection, standards_nav
        base = Path(root).resolve()
        named = list(files) or files_in(goal, base)
        if named:
            return change_selection.select(base, named).brief()
        owned = standards_nav.find_root(base)
        return standards_nav.for_task(owned, goal) if owned and goal else ""

    def rate(self, root: str, files: Sequence[str] = (), advise: bool = False) -> Dict[str, Any]:
        """The verdict on what is written now and not committed. ``files``: those of this piece of work, in a folder where others work too (all that changed by default). ``advise`` also has a model read
        each rule and the structure of what is new, which costs two calls and stops nothing, unless a rule is one of ``deciding`` or a tag of the project calls for the measure."""
        from esoi.optimization.provide_measuring_solutions.measuring.change_quality import interface as quality
        from esoi.understanding.spec_search import change_selection
        base = Path(root).resolve()
        touched = [f for f in (files or changed_in(base)) if (base / f).is_file()]
        lines = change_selection.written(base)
        chosen = change_selection.select(base, touched, lines)
        why: Dict[str, str] = {}
        made: Dict[str, bool] = {}
        for measure in (m for m in chosen.measures if m in self.measures):
            try:
                made[measure], why[measure] = self.measures[measure](base, chosen, lines)
            except Exception as error:  # noqa: BLE001 -- a measure that could not be made is owed, never passed and never refused
                why[measure] = f"could not be made: {error}"
        asked = chosen.rules if advise else [r for r in chosen.rules if r.id in self.deciding]
        readings = []
        if asked:
            try:
                readings = quality.read(self.model()(quality.prompt(asked, self.shown(chosen, lines))), asked)
            except Exception as error:  # noqa: BLE001 -- rules that could not be read are said to be, and stop nothing
                why["rules"] = f"could not be read: {error}"
        if advise and STRUCTURE_FIT not in chosen.measures:
            try:
                sound, why[STRUCTURE_FIT] = self.measures[STRUCTURE_FIT](base, chosen, lines)
                readings += [] if sound else [quality.Reading(STRUCTURE_FIT, quality.BROKEN, why[STRUCTURE_FIT])]
            except Exception as error:  # noqa: BLE001 -- the same: advice that could not be made is said to be
                why[STRUCTURE_FIT] = f"could not be made: {error}"
        verdict = quality.together(chosen, readings, made, self.deciding).as_dict()
        return {**verdict, "why": why, "key": chosen.key(), "owners": [o.solution for o in chosen.owners], "rules": [r.id for r in chosen.rules], "files": touched}

    def change(self, goal: str, root: str, work: Callable[[str], Any], files: Sequence[str] = (), rounds: int = ROUNDS) -> Dict[str, Any]:
        """The whole of it: the brief, the caller's worker, the verdict, and the work sent back with what is missing, at most ``rounds`` times. What still fails is returned as it is and never called done.
        Files that others had already changed are left out, unless ``files`` names them."""
        base = Path(root).resolve()
        others = set(changed_in(base)) - set(files)
        reports = [work("\n\n".join(x for x in (goal, self.brief(root, files, goal)) if x))]
        sent_back = 0
        while True:
            mine = [f for f in changed_in(base) if f not in others]
            verdict = self.rate(root, mine) if mine else {"passed": True, "refused_by": [], "owed": [], "advice": [], "why": {}, "files": []}
            if verdict["passed"] or sent_back >= rounds:
                return {**verdict, "sent_back": sent_back, "reports": reports}
            missing = "\n".join(f"- {m}: {verdict['why'].get(m, 'not made')}" for m in [*verdict["refused_by"], *verdict["owed"]])
            reports.append(work(f"The work is not done yet. What is missing:\n{missing}\n\nMend that and nothing else.\n\nTHE GOAL\n{goal}"))
            sent_back += 1

    # --- the measures --------------------------------------------------------------------------------------------------------------

    def shown(self, chosen: Any, lines: Callable[[str], str]) -> str:
        text = "\n\n".join(f"{f}\n{lines(f)}" for f in chosen.files if lines(f))
        return text if len(text) <= SHOWN_CHARS else text[:SHOWN_CHARS] + "\n(the rest is not shown)"

    def screens(self, root: Path, chosen: Any, lines: Callable[[str], str]) -> Made:
        """No model here: the project photographs and rates its own screens, and this reads whether each changed one has a rating that counts."""
        from esoi.understanding.spec_search import standards_check
        owed = standards_check.unrated_on_disk([root / f for f in chosen.files])
        return not owed, "\n".join(owed)

    def structure(self, root: Path, chosen: Any, lines: Callable[[str], str]) -> Made:
        """Structure fit of what is new. A change that adds no function or class creates no structure, and nothing is asked."""
        from esoi.optimization.provide_measuring_solutions.measuring.structure_fit import interface as fit, rate_implementation
        from esoi.structure.intent_registry import config as config_module
        from esoi.understanding.spec_search import change_selection
        new = [f"{f}: {name}" for f in chosen.files for name in NEW_STRUCTURE.findall(lines(f))]
        if not new:
            return True, "it adds no structure"
        solution = change_selection.records(root).solutions.get(chosen.owners[0].solution, {}) if chosen.owners else {}
        brief = rate_implementation.brief_for_change(config_module.load(root), solution, "Adds " + "; ".join(new[:12]) + "\n" + self.shown(chosen, lines)[:4000])
        if brief.lacks():
            raise ValueError("the project's records do not state: " + ", ".join(brief.lacks()))
        found = fit.rate(brief, self.model())
        return found.passed, "; ".join(f"{a.area} {a.level}: {a.reason}" for a in found.answers)
