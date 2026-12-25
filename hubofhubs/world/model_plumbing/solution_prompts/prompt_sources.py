"""Where the text of a prompt comes from, read by syntax tree: recorded parts (``brief_text`` with a literal part name), a prompt the function was given, or words written
in code. A prompt is followed through local variables (and what is appended to them), module constants, imports from the same package and the returns of helpers that
are functions of the package or methods of the same class. What cannot be followed (a method of another object, an item of data) is data: it is no words of code, and it
alone never makes a prompt recorded. Standard library only."""
import ast
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Set, Tuple

RECORDED = ("brief_text",)
KEEPS_TEXT = ("strip", "lstrip", "rstrip", "replace")      # methods whose result is the text they are called on
OVER_ITEMS = ("enumerate", "sorted", "list", "tuple", "zip", "reversed", "map", "filter")
MARKS = re.compile(r"</?[A-Za-z_]+>|\{[A-Za-z_]*\}|%[sd]")      # tags around data, places for values: they say nothing by themselves
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)


def says_something(text: str) -> bool:
    return any(c.isalpha() for c in MARKS.sub("", text))


@dataclass
class Sources:
    recorded: bool = False          # a recorded part is in it
    written: bool = False           # words written in code are in it
    given: Set[Tuple[int, str]] = field(default_factory=set)      # (function, parameter): the function's caller gave this piece of the text itself

    def add(self, other: "Sources", directly: bool = True) -> "Sources":
        self.recorded, self.written = self.recorded or other.recorded, self.written or other.written
        if directly:
            self.given |= other.given
        return self

    def from_record_or_caller(self) -> bool:
        return not self.written and (self.recorded or bool(self.given))


def parameters(function: ast.AST) -> List[ast.arg]:
    a = function.args
    return [*a.posonlyargs, *a.args, *([a.vararg] if a.vararg else []), *a.kwonlyargs, *([a.kwarg] if a.kwarg else [])]


def defaults_of(function: ast.AST) -> Dict[str, ast.expr]:
    a = function.args
    positional = [*a.posonlyargs, *a.args]
    out = {p.arg: d for p, d in zip(positional[len(positional) - len(a.defaults):], a.defaults)}
    out.update({p.arg: d for p, d in zip(a.kwonlyargs, a.kw_defaults) if d is not None})
    return out


def kept_on_node(read):
    """What ``read`` gives for a function, worked out once and kept on its node, so it lives as long as the tree it was read from."""
    def once(function: ast.AST):
        kept = function.__dict__.get(read.__name__)
        if kept is None:
            kept = function.__dict__[read.__name__] = read(function)
        return kept
    return once


@kept_on_node
def own_nodes(function: ast.AST) -> Tuple[ast.AST, ...]:
    """The nodes of a function without those of the functions and classes inside it."""
    found: List[ast.AST] = []
    stack = list(ast.iter_child_nodes(function))
    while stack:
        node = stack.pop()
        found.append(node)
        if not isinstance(node, (*FUNCTIONS, ast.ClassDef)):
            stack.extend(ast.iter_child_nodes(node))
    return tuple(found)


@dataclass(frozen=True)
class Scope:
    module: "Module"
    functions: Tuple[ast.AST, ...] = ()      # outermost first
    owner: Optional[ast.ClassDef] = None
    bound: Tuple[Tuple[str, ast.expr, "Scope"], ...] = ()      # the arguments a followed helper was called with


class Module:
    def __init__(self, package: "Package", tree: ast.Module, relative: str = "") -> None:
        self.package, self.relative, self.tree = package, relative, tree      # one tree a module: functions are known by identity
        self.names = qualified(tree)
        self.functions = {n.name: n for n in tree.body if isinstance(n, FUNCTIONS[:2])}
        self.constants: Dict[str, List[ast.expr]] = {}
        self.imports: Dict[str, Tuple[str, str]] = {}
        for node in tree.body:
            if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value is not None:
                for target in node.targets if isinstance(node, ast.Assign) else [node.target]:
                    if isinstance(target, ast.Name):
                        self.constants.setdefault(target.id, []).append(node.value)
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module and not node.level:
                for alias in node.names:
                    self.imports[alias.asname or alias.name] = (node.module, alias.name)


