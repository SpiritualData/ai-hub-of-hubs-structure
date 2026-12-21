#!/usr/bin/env python3
"""Trace which quest-backend prompts are reached from a live entry point; read only, holds no prompt text.

  python3 scripts/prompt_inventory/trace_usage.py [--out FILE.json]

Entry points (the roots): app/main.py (its routers' route handlers, startup hooks and in-process schedulers), the worker processes that
docker-compose.yml starts (run_inquiry_queue.py, app.services.notification_worker, app.services.overdue_reminder_worker). Scripts run by hand,
tests and migrations that are not imported by a root do not count. The graph is built from the syntax trees of every .py file under app/ and
the roots: an import brings in the imported module's top level (and its route handlers), a name used in a function body leads to the function or
constant of that name (the imported one when an import names it, else any definition of that simple name, which over-approximates).
For each prompt row of quest-backend (File and line, Call site id) it answers ``Yes`` with a chain from a root, ``No`` with the reason, or
leaves ``Unknown`` for a data-file prompt the code cannot be tied to. The result is a JSON map call site id -> [verdict, evidence].
"""
from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from collections import deque
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory_lib as lib  # noqa: E402

ROOT_FILES = ["app/main.py", "run_inquiry_queue.py", "app/services/notification_worker.py", "app/services/overdue_reminder_worker.py"]
ROUTE_METHODS = {"get", "post", "put", "patch", "delete", "websocket", "on_event", "api_route", "head", "options"}


