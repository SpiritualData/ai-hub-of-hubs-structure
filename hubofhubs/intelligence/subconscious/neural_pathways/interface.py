"""The interface of Pathing: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, List, Mapping, Sequence, runtime_checkable
from esoi import solution


@solution("offer-steps-that-similar-requests-needed", kind="event", entry="pathway", example={"request": "what is on my schedule tomorrow?"})
@runtime_checkable
class Pathing(typing.Protocol):
    """The steps usually taken for a request, learned from what similar earlier requests did. ``pathway`` offers, best first, the steps (context reads and tool
    calls) that earlier similar requests took and that served an answer that met its goal, each as ``kind`` (``read`` or ``tool``), ``name``, ``args`` (exactly as
    recorded), ``strength`` (grown by repeated success, faded by disuse), ``seen`` (how many similar requests that met their goal took it) and ``why``. A consumer
    may run the ``read`` steps before the Mind plans, and shows the ``tool`` steps as a hint; this part runs nothing."""

    def pathway(self, request: str, limit: int = 4) -> Sequence[Mapping[str, Any]]: ...


@runtime_checkable
class PathwayLog(typing.Protocol):
    """Where the turns a consumer's person has had are kept, for Neural Pathways to learn the usual steps from. This is a plain port, not a second
    ``@solution``: a system says through it where its own log lives, never how pathways are learned from it. ``scope`` names whose log it is (a consumer
    passes its own user id, or any other key that separates one person's or project's turns from another's), so one scope's turns never reach another's.
    ``load`` returns the entries, newest last, each as ``request``, ``steps`` (``{kind, name, args}``), ``met``, ``age_days`` and ``scope_tags``; ``record``
    keeps one entry (``request``, ``steps``, ``met``, ``scope_tags``; the store stamps the time). Both are best-effort and never raise: a failing store
    loads nothing and records nothing, so a turn never fails because its log could not be read or written."""

    def load(self, scope: str) -> List[Mapping[str, Any]]: ...

    def record(self, scope: str, entry: Mapping[str, Any]) -> None: ...