def qualified(tree: ast.Module) -> Dict[int, str]:
    """The name of each function as the scanner records a site: the functions around it and its own, joined with dots."""
    names: Dict[int, str] = {}
    stack: List[Tuple[ast.AST, str]] = [(tree, "")]
    while stack:
        node, within = stack.pop()
        for child in ast.iter_child_nodes(node):
            inner = within
            if isinstance(child, FUNCTIONS[:2]):
                inner = f"{within}.{child.name}" if within else child.name
                names[id(child)] = inner
            stack.append((child, inner))
    return names


class Package:
    """The modules of the folder that is scanned, read when first asked for."""

    def __init__(self, root: Path, debt: Sequence[Tuple[str, str, str]] = ()) -> None:
        self.root, self.debt = Path(root), frozenset(debt)      # (file, function, call) of the sites recorded as not yet migrated
        self.read: Dict[str, Optional[Module]] = {}
        self.forwards: Dict[int, Set[str]] = {}      # function -> the parameters it forwards; each function is read once

    def module(self, dotted: str) -> Optional[Module]:
        pieces = dotted.split(".")
        pieces = pieces[1:] if pieces[0] == self.root.name else pieces
        path = self.root.joinpath(*pieces).with_suffix(".py") if pieces else None
        if path is None or not path.is_file():
            return None
        return self.of(path)

    def of(self, path: Path) -> Optional[Module]:
        key = str(path)
        if key not in self.read:
            try:
                self.read[key] = Module(self, ast.parse(path.read_text(encoding="utf-8")), path.relative_to(self.root).as_posix())
            except (SyntaxError, UnicodeDecodeError):
                self.read[key] = None
        return self.read[key]


@kept_on_node
def inner_functions(function: ast.AST) -> Dict[str, ast.AST]:
    """The functions a function defines in its own body, by name; of two with one name, the first read."""
    found: Dict[str, ast.AST] = {}
    for node in own_nodes(function):
        if isinstance(node, FUNCTIONS[:2]):
            found.setdefault(node.name, node)
    return found


@kept_on_node
def values_by_name(function: ast.AST) -> Dict[str, List[Tuple[ast.expr, bool]]]:
    """For each name a function puts something into: ``(expression, whether it is the text itself)`` for everything it puts there."""
    found: Dict[str, List[Tuple[ast.expr, bool]]] = {}

    def put(target: ast.AST, value: ast.expr, itself: bool) -> None:
        for name in {n.id for n in ast.walk(target) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}:
            found.setdefault(name, []).append((value, itself))

    for node in own_nodes(function):
        if isinstance(node, ast.Assign):
            for t in node.targets:
                put(t, node.value, isinstance(t, ast.Name))
        elif isinstance(node, (ast.AugAssign, ast.AnnAssign, ast.NamedExpr)) and node.value is not None:
            put(node.target, node.value, True)
        elif isinstance(node, (ast.For, ast.AsyncFor)):
            put(node.target, node.iter, False)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in ("append", "extend", "insert") and isinstance(node.func.value, ast.Name):
            found.setdefault(node.func.value.id, []).extend((a, False) for a in node.args)
    return found


def local_values(function: ast.AST, name: str) -> List[Tuple[ast.expr, bool]]:
    """``(expression, whether it is the text itself)`` for everything a function puts into ``name``."""
    return [] if isinstance(function, ast.Lambda) else values_by_name(function).get(name, [])


def is_local(scope: Scope, name: str) -> bool:
    return any(name in [p.arg for p in parameters(f)] or local_values(f, name) for f in scope.functions)


