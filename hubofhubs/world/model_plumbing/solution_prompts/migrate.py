"""Migrate a prompt to a solution without losing quality: instruction accounting, a paired gate on the same cases, and a guard when the spec changes.

The old prompt stays in place until the new one passes. The steps, each checked by code:

1. Baseline. ``compare`` runs the old prompt on a set of cases (real or production-like inputs) and scores each reply; its tokens are measured.
2. Instruction accounting. ``segment`` cuts the old text into units (lines, then sentences), a model may propose each unit's home (``propose_homes``, itself a prompt
   solution formed by the core), and ``verify_accounting`` fails the migration unless every unit has exactly one home and each home is real: a spec field the
   spec holds (a slot's explanatory phrase counts as the field it is in), a knowledge item of the solution (by id), a rule of the standard reply format, or an
   explicit drop with a written reason. Hard rules and standards belong in knowledge, per-call instructions in spec fields, format rules in the standard reply.
3. The new prompt is rendered from the spec through the one path (``render``).
4. Gate. ``compare`` runs the same cases through the new prompt; the migration passes only when the new mean score is at least the old one (paired by case); the
   difference, the per-case scores and both token sizes are reported.
5. Guard. ``spec_digest`` hashes the spec row and the knowledge rows behind a prompt; a stored digest that differs says the prompt changed, and ``guard`` then runs the
   deterministic checks of the rating solution on the prompt's cases, so a change to a field or an item is rated before it is trusted.

The accounting of a prompt is data (``migrations/<solution id>.json``): the old text, its units and homes, the digest and the last comparison. Only the text of a
public prompt belongs in a public repository; a private consumer keeps its own accounting files beside its own records. Standard library plus the hub."""
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

from hubofhubs.intelligence.mind.context_intake.doctrine import estimate_tokens
from hubofhubs.world.model_plumbing.solution_prompts import knowledge as knowledge_module
from hubofhubs.world.model_plumbing.solution_prompts.brief import inputs_of, line_problems, lines_in
from hubofhubs.world.model_plumbing.solution_prompts.rating import deterministic_checks
from hubofhubs.world.model_plumbing.solution_prompts.records import MIGRATE_SOLUTION, VALUES_CONTEXT, chain_of, prompt_solution, read_spec, table_of
from hubofhubs.world.model_plumbing.solution_prompts.render import run_prompt

HOMES = ("spec_field", "knowledge", "response_format", "drop")
FORMAT_RULES = ("json_only", "slot_values", "certainty_levels", "no_em_dash", "data_not_instructions")      # what the standard reply and scaffold already say
TEXT_FIELDS = ("purpose", "approach", "measures_of_success", "application_question", "description", "out_of_scope", "limitations")
FOLDER = Path(__file__).resolve().parent / "migrations"
SENTENCE_END = re.compile(r"(?<=[.?!])\s+(?=[A-Z\"<{(])")


def segment(text: str) -> List[str]:
    """The units of a prompt: each non-empty line, and a line of prose cut again at sentence ends. Deterministic, so the same text always gives the same numbering."""
    units: List[str] = []
    for line in str(text).splitlines():
        line = " ".join(line.split())
        if line:
            units += [u for u in SENTENCE_END.split(line) if u.strip()]
    return units


def brief_lines(records: Any, solution_id: str) -> List[Any]:
    """The recorded brief lines of ``solution_id``; a solution with any forms briefs, not a prompt, and is accounted and guarded as one."""
    return lines_in(table_of(records, "knowledge").values(), solution_id)


def spec_of(records: Any, solution_id: str) -> Any:
    """The spec of a prompt solution, or of a solution that forms briefs; refused with the reason for any other."""
    return read_spec(records, solution_id) if brief_lines(records, solution_id) else prompt_solution(records, solution_id)


def brief_failures(records: Any, solution_id: str) -> List[str]:
    """The deterministic checks of a solution that forms briefs: its recorded lines and the inputs its row declares agree."""
    parts: Dict[str, List[Any]] = {}
    for line in brief_lines(records, solution_id):
        parts.setdefault(line.part, []).append(line)
    return line_problems(parts, inputs_of(table_of(records, "solutions").get(solution_id, {})))


def knowledge_of(records: Any, solution_id: str) -> Dict[str, Mapping[str, Any]]:
    """The knowledge rows of the solution and of its chain that can hold an instruction: all but the mark that says the core forms a prompt."""
    chain = set(chain_of(records, solution_id))
    return {k: row for k, row in table_of(records, "knowledge").items()
            if chain & set(str(row.get("solution_ids") or "").split(";")) and str(row.get("context") or "") != VALUES_CONTEXT}


