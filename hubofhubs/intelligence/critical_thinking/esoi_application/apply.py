"""ESOI Application: applies one proposed change to the specs and metrics it is handed, as an edit to a record field and never as a longer prompt,
and says exactly what changed. What an AI writes into a specification is held to structure fit first. Standard library plus ``esoi``."""
import re
from typing import Any, Dict, List, Mapping, Optional, Tuple

from esoi import Lazy, implementation

from hubofhubs.intelligence.critical_thinking.esoi_application.interface import RecordsSource
from hubofhubs.intelligence.critical_thinking.esoi_application import structure_fit
from hubofhubs.world.model_plumbing.interface import ModelPlumbing

EDITABLE = {"spec_edit": "solutions", "metric_edit": "metrics", "quality_profile_edit": "profiles", "risk_weights_edit": "risk_weights", "ask_policy_edit": "policies", "problem_edit": "problems", "ideal_edit": "ideals",
            "implementation_edit": "implementations", "intent_edit": "intents"}
ADDING = ("record_add", "milestone_add")
REMOVING = ("record_retire", "record_undo")
ADDABLE = ("intents", "problems", "ideals", "solutions", "implementations", "metrics", "knowledge")
WORK_EDIT = "milestone_work"
STRUCTURAL = ("description", "purpose", "approach", "formula", "out_of_scope", "name")     # the fields whose text shapes the structure; readings and settings are not rated
STRUCTURAL_TABLES = ("problems", "ideals", "solutions", "implementations", "metrics")
EM_DASH = "—"
NO_SUCH_MILESTONE = "no milestone of that solution says this; give its sentence exactly as it stands"


class TableRecords:
    """The default records location: tables held in memory, ``{table: {record id: {column: value}}}``, copied on construction so a refused or proposed
    change leaves the caller's records as they were. Writing them back to files is the caller's."""

    def __init__(self, records: Optional[Mapping[str, Mapping[str, Mapping[str, Any]]]] = None):
        self.tables = {table: {key: dict(row) for key, row in rows.items()} for table, rows in (records or {}).items()}
        self.earlier: Dict[str, List[Tuple[str, Any]]] = {}      # record id: the (field, value before) of each field edit made here, oldest first

    def read(self, subject: str = "") -> Mapping[str, Mapping[str, Mapping[str, Any]]]:
        return self.tables

    def apply(self, edit: Mapping[str, Any]) -> Mapping[str, Any]:
        table, target = str(edit["table"]), str(edit["target"])
        rows = self.tables.setdefault(table, {})
        if edit["op"] == "set":
            row = rows[target]
            before = row.get(edit["field"])      # a class-scoped threshold of an ask policy, or a weight for a risk class, may be new on the row
            row[edit["field"]] = edit["value"]
            self.earlier.setdefault(target, []).append((edit["field"], before))
            return {"status": "applied", "before": before}
        if edit["op"] == "retire":
            if rows[target].get("archived"):
                return {"status": "unchanged"}
            rows[target]["archived"] = str(edit["why"])
            return {"status": "applied"}
        if edit["op"] == "undo":
            if not self.earlier.get(target):
                return {"status": "refused", "reason": "no earlier value of this record is kept, so there is nothing to put back"}
            field, before = self.earlier[target].pop()
            now, rows[target][field] = rows[target].get(field), before
            return {"status": "applied", "field": field, "before": now, "after": before}
        if edit["op"] == "add":
            if target in rows:
                return {"status": "unchanged"}
            rows[target] = dict(edit["fields"])
            return {"status": "applied"}
        row = rows[target]     # a milestone: one more sentence in the solution's milestones text, once, or one that is dropped
        lines = [line for line in str(row.get("milestones") or "").split("\n") if line.strip()]
        if dict(edit.get("fields") or {}).get("dropped"):
            if edit["key"] not in lines:
                return {"status": "refused", "reason": NO_SUCH_MILESTONE}
            row["milestones"] = "\n".join(line for line in lines if line != edit["key"])
            return {"status": "applied", "before": edit["key"]}
        if edit["key"] in lines:
            return {"status": "unchanged"}
        row["milestones"] = "\n".join(lines + [edit["key"]])
        return {"status": "applied"}


