"""The specifications of the work done in a folder: a records location that needs no set-up.

``FolderSpecifications(folder)`` is ``RepoRecords`` for the project the folder belongs to: the nearest folder upwards with an ``esoi.toml``, inside the same repository. With none, it reads as empty and
the first specification written starts the project (ESOI's own ``init``) at the top of the repository, or in the folder itself when it is in none. Problems, ideals, solutions, alternatives,
milestones and intents are written as well as knowledge, each through ESOI's writers, so ``esoi check`` holds for what an AI wrote by itself."""
from __future__ import annotations

import contextlib
import hashlib
import re
import shutil
import tempfile
from dataclasses import replace
from pathlib import Path
from typing import Any, Dict, Iterator, List, Mapping, Optional

from hubofhubs.intelligence.critical_thinking.esoi_application.any_script import key_of_name
from hubofhubs.intelligence.critical_thinking.esoi_application.apply import NO_SUCH_MILESTONE
from hubofhubs.intelligence.critical_thinking.esoi_application.repo_records import RepoRecords
from hubofhubs.intelligence.subconscious.relevant_solutions.network import forget
from hubofhubs.world.tools.file_reading.read_files import names_in

READMES, README_READ = ("README.md", "README.txt", "README"), 1500
KINDS = {"problems": "problem", "ideals": "ideal", "solutions": "solution"}
#: A reason is worth keeping, the private life of whoever it names is not: "somebody in the house needs quiet at night" holds the rule without her name and illness.
PRIVATE = (" A private fact about somebody that the work can do without, told only as the reason for one rule or in passing, such as an illness, a debt, a trouble in the family, where they live or how to reach them, is left out, "
           "with their name. Keep the reason itself, as true as it was said: what happened or is needed, with \"a neighbour\" or \"a colleague\" in place of the name, and no other reason in its stead. What the work itself is about, or whoever does it has to know, is kept in full: its aim and why it matters to them, who it is for, its budget and dates, "
           "and in the care of somebody their illness, allergies and medicines. Never write that something was left out.")
OTHERS_READ = " Others may read what is specified here one day, so addresses, phone numbers and other contact details stay out of it in any case."
LEAD = {"problems": "description", "ideals": "principle", "solutions": "approach"}


def marked(place: Path) -> bool:
    """Whether ESOI's settings are in this folder itself, in a file of their own or in its ``pyproject.toml``."""
    from esoi.structure.intent_registry import config
    found = config.find(place)
    return found is not None and Path(found).resolve().parent == place.resolve()


def project_of(folder: Path) -> Optional[Path]:
    """The project the folder belongs to: the nearest folder with specifications, not looked for beyond the repository."""
    for place in (folder, *folder.parents):
        if marked(place):
            return place
        if (place / ".git").exists():
            return None
    return None


def place_for(folder: Path) -> Path:
    """Where a new project starts: the top of the repository, or the folder itself."""
    return next((place for place in (folder, *folder.parents) if (place / ".git").exists()), folder)


def in_repository(root: Path) -> bool:
    """Whether what is written at ``root`` becomes part of a repository. Others may read that one day, also when it is connected to no other copy yet, and it can't be taken back then."""
    return any((place / ".git").exists() for place in (root, *root.parents))


def may_start(folder: Path) -> bool:
    """A project is not started in a home folder or at the root of a disk: no one piece of work is what those are about."""
    return folder != Path.home().resolve() and folder.parent != folder


@contextlib.contextmanager
def one_writer(root: str) -> Iterator[None]:
    """One writer at a time for the project at ``root``, also between processes: each reads a file and writes it whole, so two at once would lose what the other wrote."""
    try:
        import fcntl
    except ImportError:      # a system without it writes unguarded
        yield
        return
    with open(Path(tempfile.gettempdir()) / f"specifications-{hashlib.sha1(root.encode('utf-8')).hexdigest()[:16]}.lock", "a", encoding="utf-8") as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        yield