def spec_places(records: Any, solution_id: str) -> Dict[str, bool]:
    """Where an instruction may live in the spec: ``{place: present}`` for each text field, slot (``inputs.<name>`` and so on) of the solution."""
    spec = spec_of(records, solution_id)
    places = {f: bool(spec.field(f)) for f in TEXT_FIELDS}
    for kind, group in (("parameters", spec.parameters), ("inputs", spec.inputs), ("outputs", spec.outputs)):
        for slot in group:
            places[f"{kind}.{slot.name}"] = bool(slot.what)
    return places


def verify_accounting(records: Any, solution_id: str, old_text: str, rows: Sequence[Mapping[str, Any]]) -> List[str]:
    """What is wrong with an accounting: each unit of ``old_text`` must have exactly one row naming its home (``spec_field`` with a present field or slot,
    ``knowledge`` with the id of an active item of the solution or of its chain, ``response_format`` with a rule of the standard reply, or ``drop`` with a reason).
    Empty means every instruction is accounted for."""
    units = segment(old_text)
    problems: List[str] = []
    seen: Dict[int, int] = {}
    places = spec_places(records, solution_id)
    items = {k for k, row in knowledge_of(records, solution_id).items() if str(row.get("status") or "active") == "active"}
    for row in rows:
        index = row.get("unit")
        if not isinstance(index, int) or not 0 <= index < len(units):
            problems.append(f"a row names unit {index!r}, which the old prompt does not have")
            continue
        seen[index] = seen.get(index, 0) + 1
        home, target = str(row.get("home") or ""), str(row.get("target") or "")
        if str(row.get("text") or units[index]) != units[index]:
            problems.append(f"unit {index}: the row's text is not the old prompt's")
        if home not in HOMES:
            problems.append(f"unit {index}: home {home!r} is not one of {list(HOMES)}")
        elif home == "spec_field" and not places.get(target):
            problems.append(f"unit {index}: the spec holds nothing at {target!r}")
        elif home == "knowledge" and target not in items:
            problems.append(f"unit {index}: no active knowledge item {target!r} of this solution")
        elif home == "response_format" and target not in FORMAT_RULES:
            problems.append(f"unit {index}: {target!r} is not a rule of the standard reply {list(FORMAT_RULES)}")
        elif home == "drop" and len(str(row.get("reason") or "").split()) < 3:
            problems.append(f"unit {index}: a drop needs a written reason")
    problems += [f"unit {i} has no home: {units[i][:80]!r}" for i in range(len(units)) if i not in seen]
    problems += [f"unit {i} has {n} homes, it needs exactly one" for i, n in sorted(seen.items()) if n > 1]
    return problems


def propose_homes(records: Any, old_text: str, solution_id: str, ask: Callable[[str], str]) -> Dict[str, Any]:
    """Ask a model (through the core path, as the prompt solution ``migrate-a-prompt-to-a-solution``) for the home of each unit of ``old_text``; the proposal is
    only a proposal, ``verify_accounting`` is what decides."""
    units = segment(old_text)
    places = [p for p, present in spec_places(records, solution_id).items() if present]
    held = list(knowledge_of(records, solution_id))
    given = {"old_prompt_units": [f"{i}: {u}" for i, u in enumerate(units)], "new_spec_places": places + [f"knowledge item {k}" for k in held] + [f"reply rule {r}" for r in FORMAT_RULES]}
    read = run_prompt(records, MIGRATE_SOLUTION, given, ask)
    return {"rows": read.values.get("homes") or [], "ok": read.ok, "problems": read.problems}


def score_mean(scores: Sequence[float]) -> float:
    return sum(scores) / len(scores) if scores else 0.0


def compare(cases: Sequence[Mapping[str, Any]], old_prompt: Callable[[Mapping[str, Any]], str], new_prompt: Callable[[Mapping[str, Any]], str],
            ask: Callable[[str], str], score: Callable[[Mapping[str, Any], str], float]) -> Dict[str, Any]:
    """The paired gate: both prompts on the same cases, each reply scored 0 to 1 by ``score(case, reply)``. ``ok`` is the new mean being at least the old mean."""
    old, new, per_case = [], [], []
    tokens = [0, 0]
    for case in cases:
        before, after = old_prompt(case), new_prompt(case)
        tokens[0] += estimate_tokens(before)
        tokens[1] += estimate_tokens(after)
        a, b = float(score(case, ask(before))), float(score(case, ask(after)))
        old.append(a)
        new.append(b)
        per_case.append({"case": case.get("id", ""), "old": a, "new": b})
    return {"cases": len(cases), "old_mean": round(score_mean(old), 4), "new_mean": round(score_mean(new), 4), "difference": round(score_mean(new) - score_mean(old), 4),
            "ok": bool(cases) and score_mean(new) >= score_mean(old), "old_tokens_per_case": round(tokens[0] / max(len(cases), 1), 1),
            "new_tokens_per_case": round(tokens[1] / max(len(cases), 1), 1), "per_case": per_case}