@implementation("apply-changes-to-esoi-specifications", "record_field_edit")
class RecordFieldEdit:
    """Sets the one field a change names on the one record it names, or adds one record or milestone once (ensure-one), in the table its kind belongs to
    (problems, ideals, solutions, implementations, metrics, quality profiles), at the records location it is given. It refuses a change whose target, field
    or kind does not exist, whose value is empty or carries an em dash, and says why; a refused change leaves every record as it was, and a change the
    location holds for a person's approval is reported as proposed, never as applied. It also takes a record out of use with its reason (``record_retire``, nothing is
    deleted) and puts back what a record said before its latest change (``record_undo``). ``words`` on a change are the person's own words asking for it: they go to the
    location unchanged, which decides what they allow and keeps them with the change. Text an AI writes into a specification is first rated for structure fit by the
    cheapest model tier, when the location can say what it is judged from (``brief``): a refused write has the part the refusal names mended once and is otherwise
    refused; the rating is kept with the implementation it describes."""
    REQUIRES = ()     # the records are a constructor argument

    def __init__(self, records: Optional[Mapping[str, Mapping[str, Mapping[str, Any]]]] = None, source: Optional[RecordsSource] = None,
                 plumbing: Lazy[ModelPlumbing] = None):
        self.plumbing = plumbing
        self.source: RecordsSource = source if source is not None else TableRecords(records)

    @property
    def records(self) -> Mapping[str, Mapping[str, Mapping[str, Any]]]:
        return self.source.read("")

    def read(self, subject: str = "") -> Mapping[str, Mapping[str, Mapping[str, Any]]]:
        return self.source.read(subject)

    def apply(self, change: Mapping[str, Any]) -> Mapping[str, Any]:
        edit = dict(change.get("edit") or change)
        subject = str(change.get("subject") or edit.get("subject") or "")
        kind = str(edit.get("kind") or "")
        by, replace_human = str(edit.get("by") or "ai"), bool(edit.get("replace_human", False))
        if kind in ADDING:
            return self.add(subject, kind, edit)
        if kind in REMOVING:
            return self.remove(subject, kind, edit, by)
        if kind == WORK_EDIT:
            return self.work(subject, edit, by)
        table = EDITABLE.get(kind)
        if table is None:
            return refused("the change kind " + repr(edit.get("kind")) + " is not an edit to a spec, a metric or a quality profile")
        row = self.source.read(subject).get(table, {}).get(str(edit.get("target") or ""))
        if row is None:
            return refused("no " + table + " record named " + repr(edit.get("target")))
        field = str(edit.get("field") or "")
        first_threshold = table == "policies" and re.fullmatch(r"(?:proceed_up_to|decline_from):[a-z_]+", field)      # a person's first threshold for one risk class adds that field
        first_weight = table == "risk_weights" and re.fullmatch(r"[a-z_]+", field)                                      # and so does their first weight for one risk class
        if field not in row and not (first_threshold or first_weight):
            return refused(table + " record " + repr(edit.get("target")) + " has no field " + repr(field))
        value = edit.get("value")
        if value is None or not str(value).strip():
            return refused("the new value is empty")
        if EM_DASH in str(value):
            return refused("the new value carries an em dash")
        value, fit_report, keep = self.fitting(table, str(edit["target"]), field, value, by, row)
        if fit_report.get("passed") is False:
            return {**refused("structure fit refuses it: " + fit_report["refusal"]), "structure_fit": fit_report}
        answer = self.source.apply({"op": "set", "subject": subject, "table": table, "target": str(edit["target"]), "field": field, "value": value,
                                     "by": by, "replace_human": replace_human, **said_words(edit)})
        return rated(report(answer, {"table": table, "target": str(edit["target"]), "field": field, "after": value}), fit_report, keep)

    def fitting(self, table: str, target: str, field: str, value: Any, by: str, row: Mapping[str, Any]) -> Tuple[Any, Dict[str, Any], Any]:
        """``(value to write, structure fit report or {}, how to keep the rating or None)`` for one text about to be written."""
        brief_of = getattr(self.source, "brief", None)
        if by == "person" or self.plumbing is None or brief_of is None or table not in STRUCTURAL_TABLES or field not in STRUCTURAL:
            return value, {}, None
        try:
            brief = brief_of(table, target, field, str(value), row)
        except Exception as error:      # a supporting check never stops the write
            return value, {"rated": False, "passed": None, "why": f"not rated: {error}"}, None
        if brief is None:
            return value, {}, None
        written, found, judged, out = structure_fit.check_write(brief, str(value), lambda prompt: self.plumbing.ask(prompt, structure_fit.CHEAPEST_TIER))
        keep = None
        if found is not None and table == "implementations":
            keep = lambda: self.source.keep_fit(target, found, judged)
        return written, out, keep

    def remove(self, subject: str, kind: str, edit: Mapping[str, Any], by: str) -> Dict[str, Any]:
        """``record_retire`` (needs ``why``) and ``record_undo`` (the latest change of the record is taken back), on the record ``target`` wherever it lives."""
        target = str(edit.get("target") or "")
        table = next((name for name, rows in self.source.read(subject).items() if target in rows), "")
        if not target or not table:
            return refused("no record named " + repr(edit.get("target")))
        if kind == "record_undo":
            answer = self.source.apply({"op": "undo", "subject": subject, "table": table, "target": target, "by": by, **said_words(edit)})
            return report(answer, {"table": table, "target": target, "field": str(answer.get("field") or ""), "after": answer.get("after"), "undone": True})
        why = str(edit.get("why") or "").strip()
        if not why:
            return refused("a retirement needs why, so the reason is kept")
        if EM_DASH in why:
            return refused("the reason carries an em dash")
        answer = self.source.apply({"op": "retire", "subject": subject, "table": table, "target": target, "why": why, "by": by, **said_words(edit)})
        return report(answer, {"table": table, "target": target, "retired": True})

    def work(self, subject: str, edit: Mapping[str, Any], by: str) -> Dict[str, Any]:
        """A ``milestone_work`` edit: rewrites a milestone's latest work and artifacts whole; neither needs ``replace_human``."""
        target = str(edit.get("target") or "")
        if "#" not in target:
            return refused("a milestone_work edit names its target as <solution id>#<milestone key>, not " + repr(target))
        work = edit.get("work")
        if work is not None and not str(work).strip():
            return refused("the new latest work is empty")
        answer = self.source.apply({"op": "milestone_work", "subject": subject, "target": target, "work": work, "artifacts": edit.get("artifacts"), "by": by})
        return report(answer, {"table": "milestone_work", "target": target, "field": "latest_work", "after": work})

    def add(self, subject: str, kind: str, edit: Mapping[str, Any]) -> Mapping[str, Any]:
        """Ensure-one: the record (or milestone) named by ``key`` exists afterwards, created if it was not there and left alone if it was."""
        key = str(edit.get("key") or "").strip()
        fields = {str(name): value for name, value in dict(edit.get("fields") or {}).items()}
        if not key:
            return refused("an addition needs a key that says which record it is, so a repeat adds nothing")
        if any(value is None or not str(value).strip() for value in fields.values()):
            return refused("a new value is empty")
        if EM_DASH in key or any(EM_DASH in str(value) for value in fields.values()):
            return refused("the new value carries an em dash")
        if kind == "milestone_add":
            table, target = "solutions", str(edit.get("target") or "")
            if target not in self.source.read(subject).get(table, {}):
                return refused("no solutions record named " + repr(edit.get("target")))
            answer = self.source.apply({"op": "milestone", "subject": subject, "table": table, "target": target, "key": key, "fields": fields, **said_words(edit)})
            return report(answer, {"table": table, "target": target, "field": "milestones", "after": key})
        table = str(edit.get("table") or "")
        if table not in ADDABLE:
            return refused("no records of the table " + repr(edit.get("table")) + " can be added")
        if not fields:
            return refused("an addition needs the fields of the new record")
        field = next((name for name in STRUCTURAL if name in fields), "")
        fit_report, keep = {}, None
        if field and key not in self.source.read(subject).get(table, {}):
            fields[field], fit_report, keep = self.fitting(table, key, field, fields[field], str(edit.get("by") or "ai"), fields)
            if fit_report.get("passed") is False:
                return {**refused("structure fit refuses it: " + fit_report["refusal"]), "structure_fit": fit_report}
        answer = self.source.apply({"op": "add", "subject": subject, "table": table, "target": key, "key": key, "fields": fields, **said_words(edit)})
        return rated(report(answer, {"table": table, "target": str(answer.get("target") or key), "fields": fields}), fit_report, keep)


