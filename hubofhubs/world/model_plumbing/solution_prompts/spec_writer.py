"""Write a prompt solution spec: a prompt solution that uses the core and whose inputs are the parameters, inputs and outputs of a new spec structure.

The model fills the inputs of this solution (the new spec's name, purpose, approach, application question, parameters, inputs and outputs, each slot with its
explanatory phrase) through the one path, so a new prompt solution is created and an existing one revised by the same code that forms every other prompt. The
spec-writing standards are ESOI's, reached by id and not copied: the knowledge items of the solution ``specification-writing`` (``k-specification-writing-*``) are
selected for each field by Select knowledge for a slot, and, when an ESOI configuration is given, the template's prompt, the author's confirmed example and the
nearest correction for that field come from ESOI's own ``specification_writing.learning.guide`` as lessons for the slot. After the reply, the structural checks
of ``verifiers`` run on each field without a model, and ``esoi_check`` closes the loop by running ESOI's own ``esoi specs check`` on the repository the row was
written to. A revision passes the existing row's fields as given values and the feedback; only the fields still missing or named by the feedback are asked again.
The row it returns is ready for ``solutions.csv``; with it come ``uses`` (the core, for the implementation's ``uses_solution_ids``) and ``mark`` (the knowledge
row that records that the core forms this solution's prompt, naming the slots it hands the core). Standard library plus the hub."""
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

from hubofhubs.intelligence.critical_thinking.esoi_application.elicit import interface_of
from hubofhubs.world.model_plumbing.solution_prompts import records as records_module
from hubofhubs.world.model_plumbing.solution_prompts.records import CORE, SPEC_WRITER, SPEC_WRITING, VALUES_CONTEXT, csv_records
from hubofhubs.world.model_plumbing.solution_prompts.render import run_prompt

LIST_FIELDS = ("parameters", "inputs", "outputs")
TEXT_FIELDS = ("name", "purpose", "approach", "application_question")


def cell_of(value: Any) -> str:
    """A list of ``{name, what}`` items (or of ``"name (phrase)"`` strings) as the cell text the records use: one ``name (phrase)`` per line."""
    items: List[str] = []
    for item in value if isinstance(value, list) else [value]:
        if isinstance(item, Mapping):
            items.append(f"{item.get('name', '').strip()} ({str(item.get('what') or item.get('phrase') or '').strip()})")
        elif str(item or "").strip():
            items.append(str(item).strip())
    return "\n".join(items) if items else "None."


def core_use(row: Mapping[str, Any]) -> Dict[str, Any]:
    """What makes ``row`` a prompt solution beside the row itself: the core it uses and the knowledge row that marks it (the caller adds its id and solution id)."""
    face = interface_of(row)
    names = [slot["name"] for slot in (*face["parameters"], *face["inputs"])]
    return {"uses": CORE, "mark": {"kind": "override", "context": VALUES_CONTEXT, "claim": ", ".join(names)}}


def esoi_writing_folder() -> Optional[Path]:
    """The folder of ESOI's own records for ``specification-writing`` (its solution and the ``k-specification-writing-*`` knowledge), or None when not installed."""
    try:
        import esoi.understanding.specification_writing as found
    except ImportError:
        return None
    return Path(found.__file__).resolve().parent


def writer_records() -> Any:
    """The core's records together with ESOI's records of specification writing, so its solution and knowledge are reached by their ids."""
    folder = esoi_writing_folder()
    return csv_records(records_module.CORE_FOLDER, records_module.CORE_FOLDER.parent, *([folder] if folder else []))


def verifiers() -> Dict[str, Callable[[Any], List[str]]]:
    """Deterministic checks of each drafted field, by slot name: structure only (a list cell (empty means none) reads as items that each have a phrase beyond the name, an
    application question is one question, no value is empty)."""
    def text(value: Any) -> List[str]:
        return [] if str(value or "").strip() else ["empty"]

    def question(value: Any) -> List[str]:
        return text(value) + ([] if str(value).strip().endswith("?") and str(value).count("?") == 1 else ["must be one question ending in a question mark"])

    def items(value: Any) -> List[str]:
        face = interface_of({"parameters": cell_of(value), "inputs": cell_of(value)})["inputs"]
        found = [i for i in face if i["name"] != "value"]
        return [f"{i['name']}: no explanatory phrase beyond its name" for i in found if not i["what"] or i["what"] == i["name"]]
    return {**{f"spec_{f}": text for f in TEXT_FIELDS}, "spec_application_question": question, **{f"spec_{f}": items for f in LIST_FIELDS}}


def esoi_check(root: Any, timeout: int = 300) -> Tuple[bool, str]:
    """Run ESOI's own ``esoi specs check`` on the repository at ``root``: ``(no findings, the last lines of its output)``."""
    done = subprocess.run([sys.executable, "-m", "esoi", "--config", str(root), "specs", "check"], capture_output=True, text=True, timeout=timeout)
    lines = (done.stdout + done.stderr).strip().splitlines()
    return done.returncode == 0, "\n".join(lines[-12:])


@implementation(SPEC_WRITER, "formed_prompt")
class SpecDraft:
    """Drafts the spec row through the core path, with ESOI's specification-writing knowledge and guidance, and checks the fields it returns."""
    REQUIRES = ()

    def __init__(self, records: Any = None, config: Any = None):
        self.records, self.config = records if records is not None else writer_records(), config

    def lessons(self) -> Dict[str, List[str]]:
        """The guide ESOI's specification writing gives for each field of a solution, as lessons for the slot that asks for it (none without a configuration)."""
        if self.config is None:
            return {}
        from esoi.understanding.specification_writing import learning
        names = {"name": "name", "purpose": "purpose", "approach": "approach", "application_question": "application_question", "parameters": "parameters",
                 "inputs": "inputs", "outputs": "outputs"}
        return {f"spec_{slot}": list(learning.guide(self.config, "solution", field)) for slot, field in names.items()}

    def draft(self, request: str, ask: Callable[[str], str], existing: Optional[Mapping[str, Any]] = None, feedback: str = "") -> Dict[str, Any]:
        given: Dict[str, Any] = {"request": request, "feedback": feedback}
        keep = {k: v for k, v in (existing or {}).items() if k in (*TEXT_FIELDS, *LIST_FIELDS) and v and not feedback}
        for field, value in keep.items():
            given[f"spec_{field}"] = value
        if all(f"spec_{f}" in given for f in (*TEXT_FIELDS, *LIST_FIELDS)):      # a complete spec with no feedback has nothing left to ask
            row = dict(existing or {})
            return {"row": row, **core_use(row), "certainty": {}, "missing": [], "problems": [], "ok": True}
        read = run_prompt(self.records, SPEC_WRITER, given, ask, request=request, also=(SPEC_WRITING,), lessons=self.lessons(), verify=verifiers())
        row: Dict[str, Any] = dict(existing or {})
        for field in (*TEXT_FIELDS, *LIST_FIELDS):
            value = read.values.get(f"spec_{field}", given.get(f"spec_{field}"))
            if value or (field in LIST_FIELDS and value is not None):
                row[field] = cell_of(value) if field in LIST_FIELDS else str(value)
        return {"row": row, **core_use(row), "certainty": dict(read.certainty), "missing": list(read.missing), "problems": list(read.problems), "ok": read.ok}
