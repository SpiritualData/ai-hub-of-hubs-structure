"""The interface of EsoiApplying: a Protocol declared with ``@solution``, and the one port of its job, the records location. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, runtime_checkable
from esoi import solution


class RecordsSource(typing.Protocol):
    """Where the ESOI specifications live: the one place a consumer says whether its specifications are tables in memory (the default), a files tree or the rows of a
    service. ``read`` returns the subject's records as ``{table: {record id: {column: value}}}`` (tables: ``problems``, ``ideals``, ``solutions``,
    ``implementations``, ``metrics``, ``profiles``); ``apply`` carries out one normalized edit and answers ``{"status": ...}`` with ``applied``,
    ``unchanged`` (an ensure-one that found the record already there), ``proposed`` (held until a person approves, with the ``decision`` it waits on)
    or ``refused`` (with the ``reason``, plain). An edit's ``op`` is ``set``, ``add``, ``milestone``, ``milestone_work``, ``retire`` (with ``why``; nothing is deleted) or
    ``undo`` (answered with the ``field`` put back, its value ``before`` and ``after``); a location that does not offer one refuses it. ``words``, when an edit carries them, are the
    person's own words asking for the change: the location keeps them and decides what they allow."""

    def read(self, subject: str) -> Mapping[str, Mapping[str, Mapping[str, Any]]]: ...

    def apply(self, edit: Mapping[str, Any]) -> Mapping[str, Any]: ...


@solution("apply-changes-to-esoi-specifications", kind="event", entry="apply", example={"change": {}})
@runtime_checkable
class EsoiApplying(typing.Protocol):
    """Applies a proposed change to the specs and metrics of the system as one field edit, or as one ensure-one record, or refuses it with the reason."""

    def apply(self, change: Mapping[str, Any]) -> Mapping[str, Any]: ...

    def read(self, subject: str = "") -> Mapping[str, Mapping[str, Mapping[str, Any]]]: ...


@solution("read-how-sure-a-person-is-from-their-words", kind="event", entry="read", example={"words": "probably Lisbon"})
@runtime_checkable
class CertaintyReading(typing.Protocol):
    """Reads, by one small model call formed from its own record, the level of ESOI's certainty scale that a person's words express about their answer, or None
    when the words say nothing about it."""

    def read(self, words: str, ask: Any) -> Any: ...