def function_named(callee: ast.expr, scope: Scope) -> Optional[Tuple[ast.AST, Scope]]:
    """The function of the package (or the method of the same class) a callee names, with the scope it is read in; None for a parameter, a local value or anything else."""
    module = scope.module
    if isinstance(callee, ast.Name):
        name = callee.id
        for at in range(len(scope.functions) - 1, -1, -1):
            inner = inner_functions(scope.functions[at]).get(name)
            if inner is not None:
                return inner, Scope(module, scope.functions[:at + 1], scope.owner)
        if is_local(scope, name):
            return None
        if name in module.functions:
            return module.functions[name], Scope(module)
        if name in module.imports:
            source, original = module.imports[name]
            other = module.package.module(source)
            if other is not None and original in other.functions:
                return other.functions[original], Scope(other)
    elif isinstance(callee, ast.Attribute) and isinstance(callee.value, ast.Name):
        base = callee.value.id
        if base == "self" and scope.owner is not None:
            method = next((n for n in scope.owner.body if isinstance(n, FUNCTIONS[:2]) and n.name == callee.attr), None)
            return (method, Scope(module, (), scope.owner)) if method is not None else None
        if base in module.imports and not is_local(scope, base):
            source, original = module.imports[base]
            other = module.package.module(f"{source}.{original}")
            if other is not None and callee.attr in other.functions:
                return other.functions[callee.attr], Scope(other)
    return None


def argument(call: ast.Call, function: ast.AST, name: str) -> Optional[ast.expr]:
    """What a call gives the parameter ``name`` of ``function``."""
    keyword = next((k.value for k in call.keywords if k.arg == name), None)
    if keyword is not None:
        return keyword
    positional = [p.arg for p in [*function.args.posonlyargs, *function.args.args]]
    if positional[:1] == ["self"]:
        positional = positional[1:]
    at = positional.index(name) if name in positional else -1
    return call.args[at] if 0 <= at < len(call.args) else None


def sources(expr: ast.expr, scope: Scope, seen: Optional[Set[Tuple[int, str]]] = None) -> Sources:
    """Where the text ``expr`` makes comes from, read in ``scope``."""
    seen = set() if seen is None else seen
    out = Sources()

    def part(node: Any, directly: bool = True, where: Scope = scope) -> None:
        if node is not None:
            out.add(sources(node, where, seen), directly)

    if isinstance(expr, ast.Constant):
        out.written = isinstance(expr.value, str) and says_something(expr.value)
    elif isinstance(expr, ast.JoinedStr):
        for value in expr.values:
            part(value.value if isinstance(value, ast.FormattedValue) else value, False)
    elif isinstance(expr, ast.BinOp):
        part(expr.left, isinstance(expr.op, ast.Add))
        part(expr.right, isinstance(expr.op, ast.Add))
    elif isinstance(expr, ast.IfExp):
        part(expr.body)
        part(expr.orelse)
    elif isinstance(expr, ast.BoolOp):
        for value in expr.values:
            part(value)
    elif isinstance(expr, (ast.Tuple, ast.List, ast.Set)):
        for value in expr.elts:
            part(value, False)
    elif isinstance(expr, ast.Dict):
        for value in expr.values:
            part(value, False)
    elif isinstance(expr, (ast.GeneratorExp, ast.ListComp, ast.SetComp)):
        part(expr.elt, False)
        for generator in expr.generators:
            part(generator.iter, False)
    elif isinstance(expr, (ast.Starred, ast.Subscript)):
        part(expr.value, False)
    elif isinstance(expr, ast.Name):
        out.add(named(expr.id, scope, seen))
    elif isinstance(expr, ast.Attribute) and isinstance(expr.value, ast.Name) and expr.value.id in scope.module.imports:
        source, original = scope.module.imports[expr.value.id]
        other = scope.module.package.module(f"{source}.{original}")
        for value in (other.constants.get(expr.attr, []) if other is not None else []):
            part(value, True, Scope(other))
    elif isinstance(expr, ast.Call):
        called(expr, scope, seen, out, part)
    return out


