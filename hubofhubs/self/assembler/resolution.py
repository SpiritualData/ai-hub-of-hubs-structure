"""The hub's binding of the generic ``esoi.runtime.assemble_by_name.assemble``: one ``Assembler`` for scope ``hubofhubs``, and the public names a consumer
imports. Name validation, safe loading, the cascade, needs from typed parameters, build order and startup failure are the
library's (``esoi/docs/explanation/what-belongs-where.md``); the seats are in ``hubofhubs.seats``.
"""
import os
import threading
from contextlib import contextmanager
from pathlib import Path

from esoi import Assembler, AssemblyConfig

SCOPE = "hubofhubs"
PACKAGE_DIR = Path(__file__).resolve().parents[2]


def interface_modules():
    """The dotted modules that declare the solutions: every ``interface.py`` beside a solution's code, and the goal-running protocol the three
    goal-running tools extend."""
    found = sorted(PACKAGE_DIR.rglob("interface.py")) + [PACKAGE_DIR / "world" / "tools" / "goal_running.py"]
    return tuple(".".join([SCOPE, *path.relative_to(PACKAGE_DIR).with_suffix("").parts]) for path in found)


HUB = Assembler(SCOPE, PACKAGE_DIR, modules=interface_modules())
choice, names, register, resolve = HUB.choice, HUB.names, HUB.register, HUB.resolve


def process_environment():
    """The process environment, as a mapping. The only place in the hub that reads it: the user-facing entry functions
    (``assemble``, ``run``, ``stream``, ``needs``) call this when the caller gave no ``environ``; every core module takes a mapping."""
    return os.environ


def assembler() -> Assembler:
    """The hub's own ``Assembler``, for a package that builds on the hub: ``Assembler(scope, dir, parent=hubofhubs.assembler())``
    inherits every seat and default, and states only the arms and choices that differ. ``assemble()`` below is unchanged."""
    return HUB


_PATH_LOCK = threading.RLock()


@contextmanager
def programs_on(environ):
    """Run the assembly with the programs it looks for found on the PATH of ``environ``, and on no other. The library's requirement check looks a
    program up on the process PATH; a caller who gave an ``environ`` (``environ={}``: none, the sandbox and test form) means that environment, so a
    program only the process can see is unmet and its seat stays pending, never built and never started."""
    with _PATH_LOCK:
        process = process_environment()
        before = process.get("PATH")
        process["PATH"] = str(environ.get("PATH", "") or "")
        try:
            yield
        finally:
            if before is None:
                process.pop("PATH", None)
            else:
                process["PATH"] = before


def scoped_lazies(part, environ, pending=None, seen=None):
    """Hold every part of ``part`` that is built on first use to ``environ``: the build runs with the programs of that environment, and the parts it builds are held to
    it in turn; a part that the assembly reported pending for that environment stays unbuilt (``AssemblyError`` with the line saying why). Without this a part built late (a search, a model call) would look for its program on the process's PATH and start it although the caller said
    ``environ={}``."""
    from esoi.runtime.assemble_by_name.lazy_need import LazyNeed
    seen = set() if seen is None else seen
    if id(part) in seen or part is None:
        return part
    seen.add(id(part))
    for value in list(getattr(part, "__dict__", {}).values()):
        if type(value) is LazyNeed:      # ``type`` never reads an attribute, so the stand-in is not built by looking at it
            if value.__dict__.get("scoped"):
                continue
            def build(inner=value.build, label=value.label):
                if label in (pending or {}):
                    from esoi import AssemblyError
                    raise AssemblyError(pending[label])
                with programs_on(environ):
                    built = inner()
                scoped_lazies(built, environ, pending, seen)
                return built
            value.build, value.scoped = build, True
        elif type(value).__module__.startswith("hubofhubs") and hasattr(value, "__dict__"):
            scoped_lazies(value, environ, pending, seen)
    return part


def assemble(config=None, provided=None, *, arms=None, options=None, environ=None, lock=None):
    """The hub's one-line assembly.

    ``assemble()`` builds every seat whose selected arm needs nothing from the consumer and lists the others in
    ``result.pending`` (one line each saying what to pass); it raises only for a name that does not exist or a cycle. A consumer
    names only what differs: ``arms={seat: arm name}``, ``options={seat: {argument: value}}``, ``provided={seat: object}``.
    ``environ`` defaults to the process environment (``environ={...}`` replaces it, ``environ={}`` means none; the sandbox and
    test form): an arm that declares ``ENVIRON = {option: variable}`` has those options filled from it, ``options`` always win, and a selected arm whose
    required variable is absent stays in ``pending`` with a line naming the variable. Reasons name variables, never values.
    ``lock`` is a lock file path or mapping (``esoi lock``) that keeps the arms you locked until you update it.
    Passing an ``AssemblyConfig`` as ``config`` is the strict form: exactly its ``solutions`` are built and an unmet need raises.
    """
    if config is not None:
        if arms or options or environ or lock:
            raise TypeError("pass either an AssemblyConfig or arms/options/environ/lock, not both")
        if config.consumer_environ:      # a strict config that names an environment is held to it; one that names none builds on the process's
            with programs_on(config.consumer_environ):
                return HUB.assemble(config, provided)
        return HUB.assemble(config, provided)
    env = dict(process_environment() if environ is None else environ)
    from hubofhubs.self.assembler.availability import stand_ins     # late: it reads the arms, which import this module
    chosen, _standing = stand_ins(HUB, env, arms, options, lock)
    with programs_on(env):
        built = HUB.assemble_defaults(AssemblyConfig(selections=chosen, options=dict(options or {}), consumer_environ=env, lock=lock), provided)
    if environ is not None:      # a caller who gave an environment holds the parts built later to it too
        for part in list(getattr(built, "objects", {}).values()) if hasattr(built, "objects") else []:
            scoped_lazies(part, env, dict(getattr(built, "pending", {}) or {}))
    return built
