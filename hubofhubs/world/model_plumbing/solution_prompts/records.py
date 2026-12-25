"""The prompt solutions of a set of records: which solutions are prompt solutions, and each one's spec read as slots.

A prompt solution is an ordinary ESOI solution row that the one core solution (``CORE``) forms the prompt of. It either uses the core, which its rows mark with
a knowledge row (context ``parameter:values``, the claim naming the slots it hands the core), or it is a kind of the core (its ``specializes`` chain ends there). Its Parameters, Inputs and Outputs cells
list its slots, each as ``name (the explanatory phrase)``; the cells are read by ``esoi_application.elicit`` (``interface_of``, ``items_of``, ``named``), so no
second reader of those cells exists. Records come from any location that answers ``read()`` with ``{table: {id: row}}`` (the ``RecordsSource`` of ESOI
Application: ``TableRecords`` in memory, ``RepoRecords`` over an ESOI folder), or from ``csv_records`` over folders of ``solutions.csv`` and ``knowledge.csv``.
Standard library plus the hub."""
import csv
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple

from hubofhubs.intelligence.critical_thinking.esoi_application.apply import TableRecords
from hubofhubs.intelligence.critical_thinking.esoi_application.elicit import interface_of, items_of, named

CORE = "form-a-prompt-from-its-solution"      # the one solution that forms every prompt
VALUES_CONTEXT = "parameter:values"      # the mark of a solution that uses the core without being a kind of it: a knowledge row naming the slots it hands the core
KNOWLEDGE_SOLUTION = "select-knowledge-for-a-slot"
RATING_SOLUTION = "rate-a-prompt-solution"
SPEC_WRITER = "write-a-prompt-solution-spec"
MIGRATE_SOLUTION = "migrate-a-prompt-to-a-solution"
SUPPLY_SOLUTION = "get-the-data-for-named-slots"
SPEC_WRITING = "specification-writing"      # ESOI's solution for writing specifications, used by the spec writer by its id
PARAMETER, INPUT, OUTPUT = "parameter", "input", "output"
RISKS = {"R1": "duplication of an existing solution", "R2": "an existing solution's benefit left unused", "R3": "a dependency that changes without notice",
         "R4": "using the solution where it does not fit"}      # ESOI's standard risk classes, read from the skill's risk list


class PromptSolutionError(ValueError):
    """A solution that is not a prompt solution, or a prompt that cannot be formed or read."""


@dataclass(frozen=True)
class Slot:
    """One parameter, input or output: ``name``, the explanatory phrase ``what`` and, for a parameter, its ``default`` (empty when it has none)."""
    name: str
    what: str
    kind: str
    default: str = ""
    optional: bool = False


@dataclass(frozen=True)
class PromptSolution:
    """The specification of one prompt solution, read from its row."""
    solution_id: str
    name: str
    purpose: str
    approach: str
    application_question: str
    parameters: Tuple[Slot, ...]
    inputs: Tuple[Slot, ...]
    outputs: Tuple[Slot, ...]
    row: Mapping[str, Any]
    chain: Tuple[str, ...]      # this solution first, then each solution it specializes, ending at the core that forms its prompt

    def slots(self, kind: str) -> Tuple[Slot, ...]:
        return {PARAMETER: self.parameters, INPUT: self.inputs, OUTPUT: self.outputs}[kind]

    def field(self, name: str) -> str:
        return " ".join(str(self.row.get(name) or "").split())


def csv_records(*folders: Any) -> TableRecords:
    """Records read from the ``solutions.csv``, ``implementations.csv``, ``knowledge.csv``, ``problems.csv``, ``ideals.csv`` and ``metrics.csv`` of each folder given (no ESOI configuration needed)."""
    csv.field_size_limit(2 ** 30)
    tables: Dict[str, Dict[str, Dict[str, Any]]] = {"solutions": {}, "knowledge": {}, "problems": {}, "ideals": {}, "metrics": {}, "implementations": {}}
    keys = {"solutions": "solution_id", "knowledge": "knowledge_id", "problems": "problem_id", "ideals": "ideal_id", "metrics": "metric_id",
            "implementations": "implementation_id"}
    for folder in folders:
        for table, key in keys.items():
            path = Path(folder) / f"{table}.csv"
            if path.is_file():
                with open(path, newline="", encoding="utf-8") as handle:
                    for row in csv.DictReader(handle):
                        tables[table][row[key]] = dict(row)
    return TableRecords(tables)


CORE_FOLDER = Path(__file__).resolve().parent


def own_records(folder: Any) -> TableRecords:
    """The records of the folder of a prompt solution together with the core's (the chain of a prompt solution ends in the core's folder)."""
    return csv_records(folder, CORE_FOLDER, CORE_FOLDER.parent)


def one_liners_of(records: Any, row: Mapping[str, Any]) -> Dict[str, List[Tuple[str, str]]]:
    """``{"problems": [(name, one-liner)], "ideals": [...]}`` of the problems and ideals a solution row links to that the records hold: a problem's one-liner is its
    description, an ideal's is its principle (the template's one-liner fields). What the core itself links to says why prompts are kept as records, which is no help to
    the model doing the task, so a specialization's prompt leaves it out; a solution linked to nothing else (its task is prompts) keeps it."""
    out: Dict[str, List[Tuple[str, str]]] = {"problems": [], "ideals": []}
    core = table_of(records, "solutions").get(CORE, {})
    linked = {cell: [i for i in str(row.get(cell) or "").split(";") if i] for cell in ("problem_ids", "ideal_ids")}
    of_core = {i for cell in linked for i in str(core.get(cell) or "").split(";") if i}
    if all(i in of_core for ids in linked.values() for i in ids):
        of_core = set()
    for table, cell, field in (("problems", "problem_ids", "description"), ("ideals", "ideal_ids", "principle")):
        rows = table_of(records, table)
        for ident in linked[cell]:
            if ident in rows and ident not in of_core:
                out[table].append((str(rows[ident].get("name") or ident), " ".join(str(rows[ident].get(field) or "").split())))
    return out


