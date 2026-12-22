"""A prompt is formed from its solution's records at run time, so an installed package must carry them. The folders are read from the code (every module that calls
``own_records``), never from a list kept here: a new prompt solution in a new folder fails this test until ``pyproject.toml`` ships its records."""
import ast
import importlib
import tomllib
from pathlib import Path

from hubofhubs.world.model_plumbing.solution_prompts.records import CORE_FOLDER

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "hubofhubs"
TABLES = ("solutions", "implementations", "knowledge", "problems", "ideals", "metrics")      # what csv_records reads


def folder_named(argument, module):
    """The folder an ``own_records`` argument names: a module constant, or ``Path(__file__).parent`` written in place."""
    if isinstance(argument, ast.Name):
        return Path(getattr(module, argument.id))
    return Path(eval(compile(ast.Expression(argument), "<own_records>", "eval"), {"Path": Path, "__file__": module.__file__}))      # noqa: S307  the repository's own source


def folders_read_at_run_time():
    found = {CORE_FOLDER, CORE_FOLDER.parent}
    for path in PACKAGE.rglob("*.py"):
        if "tests" in path.parts or "own_records(" not in path.read_text(encoding="utf-8"):
            continue
        module = importlib.import_module(".".join(path.relative_to(ROOT).with_suffix("").parts))
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "own_records":
                found.add(folder_named(node.args[0], module).resolve())
    return found


def test_every_record_a_prompt_is_formed_from_is_shipped_with_the_package():
    patterns = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["tool"]["setuptools"]["package-data"]["hubofhubs"]
    shipped = {p.resolve() for pattern in patterns for p in PACKAGE.glob(pattern)}
    folders = folders_read_at_run_time()
    assert len(folders) >= 6
    needed = {folder / f"{table}.csv" for folder in folders for table in TABLES if (folder / f"{table}.csv").is_file()}
    assert not needed - shipped, f"pyproject.toml [tool.setuptools.package-data] leaves out: {sorted(str(p.relative_to(PACKAGE)) for p in needed - shipped)}"