def called(call: ast.Call, scope: Scope, seen: Set[Tuple[int, str]], out: Sources, part: Any) -> None:
    callee = call.func
    name = callee.id if isinstance(callee, ast.Name) else callee.attr if isinstance(callee, ast.Attribute) else ""
    if name in RECORDED:
        first = call.args[0] if call.args else None
        out.recorded = out.recorded or isinstance(first, ast.Constant) and isinstance(first.value, str)
        for given in [*call.args[1:2], *[k.value for k in call.keywords if k.arg == "values"]]:
            part(given, False)
        return
    found = function_named(callee, scope)
    if found is not None:
        function, inside = found
        if (id(function), "return") in seen:
            return
        names = [p.arg for p in parameters(function)]
        bound = tuple((n, a, scope) for n in names for a in [argument(call, function, n)] if a is not None)
        body = Scope(inside.module, (*inside.functions, function), inside.owner, bound)
        seen.add((id(function), "return"))
        for node in own_nodes(function):
            if isinstance(node, ast.Return) and node.value is not None:
                out.add(sources(node.value, body, seen), False)
        seen.discard((id(function), "return"))
    elif isinstance(callee, ast.Attribute) and name in (*KEEPS_TEXT, "format", "join"):
        part(callee.value, name in KEEPS_TEXT)
        for given in [*call.args, *[k.value for k in call.keywords]] if name in ("format", "join") else []:
            part(given, False)
    elif isinstance(callee, ast.Name) and name == "str":
        for given in call.args:
            part(given)
    elif isinstance(callee, ast.Name) and name in OVER_ITEMS:
        for given in call.args:
            part(given, False)


def named(name: str, scope: Scope, seen: Set[Tuple[int, str]]) -> Sources:
    out = Sources()
    for at in range(len(scope.functions) - 1, -1, -1):
        function = scope.functions[at]
        is_parameter = name in [p.arg for p in parameters(function)]
        values = local_values(function, name)
        if not is_parameter and not values:
            continue
        key = (id(function), name)
        if key in seen:
            return out
        seen.add(key)
        inner = Scope(scope.module, scope.functions[:at + 1], scope.owner, scope.bound)
        for value, itself in values:
            out.add(sources(value, inner, seen), itself)
        if is_parameter:
            given = next(((a, where) for n, a, where in scope.bound if n == name and at == len(scope.functions) - 1), None)
            if given is not None:      # a followed helper: the parameter holds what this call gave
                out.add(sources(given[0], given[1], seen))
            else:
                out.given.add((id(function), name))
                default = defaults_of(function).get(name)
                if default is not None:
                    out.add(sources(default, Scope(scope.module), seen))
        seen.discard(key)
        return out
    module = scope.module
    values, where = module.constants.get(name, []), Scope(module)
    if not values and name in module.imports:
        source, original = module.imports[name]
        other = module.package.module(source)
        if other is not None:
            values, where = other.constants.get(original, []), Scope(other)
    if (id(where.module), name) in seen:
        return out
    seen.add((id(where.module), name))
    for value in values:
        out.add(sources(value, where, seen))
    seen.discard((id(where.module), name))
    return out


def is_debt(module: Module, function: str) -> bool:
    """Whether a site of this function, or of a function inside it, is recorded as not yet migrated."""
    return any(file == module.relative and (name == function or name.startswith(function + ".")) for file, name, _ in module.package.debt)


def forwarded(function: ast.AST, inside: Scope, prompt_of: Any) -> Set[str]:
    """The parameters of ``function`` that it sends, as they were given, as the text of a model call: in its own body, in a function inside it, or through another
    function that forwards. ``prompt_of(call, scope)`` gives the expressions a call sends as text (none when it sends nothing). Each function is read once; one that
    calls itself counts as forwarding nothing while it is being read, and so does one whose own site is recorded debt: its row stands for what is sent through it."""
    known = inside.module.package.forwards
    if id(function) in known:
        return known[id(function)]
    found: Set[str] = known.setdefault(id(function), set())
    if is_debt(inside.module, inside.module.names.get(id(function), "")):
        return found
    stack: List[Tuple[ast.AST, Tuple[ast.AST, ...]]] = [(function, (*inside.functions, function))]
    while stack:
        current, chain = stack.pop()
        scope = Scope(inside.module, chain, inside.owner)
        for node in own_nodes(current):
            if isinstance(node, FUNCTIONS):
                stack.append((node, (*chain, node)))
            elif isinstance(node, ast.Call):
                for expr in prompt_of(node, scope):
                    found |= {n for owner, n in sources(expr, scope).given if owner == id(function)}
    return found