class Graph:
    def __init__(self, root: Path):
        self.root = root
        self.files = sorted(str(p.relative_to(root)) for p in (root / "app").rglob("*.py") if "__pycache__" not in p.parts) + \
            [f for f in ROOT_FILES if not f.startswith("app/") and (root / f).exists()]
        self.mod_to_file = {self.modname(f): f for f in self.files}
        self.defs: Dict[Tuple[str, str], dict] = {}   # (file, qualname) -> {lo, hi, refs, imports, route}
        self.by_simple: Dict[str, List[Tuple[str, str]]] = {}
        self.imports: Dict[str, Dict[str, Tuple[str, str]]] = {}   # file -> local name -> (module file, original name or "")
        self.module_imports: Dict[str, Set[str]] = {}
        for f in self.files:
            self.parse(f)

    @staticmethod
    def modname(file: str) -> str:
        parts = file[:-3].split("/")
        if parts[-1] == "__init__":
            parts = parts[:-1]
        return ".".join(parts)

    def resolve(self, module: str, name: str = "") -> Optional[str]:
        for candidate in (f"{module}.{name}" if name else "", module):
            if candidate and candidate in self.mod_to_file:
                return self.mod_to_file[candidate]
        return None

    def parse(self, file: str) -> None:
        try:
            tree = ast.parse((self.root / file).read_text(encoding="utf-8", errors="replace"))
        except SyntaxError:
            return
        imap, mods = {}, set()
        pkg = self.modname(file).rsplit(".", 1)[0] if "/" in file else ""
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for a in node.names:
                    target = self.resolve(a.name)
                    if target:
                        mods.add(target)
                        imap[(a.asname or a.name).split(".")[0]] = (target, "")
            elif isinstance(node, ast.ImportFrom):
                base = node.module or ""
                if node.level:
                    parts = self.modname(file).split(".")
                    parts = parts[: len(parts) - node.level + (0 if file.endswith("__init__.py") else 0)]
                    base = ".".join(parts[:-1] if not file.endswith("__init__.py") else parts) + ("." + base if base else "") if node.level else base
                    base = base.strip(".")
                for a in node.names:
                    sub = self.resolve(base, a.name)
                    if sub and sub != self.resolve(base):
                        mods.add(sub)
                        imap[a.asname or a.name] = (sub, "")
                    target = self.resolve(base)
                    if target:
                        mods.add(target)
                        imap.setdefault(a.asname or a.name, (target, a.name))
        self.imports[file] = imap
        self.module_imports[file] = mods
        module_refs: Set[str] = set()

        def refs_of(node: ast.AST) -> Set[str]:
            out = set()
            for n in ast.walk(node):
                if isinstance(n, ast.Name):
                    out.add(n.id)
                elif isinstance(n, ast.Attribute):
                    out.add(n.attr)
                elif isinstance(n, ast.Constant) and isinstance(n.value, str) and len(n.value) < 120:
                    out.add("str:" + n.value)
            return out

        def visit(body, prefix: str):
            for node in body:
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    qual = f"{prefix}{node.name}"
                    if isinstance(node, ast.ClassDef):
                        self.defs[(file, qual)] = {"lo": node.lineno, "hi": node.end_lineno, "refs": set(), "route": False, "class": True}
                        visit(node.body, qual + ".")
                    else:
                        route = any(isinstance(d, ast.Call) and isinstance(d.func, ast.Attribute) and d.func.attr in ROUTE_METHODS
                                    or isinstance(d, ast.Attribute) and d.attr in ROUTE_METHODS for d in node.decorator_list)
                        self.defs[(file, qual)] = {"lo": node.lineno, "hi": node.end_lineno, "refs": refs_of(node), "route": route}
                        self.by_simple.setdefault(node.name, []).append((file, qual))
                else:
                    module_refs.update(refs_of(node))
                    if isinstance(node, ast.Assign):
                        for t in node.targets:
                            if isinstance(t, ast.Name):
                                self.by_simple.setdefault(t.id, []).append((file, t.id))
                                self.defs[(file, t.id)] = {"lo": node.lineno, "hi": node.end_lineno, "refs": refs_of(node.value), "route": False}
        visit(tree.body, "")
        self.defs[(file, "<module>")] = {"lo": 0, "hi": 10 ** 9, "refs": module_refs, "route": False, "module": True}
        self.by_simple.setdefault("<module>", [])

    def reach(self) -> Dict[Tuple[str, str], Optional[Tuple[str, str]]]:
        parent: Dict[Tuple[str, str], Optional[Tuple[str, str]]] = {}
        queue: deque = deque()

        def push(node, via):
            if node in self.defs and node not in parent:
                parent[node] = via
                queue.append(node)

        for f in ROOT_FILES:
            for key in self.defs:
                if key[0] == f:
                    push(key, None)
        while queue:
            cur = queue.popleft()
            file, qual = cur
            info = self.defs[cur]
            if info.get("module"):
                for mod in self.module_imports.get(file, ()):   # importing a module runs its top level and registers its routes
                    push((mod, "<module>"), cur)
                    for key, d in self.defs.items():
                        if key[0] == mod and d.get("route"):
                            push(key, cur)
            imap = self.imports.get(file, {})
            for name in info["refs"]:
                if name.startswith("str:"):
                    continue
                if name in imap:
                    target, orig = imap[name]
                    push((target, orig or name), cur)
                    push((target, "<module>"), cur)
                for key in self.by_simple.get(name, ()):
                    if key[0] == file or name not in imap:
                        push(key, cur)
            if "." in qual and not info.get("module"):   # a method is reached with its class
                push((file, qual.rsplit(".", 1)[0]), cur)
        return parent

    def chain(self, parent, node) -> str:
        path = []
        while node is not None and len(path) < 6:
            path.append(node)
            node = parent.get(node)
        path.reverse()
        names = [("module " if q == "<module>" else "") + (f"{f.rsplit('/', 1)[-1]}::{q}" if q != "<module>" else f) for f, q in path]
        return " -> ".join(names[:1] + (["..."] if len(path) > 4 else []) + names[-3:] if len(path) > 4 else names)


def enclosing(graph: Graph, file: str, lo: int, hi: int) -> Optional[Tuple[str, str]]:
    best = None
    for (f, qual), d in graph.defs.items():
        if f == file and not d.get("module") and d["lo"] <= lo and d["hi"] >= hi and (best is None or d["lo"] >= graph.defs[best]["lo"]):
            best = (f, qual)
    return best