class FolderSpecifications(RepoRecords):
    """The specifications of the project ``folder`` belongs to, started with the first one written."""

    def __init__(self, folder: Any):
        self.folder = Path(folder).resolve()
        found = project_of(self.folder)
        super().__init__(found or place_for(self.folder))
        self.exists = found is not None
        self.quotes = not in_repository(Path(self.root))      # nobody's words are copied into what others may read one day
        self.started = ""                             # said once, where this work began the specifications of a place

    def about(self) -> str:
        """What the folder says it is: its name and the start of its README."""
        root = Path(self.root)
        found = next((path for name in READMES if (path := root / name).is_file()), None)
        text = found.read_text(encoding="utf-8", errors="replace")[:README_READ] if found is not None else ""
        others = PRIVATE + ("" if self.quotes else OTHERS_READ)
        names = names_in(str(root))
        return f"The folder \"{root.name}\"." + (f" It holds: {names}." if names else "") + others + (f" Its README starts:\n{text.strip()}" if text.strip() else "")

    def read(self, subject: str = "") -> Mapping[str, Mapping[str, Mapping[str, Any]]]:
        self.exists = self.exists or marked(Path(self.root))
        if not self.exists:
            return self.read_unmarked()
        forget(self.root)      # another session may have written here since this process last looked
        from esoi.structure.intent_registry import intents
        from esoi.structure.intent_registry.tables import read_csv
        config = self.config()
        tables: Dict[str, Dict[str, Dict[str, Any]]] = {name: dict(rows) for name, rows in super().read(subject).items()}
        tables["intents"] = {found.intent_id: dict(found.row) for found in intents.discover(config) if found.intent_id}
        for name, key in (("problems", "problem_id"), ("ideals", "ideal_id"), ("metrics", "metric_id")):
            tables[name] = {row[key]: dict(row) for _, folder in intents.folders(config) for row in read_csv(folder / f"{name}.csv") if row.get(key)}
        written = {row["solution_id"]: str(row.get("selected") or "") for _, folder in intents.folders(config) for row in read_csv(folder / "solutions.csv") if row.get("solution_id")}
        for ident, row in tables["solutions"].items():
            row["milestones"] = milestones_told(row)
            chosen = written.get(ident, "")      # what somebody chose: ESOI also takes the only way that is written for the chosen one, and that may be the one they turned down
            for alternative in (f"{ident}:{chosen}", chosen):
                if chosen and alternative in tables["implementations"]:
                    tables["implementations"][alternative]["in_use"] = True
        for ident, why in archived(config).items():
            for rows in tables.values():
                if ident in rows:
                    rows[ident]["archived"] = why
        return tables

    def unmarked(self) -> bool:
        """Whether specifications are here without ESOI's settings beside them."""
        return not self.exists and any((Path(self.root) / "esoi").glob("*.csv"))

    def read_unmarked(self) -> Mapping[str, Mapping[str, Mapping[str, Any]]]:
        """Specifications that somebody wrote in ``esoi/`` without ESOI's settings beside them are read all the same, from a copy that has them, since reading changes nothing in the folder."""
        if not self.unmarked():
            return {}
        from esoi.standards.the_standard.scaffold import init_bare
        with tempfile.TemporaryDirectory() as copy:
            shutil.copytree(Path(self.root) / "esoi", Path(copy) / "esoi")
            init_bare(Path(copy), say=lambda _: None)
            tables = type(self)(copy).read()
            forget(copy)
        return tables

    def apply(self, edit: Mapping[str, Any]) -> Mapping[str, Any]:
        with one_writer(self.root):
            forget(self.root)      # what another writer changed since this one last read
            self.exists = self.exists or marked(Path(self.root))
            return self.written(edit)

    def written(self, edit: Mapping[str, Any]) -> Mapping[str, Any]:
        op, table = edit.get("op"), str(edit.get("table") or "")
        if not self.exists and (op == "add" or self.unmarked()):
            if table != "intents" and not self.unmarked():
                return {"status": "refused", "reason": "nothing is specified here yet: the intent comes first"}
            if not may_start(Path(self.root)):
                return {"status": "refused", "reason": "this folder is a home folder or the root of a disk, which is no project"}
            self.start()
        try:
            if op == "add" and table == "intents":
                return self.add_intent(dict(edit["fields"]))
            if op == "add" and table in KINDS:
                return self.add_specification(table, dict(edit["fields"]))
            if op == "add" and table == "implementations":
                return self.add_alternative(dict(edit["fields"]))
            if op == "add" and table == "knowledge":
                return self.add_knowledge(edit)
            if op == "milestone":
                return self.add_milestone(str(edit["target"]), str(edit["key"]), dict(edit.get("fields") or {}))
            if op == "set" and edit.get("field") == "milestones":
                return {"status": "refused", "reason": "milestones are added one by one, as a milestone"}
            if op == "retire" and str(edit.get("target")) in super().read("").get("knowledge", {}):
                return self.retire_knowledge(str(edit["target"]), str(edit.get("why") or ""))
            answer = super().apply(edit)
            if op == "set" and answer.get("status") == "applied" and str(edit.get("field") or "").endswith("_ids"):      # a link is listed on both sides
                from esoi.structure.intent_registry import rowedit
                found = rowedit.locate(self.config(), str(edit["target"]))
                rowedit.link_new(self.config(), found.kind, str(edit["target"]), found.row)
            return answer
        except (ValueError, KeyError) as error:
            return {"status": "refused", "reason": str(error).strip("'\"")}
        finally:
            forget(self.root)

    # ---- writing -------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    def start(self) -> None:
        from esoi.standards.the_standard.scaffold import init_bare
        there = self.unmarked()
        init_bare(Path(self.root), say=lambda _: None)
        self.exists = True
        self.started = ("The notes in esoi/ had no esoi.toml yet, so one was added." if there else "These are the first notes here, so they started the folder esoi/ (and esoi.toml).") + " " + ("" if self.quotes else "Whoever gets this repository can read them. ") + "To keep none in this repository: git config ahohs.keep off"

    def add_intent(self, fields: Dict[str, Any]) -> Mapping[str, Any]:
        from esoi.structure.intent_registry import add_intent
        _, _, ident, note = add_intent.plan(self.config(), str(fields.pop("name")), str(fields.pop("vision_statement")), under=None, apply=True, if_missing=True, by="ai", implements=str(fields.pop("implements", "") or ""))
        self.fill(ident, fields)
        return {"status": "unchanged" if note.startswith("kept") else "applied", "target": ident}

    def add_specification(self, table: str, fields: Dict[str, Any]) -> Mapping[str, Any]:
        from esoi.structure.intent_registry import rowedit, specs_edit
        config, kind = self.config(), KINDS[table]
        name = str(fields.pop("name"))
        intent = str(fields.pop("intent_id", "") or "") or self.top_intent()
        taken = {ident for rows in self.read("").values() for ident in rows}
        ident = rowedit.new_id(kind, {"name": key_of_name(name)}, set())
        if ident in taken:
            return {"status": "unchanged", "target": ident}
        lead = specs_edit.TEXT_FIELD[kind]
        given = str(fields.pop(lead, "") or "")
        _, error = specs_edit.add(config, intent, kind, given or str(fields[LEAD[table]]), by="ai", apply=True, ident=ident, name=name)
        if error:
            return {"status": "refused", "reason": error}
        if not given:      # ESOI starts a specification from its text; here that is in the field it belongs to, so it is not said a second time
            rowedit.set_fields(self.config(), ident, {lead: ""}, by="ai")
        success = str(fields.get("measures_of_success") or "").strip() if table == "solutions" else ""
        self.fill(ident, fields)
        if success:      # what success is, is what the solution's metric measures
            specs_edit.add(self.config(), intent, "metric", success, by="ai", apply=True, ident=f"metric-{ident}", solution=ident)
        return {"status": "applied", "target": ident}

    def add_alternative(self, fields: Dict[str, Any]) -> Mapping[str, Any]:
        from esoi.structure.intent_registry import admit, registry, rowedit
        config, solution, name = self.config(), str(fields.pop("solution_id")), str(fields.pop("name"))
        ident = f"{solution}:{admit.slug(name)}"
        if rowedit.locate(config, ident) is not None:
            return {"status": "unchanged", "target": ident}
        admit.admit(config, registry.load(config), solution, name, str(fields.pop("description")))
        self.fill(ident, fields)
        return {"status": "applied", "target": ident}

    def add_knowledge(self, edit: Mapping[str, Any]) -> Mapping[str, Any]:
        from esoi.understanding.solution_consideration import knowledge
        fields = dict(edit["fields"])
        replaces = [part for part in str(fields.pop("replaces", "") or "").split(";") if part]
        answer = super().apply({**edit, "fields": fields})
        if answer.get("target") and answer["status"] in ("applied", "unchanged"):
            config, new = self.config(), str(answer["target"])
            knowledge.supersede(config, {old: new for old in replaces if old != new})
            for solution in str(fields.get("solution_ids") or "").split(";"):
                knowledge.unlink(config, solution, replaces)
                knowledge.link(config, solution, new)
        return answer

    def retire_knowledge(self, ident: str, why: str) -> Mapping[str, Any]:
        """An item that no longer holds stays as what was once known, marked with why."""
        from esoi.understanding.solution_consideration import knowledge
        config = self.config()
        held = next(item for item in knowledge.all_items(config) if item["id"] == ident)
        knowledge.supersede(config, {ident: why or "no longer holds"})
        for solution in held["solution_ids"]:
            knowledge.unlink(config, solution, [ident])
        return {"status": "applied"}

    def add_milestone(self, solution: str, sentence: str, fields: Dict[str, Any]) -> Mapping[str, Any]:
        """One more priority, last in the order, or of one that is there: the day it was reached, is due or was ``dropped``, which keeps it as what was once planned."""
        from esoi.structure.intent_registry import milestones, rowedit
        config = self.config()
        found = rowedit.locate(config, solution)
        if found is None or found.kind != "solution":
            return {"status": "refused", "reason": f"{solution!r} is not a solution here"}
        entries, _, structured = milestones.of_row(found.row)
        if not structured and str(found.row.get("milestones") or "").strip():
            entries = [milestones.Milestone(key_of(str(old["text"]), []), str(old["text"]), met=str(old.get("met_on") or "")) for old in milestones.legacy(found.row)]
        same = next((entry for entry in entries if words(entry.sentence) == words(sentence)), None)
        if fields.get("dropped"):
            if same is None:
                return {"status": "refused", "reason": NO_SUCH_MILESTONE}
            rowedit.write_changes(config, found, milestones.columns_of([replace(entry, archived=str(fields["dropped"])) if entry is same else entry for entry in entries]), "ai")
            return {"status": "applied", "before": same.sentence}
        if same is not None:
            told = {name: str(value) for name, value in fields.items() if name in ("met", "target") and value and getattr(same, name) != str(value)}
            if not told:
                return {"status": "unchanged"}
            rowedit.write_changes(config, found, milestones.columns_of([replace(entry, **told) if entry is same else entry for entry in entries]), "ai")
            return {"status": "applied", "before": same.sentence}
        new = milestones.Milestone(key_of(sentence, [entry.key for entry in entries]), sentence, met=str(fields.get("met") or ""), target=str(fields.get("target") or ""))
        rowedit.write_changes(config, found, milestones.columns_of([*entries, new]), "ai")
        return {"status": "applied", "before": ""}

    def fill(self, ident: str, fields: Mapping[str, Any]) -> None:
        """The rest of a new specification, its links listed on both sides."""
        from esoi.structure.intent_registry import rowedit
        given = {name: value for name, value in fields.items() if str(value or "").strip()}
        if not given:
            return
        found, _ = rowedit.set_fields(self.config(), ident, given, by="ai")
        rowedit.link_new(self.config(), found.kind, ident, {**found.row, **{name: str(value) for name, value in given.items()}})

    def top_intent(self) -> str:
        from esoi.structure.intent_registry import intents
        held: List[Any] = [found for found in intents.discover(self.config()) if found.intent_id]
        if not held:
            raise ValueError("nothing is specified here yet: the intent comes first")
        return str(next((found for found in held if found.is_top), held[0]).intent_id)


def words(text: str) -> str:
    return " ".join(re.findall(r"\w+", str(text or "").lower()))


def key_of(sentence: str, taken: List[str]) -> str:
    """A milestone's short key, from its sentence."""
    base = key_of_name(sentence, limit=36, words=5)
    base = base if re.match(r"[a-z]", base) else f"m-{base}".strip("-")[:36]
    return next(key for key in (base, *(f"{base}-{n}" for n in range(2, 100))) if key not in taken)


def milestones_told(row: Mapping[str, Any]) -> str:
    """The milestones in order, each with whether it was met and when it is due."""
    from esoi.structure.intent_registry import milestones
    entries, _, structured = milestones.of_row(row)
    if not structured:
        return str(row.get("milestones") or "")
    told = []
    for number, entry in enumerate((entry for entry in entries if not entry.archived), 1):
        when = f"met {entry.met}" if entry.met else f"not met yet{', due ' + entry.target if entry.target else ''}"
        told.append(f"{number}. {entry.sentence} ({when})")
    return " ".join(told)


def archived(config: Any) -> Mapping[str, str]:
    from esoi.understanding.solution_consideration import knowledge
    return knowledge.archived_ids(config)
