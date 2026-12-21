"""Shared pieces of the prompt inventory: configuration, the CSV, template text and variables read from the code.

Everything here is deterministic and read only on the repositories it lists. The template of a row is the text of the prompt as the
source file holds it (a Python string value is unparsed from the syntax tree, an f-string keeps its ``{expression}`` fields; any
other file is the raw lines of the row's range), and its variables are the placeholders found in that text by code, never by a model.
"""
from __future__ import annotations

import ast
import csv
import re
import textwrap
import tomllib
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HERE = Path(__file__).resolve().parent
HUB_ROOT = HERE.parent.parent
CONFIG_PATH = HERE / "inventory.toml"
CSV_PATH = (HUB_ROOT / tomllib.loads(CONFIG_PATH.read_text(encoding="utf-8"))["inventory_csv"]).resolve()

# The columns in the order the sheet shows them. The first twelve are the requested ones; the rest are helpers the status computation uses.
COLUMNS = ["Status", "Repository", "Used in production", "Solution name", "Purpose", "Approach", "Measures of success", "Problems (one-liners)", "Ideals (one-liners)",
           "Metric formula", "Prompt template", "Variables", "Data sources", "Model tier", "Average tokens", "Baseline captured", "Instruction accounting", "File and line", "Call site id",
           "Solution id", "Solution match", "Kind", "Shared prompt path"]


def load_config() -> dict:
    return tomllib.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def repo_root(config: dict, repo: str) -> Path:
    return (HUB_ROOT / config["repos"][repo]).resolve()