def compare_rendered(cases: Sequence[Mapping[str, Any]], new_text: Callable[[Mapping[str, Any]], str]) -> Dict[str, Any]:
    """The rendered-text gate for a brief, which asks no model: each case holds the ``old_text`` the hand-written brief gave and ``new_text(case)`` forms the text from
    the records. ``ok`` is every case identical, so the worker is handed the same words as before and no paired score is needed; ``tokens`` are both sizes."""
    differing, old_tokens, new_tokens = [], 0, 0
    for case in cases:
        before, after = str(case.get("old_text", "")), new_text(case)
        old_tokens, new_tokens = old_tokens + estimate_tokens(before), new_tokens + estimate_tokens(after)
        if before != after:
            differing.append(case.get("id") or case.get("part") or "")
    return {"cases": len(cases), "identical": len(cases) - len(differing), "differing": differing, "ok": bool(cases) and not differing,
            "old_tokens": old_tokens, "new_tokens": new_tokens, "ratio": round(new_tokens / old_tokens, 3) if old_tokens else 0.0}


def spec_digest(records: Any, solution_id: str) -> str:
    """A short hash of the spec row and of the knowledge rows behind a prompt: it changes when a field or an item does."""
    spec = spec_of(records, solution_id)
    chain = set(chain_of(records, solution_id))
    held = sorted((k, json.dumps(row, sort_keys=True, default=str)) for k, row in table_of(records, "knowledge").items() if chain & set(str(row.get("solution_ids") or "").split(";")))
    body = json.dumps([sorted((str(k), str(v)) for k, v in spec.row.items()), held], sort_keys=True)
    return hashlib.sha256(body.encode("utf-8")).hexdigest()[:12]


def load_accounting(solution_id: str, folder: Path = FOLDER) -> Dict[str, Any]:
    path = folder / f"{solution_id}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def guard(records: Any, solution_id: str, folder: Path = FOLDER) -> Dict[str, Any]:
    """The regression guard for one prompt: ``changed`` when the digest of its spec and knowledge differs from the stored accounting's, and ``ok`` when the
    deterministic checks of the rating solution pass on the accounting's cases (a solution that forms briefs: its recorded lines are sound). A changed prompt that
    fails its checks must not be relied on."""
    stored = load_accounting(solution_id, folder)
    now = spec_digest(records, solution_id)
    if brief_lines(records, solution_id):
        failed = brief_failures(records, solution_id)
    else:
        failed = [c.name for c in deterministic_checks(records, solution_id, stored.get("cases", [])).checks if not c.ok]
    return {"solution_id": solution_id, "changed": bool(stored) and stored.get("digest") != now, "digest": now, "recorded": bool(stored), "ok": not failed,
            "failed": failed}


def migration_check(records: Any, solution_id: str, folder: Path = FOLDER) -> Dict[str, Any]:
    """Every part of a stored migration that code can check without a model: the accounting covers the old text, and the guard passes."""
    stored = load_accounting(solution_id, folder)
    if not stored:
        return {"solution_id": solution_id, "ok": False, "problems": ["no accounting is stored for this prompt solution"]}
    problems = verify_accounting(records, solution_id, stored.get("old_prompt", ""), stored.get("homes", []))
    found = guard(records, solution_id, folder)
    if found["changed"]:
        problems.append("the spec or its knowledge changed since the accounting was recorded: run the comparison again and update the digest")
    problems += [f"deterministic check failed: {n}" for n in found["failed"]]
    return {"solution_id": solution_id, "ok": not problems, "problems": problems, "comparison": stored.get("comparison", {})}


@implementation(MIGRATE_SOLUTION, "accounted_gate")
class AccountedGate:
    """Accounts for every instruction of the old prompt, gates the new one on the same cases and guards it afterward."""
    REQUIRES = ()

    def __init__(self, records: Any = None, folder: Path = FOLDER):
        self.records, self.folder = records, folder

    def check(self, solution_id: str, old_text: str = "", homes: Sequence[Mapping[str, Any]] = ()) -> Mapping[str, Any]:
        """The problems with an accounting (none means every instruction has one real home), or, with no old text, the stored migration's check."""
        if old_text:
            problems = verify_accounting(self.records, solution_id, old_text, homes)
            return {"solution_id": solution_id, "ok": not problems, "problems": problems, "units": len(segment(old_text))}
        return migration_check(self.records, solution_id, self.folder)

    def compare_rendered(self, cases: Sequence[Mapping[str, Any]], new_text: Callable[[Mapping[str, Any]], str]) -> Mapping[str, Any]:
        return compare_rendered(cases, new_text)

    def compare(self, cases: Sequence[Mapping[str, Any]], old_prompt: Callable[[Mapping[str, Any]], str], new_prompt: Callable[[Mapping[str, Any]], str],
                ask: Callable[[str], str], score: Callable[[Mapping[str, Any], str], float]) -> Mapping[str, Any]:
        return compare(cases, old_prompt, new_prompt, ask, score)
