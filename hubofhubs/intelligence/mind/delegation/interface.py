"""The interfaces of Delegating, PieceGating and ProjectCoding (Protocols declared with ``@solution``; the second specializes Decide when to ask a person, the third Delegate work with its authority). Importing this module runs nothing."""
import typing
from typing import Any, Callable, Collection, Mapping, Optional, Sequence, runtime_checkable
from esoi import solution
from hubofhubs.consciousness.judgment_calls.interface import JudgmentCalling


@solution("delegate-work-with-its-authority", kind="event", entry="delegate", example={"pieces": [], "authority": {}})
@runtime_checkable
class Delegating(typing.Protocol):
    """Hands each piece to the right worker, only when necessary, carrying the Representative's ``authority`` and the sub-goal's done-standard;
    returns one result per piece. It enforces three limits and owns the last: the authority (a worker category not allowed is refused), the
    goal record's ``budget`` (pieces and dollars) and cancellation (``cancelled`` is checked before each piece and reaches a running agent session
    through the worker's own stop hook). A piece it did not run comes back with ``refused`` and the reason. A piece that names no worker is answered
    from ``context`` (the view Context Intake built): its text is what the view holds, and when the view holds nothing the piece comes back with
    ``met`` false and says so."""

    def delegate(self, pieces: Sequence[Mapping[str, Any]], authority: Optional[Mapping[str, Any]] = None, budget: Optional[Mapping[str, Any]] = None,
                 cancelled: Optional[Callable[[], bool]] = None, context: Optional[Mapping[str, Any]] = None) -> Sequence[Mapping[str, Any]]: ...


@solution("gate-a-piece-before-it-is-handed-on", kind="event", entry="gate", example={"piece": {"piece": "read the file", "tool": "read-files-within-a-folder"}})
@runtime_checkable
class PieceGating(JudgmentCalling, typing.Protocol):
    """Decides whether one planned piece of work may be handed on for one person: the kind of step the piece is comes from the solution that does it (its declared ``step_action``; a piece
    with no worker is answered, which is a step too), the Nervous System reports the risk of that step ranked for the person, and Judgment Calls decides on the whole report. ``gate`` returns
    ``decision`` (``proceed``, or the decision that was made), ``refused`` (empty when the piece may go, else ``risk could not be checked``, ``no decision could be made`` or ``asked``),
    ``decided`` (the decision as Judgment Calls gave it, which carries the risk class to add to ``handled`` once the person answers) and ``taken`` (the Steps taken, for the Mind's record). It never
    hands the piece on and never raises. ``decide`` is the decision of Judgment Calls on a signal, unchanged."""

    def gate(self, piece: Mapping[str, Any], request: str = "", person: str = "", weights: Optional[Mapping[str, Any]] = None, handled: Collection[str] = (),
             evidence: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]: ...


@solution("change-a-projects-code", kind="event", entry="brief", example={"root": ".", "goal": "add a line to README.md"})
@runtime_checkable
class ProjectCoding(typing.Protocol):
    """Changes what a solution of a project is made of. Its input is that solution, found from the files, and not the solution's own interface: using a project's solution goes through its interface, and
    changing it goes through here. ``brief`` says what applies before anyone writes; ``rate`` reads the same answer over what was written and returns ``passed``, ``refused_by``, ``owed`` (a measure
    called for and not made), ``advice`` and ``why``; ``change`` does both around the caller's ``work`` and sends it back with what is missing. The done-standard of the piece is what applies to it."""

    def brief(self, root: str, files: Sequence[str] = (), goal: str = "") -> str: ...

    def rate(self, root: str, files: Sequence[str] = (), advise: bool = False) -> Mapping[str, Any]: ...

    def change(self, goal: str, root: str, work: Callable[[str], Any], files: Sequence[str] = (), rounds: int = 2) -> Mapping[str, Any]: ...
