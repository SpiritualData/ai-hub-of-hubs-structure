"""Get the data for named slots: every datum of a prompt carries a name, and a slot the caller does not give is supplied by the solution that declares it as an output.

A prompt solution's slots (parameters, inputs, outputs) are named in its spec. A slot is ``given`` by the caller, or ``supplied`` by a data-getting solution that
the prompt solution uses (the ``uses_solution_ids`` of its implementation) and whose Outputs cell names that slot; one supplier may supply several slots and runs
once for all of them, suppliers that are independent run in parallel. A slot with a supplier is never asked of the model. Each datum keeps its name, value,
certainty (the scale's number, None where nobody rated it) and provenance (``given`` or the supplier's solution id). A supplied value that is a list of items is a
large source: it goes through the knowledge-selection path (``knowledge.select``: direct at or below the threshold, ranked and cut above it), never whole.
Standard library plus the hub."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

from hubofhubs.world.model_plumbing.solution_prompts import knowledge as knowledge_module
from hubofhubs.world.model_plumbing.solution_prompts.records import SUPPLY_SOLUTION, outputs_of, table_of

GIVEN = "given"
Supplier = Callable[[Sequence[str], Mapping[str, Any]], Mapping[str, Any]]      # (the slot names wanted, the values given) -> {slot name: value}


@dataclass(frozen=True)
class Datum:
    """One named value of a prompt: where it came from and how sure its source is."""
    name: str
    value: Any
    provenance: str = GIVEN
    certainty: Optional[float] = None


def suppliers_of(records: Any, solution_id: str, slots: Sequence[str]) -> Dict[str, str]:
    """``{slot: supplier solution id}``: for each of ``slots``, the solution used by ``solution_id`` whose Outputs cell names it (the first one found)."""
    used: List[str] = []
    for row in table_of(records, "implementations").values():
        if row.get("solution_id") == solution_id:
            used += [u for u in str(row.get("uses_solution_ids") or "").split(";") if u and u not in used]
    solutions = table_of(records, "solutions")
    found: Dict[str, str] = {}
    for supplier in used:
        names = {o["name"] for o in outputs_of(solutions.get(supplier, {}))}
        for slot in slots:
            if slot in names and slot not in found:
                found[slot] = supplier
    return found


def supply(records: Any, solution_id: str, slots: Sequence[str], given: Mapping[str, Any], suppliers: Optional[Mapping[str, Supplier]], request: str = "",
           threshold: int = knowledge_module.DEFAULT_THRESHOLD, limit: int = knowledge_module.DEFAULT_LIMIT, retriever: Optional[Any] = None,
           max_workers: int = 4) -> Tuple[Dict[str, Datum], List[Dict[str, Any]], List[str]]:
    """``(data, selections, problems)``: the slots of ``slots`` not in ``given`` that a supplier in ``suppliers`` (by solution id) can supply, as data with
    provenance; ``selections`` reports each large source that was ranked; ``problems`` says what a supplier did not return or raised."""
    wanted = [s for s in slots if s not in given]
    covered = {slot: sid for slot, sid in suppliers_of(records, solution_id, wanted).items() if sid in (suppliers or {})}
    by_supplier: Dict[str, List[str]] = {}
    for slot, sid in covered.items():
        by_supplier.setdefault(sid, []).append(slot)

    def run(sid: str) -> Tuple[str, Any]:
        try:
            return sid, suppliers[sid](tuple(by_supplier[sid]), dict(given))
        except Exception as error:      # noqa: BLE001  a failing supplier leaves its slots unsupplied, said in problems
            return sid, error
    with ThreadPoolExecutor(max_workers=max(1, min(max_workers, len(by_supplier) or 1))) as pool:
        done = list(pool.map(run, by_supplier)) if len(by_supplier) > 1 else [run(s) for s in by_supplier]
    data: Dict[str, Datum] = {}
    selections: List[Dict[str, Any]] = []
    problems: List[str] = []
    for sid, result in done:
        if isinstance(result, Exception):
            problems.append(f"{sid} failed: {type(result).__name__}")
            continue
        for slot in by_supplier[sid]:
            if slot not in result:
                problems.append(f"{sid} returned no value for {slot}")
                continue
            value = result[slot]
            if isinstance(value, (list, tuple)) and all(isinstance(v, str) for v in value):
                items = [knowledge_module.Item(f"{slot}-{n}", v, "") for n, v in enumerate(value)]
                chosen = knowledge_module.select(items, request, slot, threshold, limit, retriever)
                selections.append({**chosen.report(), "supplier": sid})
                value = [i.claim for i in chosen.picked]
            data[slot] = Datum(slot, value, sid)
    return data, selections, problems


@implementation(SUPPLY_SOLUTION, "threaded_suppliers")
class ThreadedSuppliers:
    """The arm of ``get-the-data-for-named-slots``: resolves the named slots of a prompt solution through the suppliers it is given."""
    REQUIRES = ()

    def __init__(self, suppliers: Optional[Mapping[str, Supplier]] = None, max_workers: int = 4):
        self.suppliers, self.max_workers = dict(suppliers or {}), max_workers

    def get(self, records: Any, solution_id: str, slots: Sequence[str], given: Optional[Mapping[str, Any]] = None, request: str = "") -> Mapping[str, Any]:
        data, selections, problems = supply(records, solution_id, slots, given or {}, self.suppliers, request, max_workers=self.max_workers)
        return {"data": data, "selections": selections, "problems": problems}
