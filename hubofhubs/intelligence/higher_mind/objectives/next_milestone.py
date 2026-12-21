"""Next unmet milestone: with no objectives given, reads them from the structure itself, the way ``esoi next --json`` does (the library's own
function, never a subprocess): the containing solution's next unmet milestone (informs priorities), then down through its sub-intents to the lowest
concrete one. Each becomes an objective row in the shape the other arms return (``id``, ``title``, ``parent``, ``depth``, ``state``, ``progress``), with
``id`` the milestone id (``<solution id>#<milestone key>``), plus ``next_target``, ``done_standard``, ``latest_work`` and ``latest_artifacts``. With
objectives given, behaves exactly as the rolled-up arm. Standard library plus the hub and ``esoi``."""
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.higher_mind.objectives.hierarchy import RolledUp, rolled_up


def row_of(entry: Mapping[str, Any], depth: int, parent: str) -> Dict[str, Any]:
    act = entry.get("act") or {}
    met = bool(entry.get("met"))
    return {"id": str(entry.get("id") or entry.get("solution_id") or ""), "title": str(entry.get("sentence") or entry.get("solution_name") or ""),
            "parent": parent, "depth": depth, "state": "met" if met else "in progress", "progress": 1.0 if met else 0.0,
            "next_target": str(entry.get("target_text") or entry.get("target") or ""), "done_standard": str(act.get("text") or ""),
            "latest_work": str(entry.get("latest_work") or ""), "latest_artifacts": str(entry.get("latest_artifacts") or "")}


def chain_rows(levels: Sequence[Mapping[str, Any]]) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    parent = ""
    for depth, entry in enumerate(levels):
        row = row_of(entry, depth, parent)
        out.append(row)
        parent = row["id"] or parent
    return out


@implementation("track-live-objectives", "next_milestone")
class NextMilestone:
    """Reads the chain from the next unmet milestone of the containing solution down through its sub-intents from the structure, each with its
    latest work and latest artifacts, and gives it as the objectives a run starts from. With objectives given, behaves as the rolled-up arm."""
    REQUIRES = ()     # standard library

    def __init__(self, root: Optional[Path] = None, subject: str = ""):
        self.root, self.subject = root, subject

    def levels(self) -> List[Dict[str, Any]]:
        """The chain ``esoi next --json`` would print for ``subject`` (a solution id, an intent id, a milestone id or '' for the top intent): the
        containing solution's next milestone (when it has one), then the subject's own, then its descent into sub-intents."""
        from esoi.structure.intent_registry import config as config_module
        from esoi.optimization.keep_metric_record import next_milestone as lib
        config = config_module.load(Path(self.root) if self.root else None)
        kind, subject_row, loaded = lib.resolve(config, self.subject)
        if kind == "error":
            return []
        if kind == "milestone":
            result = lib.milestone_result(config, loaded, subject_row, None)
            return [result["milestone"]] if "milestone" in result else []
        from esoi.structure.intent_registry import intents
        tree = intents.discover(config)
        if kind == "solution":
            found = lib.next_of(config, loaded, subject_row, None, False, tree)
            down = lib.descend(config, loaded, tree, subject_row.get("solution_id", ""), None) if found else []
            return ([found] if found else []) + [level["entry"] for level in down]
        result = lib.for_intent(config, loaded, subject_row, None, False, tree)
        return (([result["containing"]] if result["containing"] else []) + result["next"] + [level["entry"] for level in result.get("down", [])])

    def current(self, person: str = "", objectives: Sequence[Mapping[str, Any]] = ()) -> Sequence[Mapping[str, Any]]:
        if objectives:
            return rolled_up(objectives)
        return chain_rows(self.levels())

    def place(self, request: str, person: str = "", objectives: Sequence[Mapping[str, Any]] = ()) -> Mapping[str, Any]:
        objs = list(objectives) if objectives else self.current(person)
        return RolledUp().place(request, person, objs)