def repo_records(root: Any) -> TableRecords:
    """The records of every folder under ``root`` that holds a ``solutions.csv`` (the whole hub tree), with the core's, so any registered prompt solution is found."""
    folders = sorted({p.parent for p in Path(root).rglob("solutions.csv") if "tests" not in p.parts})
    return csv_records(*folders)


def table_of(records: Any, name: str) -> Mapping[str, Mapping[str, Any]]:
    """The table ``name`` of ``records`` (a location with ``read()``, or a plain mapping of tables), empty when it has none."""
    tables = records.read("") if hasattr(records, "read") else records
    return tables.get(name, {}) or {}


def forms_with_core(records: Any, solution_id: str) -> bool:
    """Whether the rows mark ``solution_id`` as using the core to form its prompt: an active knowledge row of it with the context ``VALUES_CONTEXT``."""
    return any(str(row.get("context") or "") == VALUES_CONTEXT and str(row.get("status") or "active") == "active"
               and solution_id in str(row.get("solution_ids") or "").split(";") for row in table_of(records, "knowledge").values())


def chain_of(records: Any, solution_id: str) -> Tuple[str, ...]:
    """``solution_id`` and each solution it specializes, in order, then the core when the last of them is marked as using it; a loop or an unknown id ends the chain
    where it is found. What the core holds (knowledge, settings, section overrides) reaches every solution on the chain."""
    solutions = table_of(records, "solutions")
    out: List[str] = []
    current = solution_id
    while current and current not in out and current in solutions:
        out.append(current)
        current = str(solutions[current].get("specializes") or "").strip()
    if current and current not in out:
        out.append(current)       # a link to an id no record holds: kept, so the caller can say what is missing
    if out and out[-1] != CORE and forms_with_core(records, out[-1]):
        out.append(CORE)
    return tuple(out)


def is_prompt_solution(records: Any, solution_id: str) -> bool:
    """Whether ``solution_id`` is the core, or is marked as using it, or its specialization chain reaches one that is, through records that exist."""
    solutions = table_of(records, "solutions")
    chain = chain_of(records, solution_id)
    return bool(chain) and chain[-1] == CORE and all(s in solutions for s in chain)


def prompt_solutions(records: Any) -> List[str]:
    """Every solution of ``records`` whose prompt the core forms (not the core itself), in record order."""
    return [sid for sid in table_of(records, "solutions") if sid != CORE and is_prompt_solution(records, sid)]


def outputs_of(row: Mapping[str, Any]) -> List[Dict[str, str]]:
    """The Outputs cell as ``{name, what}`` items (``interface_of`` reads parameters and inputs only)."""
    found = []
    for item in items_of(row.get("outputs")):
        name, what = named(item)
        found.append({"name": name, "what": what})
    return found


def prompt_solution(records: Any, solution_id: str) -> PromptSolution:
    """The specification of ``solution_id``, refused with the reason when it is not a prompt solution."""
    solutions = table_of(records, "solutions")
    if solution_id not in solutions:
        raise PromptSolutionError(f"no solution {solution_id!r} in the records")
    if not is_prompt_solution(records, solution_id):
        raise PromptSolutionError(f"{solution_id!r} is not a prompt solution: no knowledge row marks it as using {CORE!r} (context {VALUES_CONTEXT!r}) "
                                  f"and its specializes chain {list(chain_of(records, solution_id))} does not end there")
    return read_spec(records, solution_id)


def read_spec(records: Any, solution_id: str) -> PromptSolution:
    """The row of ``solution_id`` read as slots, whether or not the core forms a prompt for it (a brief's inputs are accounted for the same way)."""
    solutions = table_of(records, "solutions")
    if solution_id not in solutions:
        raise PromptSolutionError(f"no solution {solution_id!r} in the records")
    chain = chain_of(records, solution_id)
    row = solutions[solution_id]
    face = interface_of({**row, "solution_id": solution_id})
    return PromptSolution(
        solution_id=solution_id, name=str(row.get("name") or solution_id), purpose=" ".join(str(row.get("purpose") or "").split()),
        approach=" ".join(str(row.get("approach") or "").split()), application_question=face["application_question"],
        parameters=tuple(Slot(p["name"], p["what"], PARAMETER, p.get("default", "")) for p in face["parameters"]),
        inputs=tuple(Slot(i["name"], i["what"], INPUT, optional=bool(i.get("optional"))) for i in face["inputs"]),
        outputs=tuple(Slot(o["name"], o["what"], OUTPUT) for o in outputs_of(row)), row=row, chain=chain)


def tags_of(row: Mapping[str, Any]) -> List[Tuple[str, List[str]]]:
    """The tags of a solution row as ``(tag, risk ids)``: the JSON list the records use (``[{"tag": ..., "risk_ids": [...]}]``), or one plain word or phrase."""
    text = str(row.get("tags") or "").strip()
    if not text or text.lower() in ("none", "none."):
        return []
    try:
        found = json.loads(text)
    except ValueError:
        return [(text, [])]
    if not isinstance(found, list):
        return [(text, [])]
    return [(str(t.get("tag") or ""), [str(r) for r in (t.get("risk_ids") or [])]) for t in found if isinstance(t, Mapping) and t.get("tag")]