def trace(rows: List[dict], root: Path) -> Dict[str, List[str]]:
    graph = Graph(root)
    parent = graph.reach()
    tests_only = re.compile(r"(^|/)(tests?|scripts|qar_eval|archive)/|^test_|_archive")
    result: Dict[str, List[str]] = {}
    for row in rows:
        cid = row["Call site id"]
        file, lo, hi = lib.parse_location(row["File and line"])
        symbol = re.split(r"[ .(]", cid.rpartition("::")[2])[0]
        if not file.endswith(".py"):
            stem = Path(file).stem
            hit = [k for k in parent if any(r in (f"str:{stem}", f"str:{Path(file).name}", f"str:{stem}.yaml") for r in graph.defs[k]["refs"])]
            result[cid] = ["Yes", "file name read by reachable code: " + graph.chain(parent, hit[0])] if hit else ["Unknown", f"data file {Path(file).name}: no reachable code names it"]
            continue
        if tests_only.search(file) and not file.startswith("app/"):
            result[cid] = ["No", "not under app/: dev script, test or archive, not started by any deploy service or cron"]
            continue
        if (file, "<module>") not in graph.defs:
            result[cid] = ["Unknown", "file not parsed"]
            continue
        owner = enclosing(graph, file, lo, hi)
        if owner and owner in parent:
            result[cid] = ["Yes", graph.chain(parent, owner)]
            continue
        # a constant: used when a reachable body names it
        users = [k for k in parent if symbol in graph.defs[k]["refs"] and k != (file, symbol) and (k[0] != file or file in graph.imports.get(k[0], {}) or True)]
        users = [k for k in users if k[0] != file or k[1] != "<module>" or True]
        external = [k for k in users if k[0] != file] or users
        if (file, "<module>") in parent and not owner and not users:
            result[cid] = ["No", f"module {file} is imported by live code but nothing reachable names {symbol}"]
        elif external:
            result[cid] = ["Yes", f"{symbol} named in " + graph.chain(parent, external[0])]
        elif owner:
            result[cid] = ["No", f"{owner[1]} is never called from a live entry point" if (file, "<module>") in parent else f"{file} is not imported from any live entry point"]
        else:
            result[cid] = ["No", f"{symbol} in {file} is named by no reachable code" if (file, "<module>") in parent else f"{file} is not imported from any live entry point"]
    return result


def apply(rows: List[dict], static: Dict[str, List[str]], folder: Path) -> Dict[str, str]:
    """``{call site id: "Yes: evidence" | "No: evidence" | "Unknown: evidence"}``: the static trace, overridden by the nested-agent verification of
    every No/Unknown (``usage_verification.jsonl``, which a person or sample check can correct), plus the count of production log lines in the last
    72 hours that name the module (``prod_log_counts.json``, read only over ssh; only counts are kept, never log text)."""
    checked = {}
    path = folder / "usage_verification.jsonl"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                checked[rec["call_site_id"]] = [rec["verdict"], rec["evidence"]]
    counts = json.loads((folder / "prod_log_counts.json").read_text(encoding="utf-8")) if (folder / "prod_log_counts.json").exists() else {}
    out = {}
    for row in rows:
        cid = row["Call site id"]
        verdict, evidence = checked.get(cid) or static.get(cid) or ["Unknown", "not traced"]
        module = Path(lib.parse_location(row["File and line"])[0]).stem
        if counts.get(module):
            evidence += f" (prod log, 72h: {counts[module]} lines name {module})"
        out[cid] = f"{verdict}: {evidence}".replace("\n", " ")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="")
    ap.add_argument("--apply", action="store_true", help="write the 'Used in production' column of prompts.csv from usage_static.json + usage_verification.jsonl")
    ap.add_argument("--retrace", action="store_true", help="with --apply: run the static trace again (about 3 minutes) instead of reading usage_static.json")
    args = ap.parse_args()
    config = lib.load_config()
    rows = [r for r in lib.read_rows() if r["Repository"] == "quest-backend"]
    folder = lib.CSV_PATH.parent
    if args.apply and not args.retrace and (folder / "usage_static.json").exists():
        result = json.loads((folder / "usage_static.json").read_text(encoding="utf-8"))
    else:
        result = trace(rows, lib.repo_root(config, "quest-backend"))
        if args.apply:
            (folder / "usage_static.json").write_text(json.dumps(result, indent=0), encoding="utf-8")
    from collections import Counter
    print(Counter(v[0] for v in result.values()))
    if args.apply:
        used = apply(rows, result, folder)
        all_rows = lib.read_rows()
        for row in all_rows:
            row["Used in production"] = used.get(row["Call site id"], "")
        lib.write_rows(all_rows)
        print(Counter(v.split(":")[0] for v in used.values()), "written to prompts.csv")
    if args.out:
        Path(args.out).write_text(json.dumps(result, indent=0), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