@implementation("apply-changes-to-esoi-specifications", "append_to_description")
class AppendToDescription:
    """Adds the change as a sentence to the end of the record's description: the longer-prompt way, where each correction makes the text longer and no field
    is edited."""
    REQUIRES = ()     # the records are a constructor argument

    def __init__(self, records: Optional[Mapping[str, Mapping[str, Mapping[str, Any]]]] = None):
        self.records = {table: {key: dict(row) for key, row in rows.items()} for table, rows in (records or {}).items()}

    def read(self, subject: str = "") -> Mapping[str, Mapping[str, Mapping[str, Any]]]:
        return self.records

    def apply(self, change: Mapping[str, Any]) -> Mapping[str, Any]:
        edit = dict(change.get("edit") or change)
        table = EDITABLE.get(str(edit.get("kind") or ""))
        row = self.records.get(table or "", {}).get(str(edit.get("target") or ""))
        if row is None:
            return refused("no record named " + repr(edit.get("target")))
        row["description"] = str(row.get("description") or "") + " " + str(edit.get("value") or "")
        return {"applied": True, "table": table, "target": str(edit["target"]), "field": "description", "before": "", "after": row["description"]}


def rated(result: Dict[str, Any], fit_report: Mapping[str, Any], keep: Any) -> Dict[str, Any]:
    """The result with its structure fit report, the rating kept once the write has landed."""
    if not fit_report:
        return result
    out = dict(fit_report, kept=False)
    if keep is not None and result.get("applied"):
        try:
            keep()
            out["kept"] = True
        except Exception as error:
            out["why"] = f"not kept: {error}"
    return {**result, "structure_fit": out}


def said_words(edit: Mapping[str, Any]) -> Dict[str, str]:
    """The person's own words asking for the change, as the location's ``words``; nothing when the change carries none."""
    words = str(edit.get("words") or "").strip()
    return {"words": words} if words else {}


def refused(reason: str) -> Dict[str, Any]:
    return {"applied": False, "reason": reason}


def report(answer: Mapping[str, Any], said: Mapping[str, Any]) -> Dict[str, Any]:
    """What the records location answered, as the result of the change: applied (with before and after, or created or already there), proposed (held for a
    person, not done) or refused (plain reason)."""
    status = str(answer.get("status") or "")
    if status == "applied":
        out = {"applied": True, **said}
        if "before" in answer:
            out["before"] = answer["before"]
        if "fields" in said or said.get("field") == "milestones":
            out["created"] = True
        return out
    if status == "unchanged":
        return {"applied": True, **said, "created": False, "note": "already there"}
    if status == "proposed":
        return {"applied": False, "proposed": True, **{k: v for k, v in said.items() if k != "after"}, "decision": answer.get("decision"),
                "reason": "proposed, waiting for approval: " + str(answer.get("reason") or "a person has to say yes before it takes effect")}
    return refused(str(answer.get("reason") or "the records location refused the change"))
