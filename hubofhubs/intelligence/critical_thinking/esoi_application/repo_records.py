"""A records location for ESOI Application over a records root the esoi library reads (a folder with an ``esoi.toml``).

It reads the solutions and the knowledge items through the library. It writes three things through the library's own writer, never by hand: a field of a
specification (``esoi.structure.intent_registry.rowedit.set_fields``, with the author named by ``by``: ``person`` or ``ai``, default ``ai``; a field a
person wrote is refused, ``HumanFieldProtected``, unless the edit says ``replace_human: True`` and ``by == "person"``), a milestone's latest work and
artifacts (rewritten whole, ``esoi.structure.intent_registry.milestone_work.write``; never protected, any actor may rewrite it), and a knowledge item
(``esoi.understanding.solution_consideration.knowledge.add``, ensure-one, sourced). After a write the kept network of that root is dropped, so the next
request's prompts carry the change. Standard library plus ``esoi``."""
from pathlib import Path
from typing import Any, Dict, Mapping

from hubofhubs.intelligence.subconscious.relevant_solutions.network import forget, network_of


class RepoRecords:
    """The records under ``root``; ``writes_knowledge`` False holds every edit as proposed (a read-only location)."""

    def __init__(self, root: Any, writes_knowledge: bool = True):
        self.root, self.writes_knowledge = str(root), writes_knowledge

    def read(self, subject: str = "") -> Mapping[str, Mapping[str, Mapping[str, Any]]]:
        network = network_of(self.root)
        tables: Dict[str, Dict[str, Dict[str, Any]]] = {"solutions": {sid: dict(row) for sid, row in network.net.solutions.items()}, "knowledge": {}}
        try:
            from esoi.understanding.solution_consideration import knowledge
            tables["knowledge"] = {str(item.get("id")): dict(item) for item in knowledge.all_items(network.config)}
        except ImportError:
            pass
        return tables

    def apply(self, edit: Mapping[str, Any]) -> Mapping[str, Any]:
        op = edit.get("op")
        if not self.writes_knowledge:
            return {"status": "proposed", "reason": "this records location is read-only; the edit waits for a person"}
        if op == "set":
            return self.set_field(edit)
        if op == "milestone_work":
            return self.write_milestone_work(edit)
        if op != "add" or edit.get("table") != "knowledge":
            return {"status": "proposed", "reason": "only a field edit, a milestone's latest work or a knowledge item is written here; this edit waits for a person or the records tool"}
        try:
            from esoi.structure.intent_registry import config as config_module
            from esoi.understanding.solution_consideration import knowledge
        except ImportError:
            return {"status": "proposed", "reason": "the installed esoi has no knowledge records yet; the item waits"}
        fields = dict(edit.get("fields") or {})
        ids = [s for s in str(fields.get("solution_ids") or "").split(";") if s]
        item = {"claim": fields.get("claim", ""), "kind": fields.get("kind", "lesson"), "source": fields.get("source", ""), "solution_ids": ids,
                "status": fields.get("status", "active")}
        knowledge_id, created = knowledge.add(config_module.load(Path(self.root)), item)
        forget(self.root)
        return {"status": "applied" if created else "unchanged", "target": knowledge_id}

    def config(self):
        from esoi.structure.intent_registry import config as config_module
        return config_module.load(Path(self.root))

    def set_field(self, edit: Mapping[str, Any]) -> Mapping[str, Any]:
        """``{"op": "set", "target": <specification id>, "field": ..., "value": ..., "by": "person" | "ai", "replace_human": bool}``: written through
        ``rowedit.set_fields`` wherever the specification lives (any kind: a problem, an ideal, a solution, an implementation or a metric), so no table
        name is needed. Refused with the library's own message when the id or the field is unknown, or when the field is a person's and ``by`` is not
        ``person`` with ``replace_human``."""
        try:
            from esoi.structure.intent_registry import rowedit
        except ImportError:
            return {"status": "proposed", "reason": "the installed esoi has no row writer yet; the edit waits"}
        target, field = str(edit.get("target") or ""), str(edit.get("field") or "")
        by, replace_human = str(edit.get("by") or "ai"), bool(edit.get("replace_human", False))
        try:
            _, done = rowedit.set_fields(self.config(), target, {field: edit.get("value")}, by=by, replace_human=replace_human)
        except (rowedit.UnknownField, KeyError, ValueError) as exc:    # ValueError covers authorship.HumanFieldProtected
            return {"status": "refused", "reason": str(exc)}
        forget(self.root)
        before, _ = done.get(field, ("", ""))
        return {"status": "applied", "before": before} if field in done else {"status": "unchanged"}

    def write_milestone_work(self, edit: Mapping[str, Any]) -> Mapping[str, Any]:
        """``{"op": "milestone_work", "target": "<solution id>#<milestone key>", "work": ..., "artifacts": ..., "by": ...}``: rewrites that milestone's
        latest work and artifacts whole, through ``milestone_work.write``; neither field is protected, so any actor may rewrite it without
        ``replace_human``."""
        try:
            from esoi.structure.intent_registry import milestone_work, milestones, rowedit
        except ImportError:
            return {"status": "proposed", "reason": "the installed esoi has no milestone work table yet; the edit waits"}
        mid = str(edit.get("target") or "")
        sid, key = milestones.split_id(mid)
        if not sid or not key:
            return {"status": "refused", "reason": f"{mid!r} is not a milestone id (<solution id>#<milestone key>)"}
        found = rowedit.locate(self.config(), sid)
        if found is None:
            return {"status": "refused", "reason": f"no specification has the id {sid!r}"}
        milestone_work.write(found.folder, mid, str(edit.get("by") or "ai"), edit.get("work"), edit.get("artifacts"))
        forget(self.root)
        return {"status": "applied"}
