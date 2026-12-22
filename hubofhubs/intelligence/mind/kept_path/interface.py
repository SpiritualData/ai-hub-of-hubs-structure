"""The interface of PathContinuing: a Protocol declared with ``@solution``, the step it runs and the port its outputs are kept through. Importing this module runs nothing."""
import typing
from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Optional, Sequence, Tuple, runtime_checkable
from esoi import solution


class NothingHappened(Exception):
    """A step that writes raises this when it failed before it changed anything, so it may be run again. Any other error leaves it unknown whether the write happened."""


class KeptOutputs(typing.Protocol):
    """Where a path's rows are kept: a folder for a run on one machine, a database for a host. A row is plain JSON data under a ``slot`` of a ``path``."""

    def read(self, path: str) -> Mapping[str, Mapping[str, Any]]: ...

    def put(self, path: str, slot: str, row: Mapping[str, Any]) -> None: ...

    def claim(self, path: str, slot: str, row: Mapping[str, Any], held: Optional[Mapping[str, Any]] = None) -> bool:
        """Write ``row`` only when the slot still holds ``held`` (compared by its ``stamp``; None: the slot is empty), in one atomic act. False when someone else was first."""
        ...


@dataclass(frozen=True)
class PathStep:
    """One step. ``run(values)`` gets ``{step id: value}`` of the steps in ``needs``. A step with ``question`` returns an AI's answer ``{"value", "sure", "source"}``; what depends on it gets the
    value. ``writes``: it changes something outside the path, so it is claimed before it runs and is never repeated."""
    step_id: str
    run: Callable[[Mapping[str, Any]], Any]
    needs: Tuple[str, ...] = ()
    inputs: Any = None                      # plain data the step reads besides its needs: it is part of what its output is kept under
    version: str = ""                       # of the code, prompt and model that make the output (``esoi.runtime.reuse_outputs.reuse.version_of``)
    question: str = ""                      # the application question this step answers
    topic: str = ""                         # the same for the same question in another path
    harm: str = "redo"                      # what a wrong answer does through this step (the words of Confirm or proceed on an AI answer)
    writes: bool = False
    check: Optional[Callable[[Mapping[str, Any]], Any]] = None                 # after a crash: what the write made, or None when it did not happen
    revise: Optional[Callable[[Any, Mapping[str, Any]], Any]] = None           # change what was already written, given its output and the new values
    undo: Optional[Callable[[Any], Any]] = None                                # take back what was already written


@dataclass
class PathResult:
    """``status``: ``done``, ``waiting`` (for ``asks`` or ``stuck``), ``busy`` (another run holds a write) or ``failed`` (``error``). ``ran`` and ``reused`` name steps; ``later`` is what to confirm
    afterwards; ``check_again`` names answers the person gave before something under them changed; ``stuck`` names writes only a person can settle; ``not_reached`` the steps that wait."""
    status: str
    outputs: Mapping[str, Any] = field(default_factory=dict)
    ran: Sequence[str] = ()
    reused: Sequence[str] = ()
    asks: Sequence[Mapping[str, Any]] = ()
    later: Sequence[Mapping[str, Any]] = ()
    check_again: Sequence[str] = ()
    stuck: Sequence[Mapping[str, Any]] = ()
    not_reached: Sequence[str] = ()
    left_behind: Sequence[str] = ()      # writes an earlier run made for steps this path no longer has
    error: str = ""


@solution("continue-a-path-from-kept-outputs", kind="event", entry="carry_on", keep="never", example={"path": "demo", "steps": []})
@runtime_checkable
class PathContinuing(typing.Protocol):
    """Runs a path of steps, each at most once for what feeds it, and continues it from wherever it stopped. ``answers`` are a person's: ``{step id: value}`` for a question, and for a write that is
    ``stuck`` one of ``it-happened``, ``do-it`` or ``leave``. ``person`` names whose record of answers is read and kept."""

    def carry_on(self, path: str, steps: Sequence[PathStep], answers: Optional[Mapping[str, Any]] = None, person: str = "") -> PathResult: ...