def read_rows(path: Path = CSV_PATH) -> List[Dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def write_rows(rows: List[Dict[str, str]], path: Path = CSV_PATH) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({c: row.get(c, "") for c in COLUMNS})


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def call_site_id(repo: str, file: str, symbol: str) -> str:
    return f"{repo}:{file}::{symbol}"


def parse_location(text: str) -> Tuple[str, int, int]:
    file, _, rng = text.rpartition(":")
    start, _, end = rng.partition("-")
    return file, int(start), int(end or start)


# ---------------------------------------------------------------- template text

def _string_value(node: ast.AST) -> Optional[str]:
    """The text of a string expression (a literal, an f-string, a concatenation, ``.strip()``/``.format(...)``/``dedent`` of one), else None."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr):
        out = []
        for part in node.values:
            if isinstance(part, ast.Constant):
                out.append(str(part.value))
            elif isinstance(part, ast.FormattedValue):
                out.append("{" + ast.unparse(part.value) + "}")
        return "".join(out)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Mod)):
        left = _string_value(node.left)
        if left is None:
            return None
        right = _string_value(node.right)
        return left + (right if right is not None and isinstance(node.op, ast.Add) else "")
    if isinstance(node, ast.Call):
        func = node.func
        if isinstance(func, ast.Attribute) and func.attr in ("strip", "lstrip", "rstrip", "format", "format_map", "join"):
            if func.attr == "join":
                return None
            return _string_value(func.value)
        if isinstance(func, (ast.Attribute, ast.Name)) and getattr(func, "attr", getattr(func, "id", "")) in ("dedent", "cleandoc") and node.args:
            value = _string_value(node.args[0])
            return textwrap.dedent(value) if value is not None else None
    return None


def _python_template(source: str, start: int, end: int) -> Optional[str]:
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return None
    for slack in (0, 1):   # a range that is off by a line is still found, but only when nothing sits exactly inside it
        best: Optional[Tuple[int, str]] = None
        for node in ast.walk(tree):
            if not isinstance(node, (ast.Assign, ast.AnnAssign, ast.Expr, ast.Return, ast.Constant, ast.JoinedStr, ast.BinOp, ast.Call)):
                continue
            lo, hi = getattr(node, "lineno", None), getattr(node, "end_lineno", None)
            if lo is None or hi is None or lo < start - slack or hi > end + slack:
                continue
            value = node.value if isinstance(node, (ast.Assign, ast.AnnAssign, ast.Expr, ast.Return)) else node
            text = _string_value(value) if value is not None else None
            if text and (best is None or len(text) > len(best[1])):
                best = (hi - lo, text)
        if best:
            return best[1]
    return None


def _function_template(source: str, start: int, end: int) -> Optional[str]:
    """When the range is a function (a prompt builder), the string pieces it builds the prompt from, in source order (its docstring left out)."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return None
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.lineno - len(node.decorator_list) <= start <= node.lineno + 1 and node.end_lineno <= end + 1:
            doc = node.body[0] if node.body and isinstance(node.body[0], ast.Expr) and isinstance(getattr(node.body[0], "value", None), ast.Constant) else None
            pieces, covered = [], []
            for sub in ast.walk(node):
                if sub is doc or not isinstance(sub, (ast.Constant, ast.JoinedStr)) or (isinstance(sub, ast.Constant) and not isinstance(sub.value, str)):
                    continue
                if doc is not None and sub is doc.value:
                    continue
                pos = (sub.lineno, sub.col_offset, sub.end_lineno, sub.end_col_offset)
                if any(c[0] <= pos[0] and c[2] >= pos[2] and (c[0], c[1]) <= (pos[0], pos[1]) and (c[2], c[3]) >= (pos[2], pos[3]) for c in covered):
                    continue
                covered.append(pos)
                text = _string_value(sub)
                if text and text.strip():
                    pieces.append((pos[0], pos[1], text))
            if pieces:
                return "\n".join(text for _, _, text in sorted(pieces))
    return None


def extract_template(root: Path, file: str, start: int, end: int) -> Tuple[str, str]:
    """``(text, how)``: the template of a row from its file and line range. ``how`` is ``string`` (value read from the syntax tree) or ``lines``."""
    path = root / file
    source = path.read_text(encoding="utf-8", errors="replace")
    if file.endswith(".py"):
        text = _function_template(source, start, end) or _python_template(source, start, end)
        if text is not None:
            return text.strip("\n"), "string"
    lines = source.splitlines()[max(start - 1, 0):end]
    return textwrap.dedent("\n".join(lines)).strip("\n"), "lines"


# ---------------------------------------------------------------- variables

_JINJA = re.compile(r"\{\{\s*([A-Za-z_][\w.]*)")
_FIELD = re.compile(r"(?<!\{)\{\s*([A-Za-z_][\w.]*)(?:\[[^\]{}]*\])?(?:![rsa])?(?::[^{}]*)?\s*\}(?!\})")
_PERCENT = re.compile(r"%\(([A-Za-z_]\w*)\)[sdrif]")
_DOLLAR = re.compile(r"\$\{([A-Za-z_]\w*)\}")
_TS = re.compile(r"\$\{([^{}]+)\}")


def extract_variables(template: str) -> List[str]:
    """Placeholder names in the template text, in order of first appearance: ``{name}`` and ``{expr}`` fields, ``{{name}}``, ``%(name)s``, ``${name}``."""
    found: List[str] = []
    for pattern in (_JINJA, _FIELD, _PERCENT, _DOLLAR):
        for match in pattern.finditer(template):
            found.append((match.start(), match.group(1)))
    for match in _TS.finditer(template):
        found.append((match.start(), match.group(1).strip()))
    seen, out = set(), []
    for _, name in sorted(found):
        if name not in seen:
            seen.add(name)
            out.append(name)
    return out


# ---------------------------------------------------------------- where each variable's value comes from today

RETRIEVAL_WORDS = re.compile(r"retriev|search|fetch|load|lookup|find|query|context|read_|get_|select|rank|digest|index", re.I)


def _root_name(variable: str) -> str:
    return re.split(r"[.\[(]", variable.strip(), maxsplit=1)[0]


def _enclosing_function(tree: ast.AST, start: int, end: int):
    best = None
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.lineno <= start and node.end_lineno >= end:
            if best is None or node.lineno > best.lineno:
                best = node
    return best


def _describe_value(node: ast.AST) -> str:
    text = ast.unparse(node).replace("\n", " ")
    text = text if len(text) <= 70 else text[:67] + "..."
    callee = node
    while isinstance(callee, (ast.Await, ast.Attribute, ast.Subscript)) and not isinstance(callee, ast.Call):
        callee = getattr(callee, "value", callee)
        if isinstance(callee, ast.Call):
            break
    if isinstance(callee, ast.Call):
        name = ast.unparse(callee.func)
        kind = "retrieval" if RETRIEVAL_WORDS.search(name) else "function"
        return f"{kind}: {text}"
    if isinstance(node, ast.Constant):
        return f"constant: {text}"
    return f"derived: {text}"


def data_sources(root: Path, file: str, start: int, end: int, variables: List[str]) -> str:
    """For each variable of a template, where its value comes from today, read from the code: a parameter of the enclosing function (``caller``),
    an assignment in it (``function``, ``retrieval`` when the callee's name reads like a lookup, ``derived``, ``constant``), a ``.format`` or
    keyword argument, a module constant, or ``unresolved``. A template in a data file (yaml, md, txt, json) is filled by whatever loads it: ``loader``."""
    if not variables:
        return ""
    if not file.endswith(".py"):
        return "; ".join(f"{v}: loader (filled by the code that reads {file.rsplit('/', 1)[-1]})" for v in variables)
    try:
        tree = ast.parse((root / file).read_text(encoding="utf-8", errors="replace"))
    except (SyntaxError, OSError):
        return "; ".join(f"{v}: unresolved" for v in variables)
    func = _enclosing_function(tree, start, end)
    params, assigned, fills = set(), {}, {}
    if func is not None:
        for a in func.args.args + func.args.kwonlyargs + func.args.posonlyargs:
            params.add(a.arg)
        for extra in (func.args.vararg, func.args.kwarg):
            if extra:
                params.add(extra.arg)
        for node in ast.walk(func):
            targets = []
            if isinstance(node, ast.Assign):
                targets, value = node.targets, node.value
            elif isinstance(node, (ast.AnnAssign, ast.AugAssign)) and node.value is not None:
                targets, value = [node.target], node.value
            elif isinstance(node, (ast.For, ast.comprehension)):
                for name in ast.walk(node.target):
                    if isinstance(name, ast.Name):
                        assigned.setdefault(name.id, ("loop", node.iter))
                continue
            for target in targets:
                for name in ast.walk(target):
                    if isinstance(name, ast.Name):
                        assigned[name.id] = ("value", value)
    module = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    module[target.id] = node.value
    for node in ast.walk(tree):   # ``"...".format(a=expr)``, ``render(spec, a=expr)`` and ``template.replace("{a}", expr)`` fill a placeholder by name
        if isinstance(node, ast.Call) and node.lineno >= start - 2 and node.end_lineno <= end + 12:
            for kw in node.keywords:
                if kw.arg:
                    fills.setdefault(kw.arg, kw.value)
    out = []
    for variable in variables:
        name = _root_name(variable)
        if name in fills and not (name in params and isinstance(fills[name], ast.Name) and fills[name].id == name):
            out.append(f"{variable}: {_describe_value(fills[name])}")
        elif name in assigned:
            how, value = assigned[name]
            out.append(f"{variable}: {_describe_value(value)}" if how == "value" else f"{variable}: derived: loop over {ast.unparse(value)[:60]}")
        elif name in params:
            out.append(f"{variable}: caller (parameter `{name}` of {func.name})")
        elif name in module:
            out.append(f"{variable}: constant: {ast.unparse(module[name])[:60]}")
        else:
            out.append(f"{variable}: unresolved")
    return "; ".join(out)
