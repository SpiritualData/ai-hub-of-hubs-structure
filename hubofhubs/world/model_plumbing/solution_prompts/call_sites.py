"""Find the model call sites that do not go through the one prompt path, or that name no prompt solution.

A call site is a call whose callee is one of the declared model entry points (``MODEL_CALLS``: ``ask`` of Model Plumbing, ``answer`` and ``plan`` of a Model
Provider, the vendor SDK forms, a ``claude`` command started as a subprocess). It is routed when the function that holds it also calls ``run_prompt`` or ``render``
of this folder with a string literal solution id as its second argument (and, when records are given, that id is a prompt solution of them). The reading is by
syntax tree, never by words in text. Files of this folder, tests and caches are skipped.

``scan`` returns the findings; ``ratchet`` compares them with a recorded baseline (``call_site_baseline.csv``: the unmigrated sites of the day it was written) and
says which sites are new and which baseline rows have been migrated, so the count can only fall. Run by hand with
``python -m hubofhubs.world.model_plumbing.solution_prompts.call_sites [--root DIR] [--json] [--write-baseline]``. Standard library plus the hub."""
import ast
import csv
import json
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

from hubofhubs.world.model_plumbing.solution_prompts.records import is_prompt_solution

MODEL_CALLS = ("ask", "answer", "plan", "complete", "generate_content")      # entry points of the model seats, by the name the call uses
SDK_CHAINS = (("messages", "create"), ("completions", "create"), ("responses", "create"))
PATH_CALLS = ("run_prompt", "render", "render_prompt")
SKIP_PARTS = ("tests", "__pycache__", "solution_prompts", "vendor")
BASELINE = Path(__file__).with_name("call_site_baseline.csv")
FIELDS = ("file", "function", "call", "count")


@dataclass(frozen=True)
class Finding:
    file: str
    function: str
    line: int
    call: str
    kind: str          # not_through_path | unknown_prompt_solution | not_a_prompt_solution
    detail: str = ""

    def key(self) -> Tuple[str, str, str]:
        return (self.file, self.function, self.call)


def callee_chain(node: ast.AST) -> List[str]:
    """The names of a callee from the outside in: ``a.b.c`` is ``["a", "b", "c"]``; anything else is empty."""
    names: List[str] = []
    while isinstance(node, ast.Attribute):
        names.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        names.append(node.id)
    return list(reversed(names))


def is_model_call(call: ast.Call) -> str:
    """The form of ``call`` when it is a model call, else an empty string."""
    chain = callee_chain(call.func)
    if not chain:
        return ""
    if chain[-1] in MODEL_CALLS:
        return ".".join(chain[-2:]) if len(chain) > 1 else chain[-1]
    if len(chain) >= 2 and tuple(chain[-2:]) in SDK_CHAINS:
        return ".".join(chain[-2:])
    if chain[-1] in ("run", "Popen", "check_output", "check_call") and chain[:-1] == ["subprocess"]:
        first = call.args[0] if call.args else None
        parts = first.elts if isinstance(first, (ast.List, ast.Tuple)) else []
        if parts and isinstance(parts[0], ast.Constant) and isinstance(parts[0].value, str) and parts[0].value.rsplit("/", 1)[-1] == "claude":
            return "subprocess:claude"
    return ""


def path_call_id(call: ast.Call) -> Optional[str]:
    """The solution id a ``run_prompt(records, "<id>", ...)`` or ``render(records, "<id>", ...)`` call names; None for another call or a non-literal id."""
    chain = callee_chain(call.func)
    if not chain or chain[-1] not in PATH_CALLS:
        return None
    arg = call.args[1] if len(call.args) > 1 else next((k.value for k in call.keywords if k.arg == "solution_id"), None)
    return arg.value if isinstance(arg, ast.Constant) and isinstance(arg.value, str) else ""


class Visitor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.stack: List[str] = ["<module>"]
        self.calls: Dict[str, List[ast.Call]] = {}

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self.stack.append(node.name)
        self.generic_visit(node)
        self.stack.pop()

    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_Call(self, node: ast.Call) -> None:
        self.calls.setdefault(".".join(self.stack[1:]) or "<module>", []).append(node)
        self.generic_visit(node)


def scan_file(path: Path, relative: str, records: Any = None) -> List[Finding]:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (SyntaxError, UnicodeDecodeError):
        return []
    visitor = Visitor()
    visitor.visit(tree)
    found: List[Finding] = []
    for function, calls in visitor.calls.items():
        used = [path_call_id(c) for c in calls if path_call_id(c) is not None]
        for call in calls:
            form = is_model_call(call)
            if not form:
                continue
            if not used:
                found.append(Finding(relative, function, call.lineno, form, "not_through_path", "no run_prompt or render call with a solution id in this function"))
            elif "" in used and not any(used):
                found.append(Finding(relative, function, call.lineno, form, "unknown_prompt_solution", "the solution id is not a string literal"))
            elif records is not None:
                bad = [u for u in used if u and not is_prompt_solution(records, u)]
                if bad:
                    found.append(Finding(relative, function, call.lineno, form, "not_a_prompt_solution", f"not a prompt solution of the records: {bad}"))
    return found


def scan(root: Any, records: Any = None, skip: Sequence[str] = SKIP_PARTS) -> List[Finding]:
    """Every model call site under ``root`` (a folder, usually the package) that is not routed, as findings in file and line order."""
    base = Path(root)
    found: List[Finding] = []
    for path in sorted(base.rglob("*.py")):
        relative = path.relative_to(base).as_posix()
        if any(part in skip for part in path.relative_to(base).parts):
            continue
        found += scan_file(path, relative, records)
    return found


scan_model_calls = scan


def counts(findings: Iterable[Finding]) -> Dict[Tuple[str, str, str], int]:
    return dict(Counter(f.key() for f in findings))


def read_baseline(path: Path = BASELINE) -> Dict[Tuple[str, str, str], int]:
    if not path.is_file():
        return {}
    with open(path, newline="", encoding="utf-8") as handle:
        return {(r["file"], r["function"], r["call"]): int(r["count"]) for r in csv.DictReader(handle)}


def write_baseline(findings: Iterable[Finding], path: Path = BASELINE) -> int:
    rows = sorted(counts(findings).items())
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(FIELDS)
        writer.writerows((*k, n) for k, n in rows)
    return len(rows)


def ratchet(findings: Iterable[Finding], baseline: Optional[Dict[Tuple[str, str, str], int]] = None) -> Dict[str, List[Any]]:
    """``new``: sites (or extra calls at a site) the baseline does not hold, which must go through the path; ``migrated``: baseline rows that no longer have
    a finding, to be removed from the baseline so the count only falls."""
    held = read_baseline() if baseline is None else baseline
    now = counts(findings)
    new = [(k, n - held.get(k, 0)) for k, n in sorted(now.items()) if n > held.get(k, 0)]
    migrated = [(k, n - now.get(k, 0)) for k, n in sorted(held.items()) if n > now.get(k, 0)]
    return {"new": new, "migrated": migrated}


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    root = Path(args[args.index("--root") + 1]) if "--root" in args else Path(__file__).resolve().parents[3]
    found = scan(root)
    if "--write-baseline" in args:
        print(f"baseline written: {write_baseline(found)} rows")
        return 0
    if "--json" in args:
        print(json.dumps([f.__dict__ for f in found], indent=1))
    else:
        for f in found:
            print(f"{f.file}:{f.line} {f.function} {f.call} {f.kind}")
        print(f"{len(found)} model call site(s) not through the prompt path")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())
