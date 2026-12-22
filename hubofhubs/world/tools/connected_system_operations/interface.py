"""The interface of ConnectedOperating: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import runtime_checkable
from esoi import solution
from hubofhubs.self.step_action import declares_step_action
from hubofhubs.world.observation import Observation
from hubofhubs.world.tools.deep import OperationWriter
from hubofhubs.world.tools.goal_running import GoalRunning


@declares_step_action("execute")
@solution("operate-connected-systems", kind="event", entry="run_goal", example={"goal": "create the page Weekly notes in the connected workspace", "brief": "one write operation, then stop"})
@runtime_checkable
class ConnectedOperating(GoalRunning, typing.Protocol):
    """Calls an operation of a connected system (a write through an MCP server today; a consumer declares its own system's operations as
    another arm) and reports the result as a ``DeepResult``."""


@declares_step_action("read")
@solution("read-from-a-connected-source", kind="event", entry="read_section", example="notes/README.md")
@runtime_checkable
class SourceReading(typing.Protocol):
    """Reads one connected source the AI grounds its answers on (a folder of files, a chat workspace, a notes database, a drive, a file
    server on another machine) through one shared vocabulary: ``read_section`` a specific part of a source item, ``grep`` to locate a pattern
    across the source, ``query`` for a structured lookup, and the discovery calls ``list_sources`` and ``describe_source``. Every call
    returns an ``Observation`` and never raises (a failure is an ``Observation(kind="error")``); a source only reads, it never writes.
    A consumer supplies the credentials and the settings as data."""

    def read_section(self, rel_path: str, *, start_line: typing.Optional[int] = None, end_line: typing.Optional[int] = None,
                     heading: typing.Optional[str] = None, max_bytes: typing.Optional[int] = None) -> Observation: ...
    def grep(self, pattern: str, *, scope: typing.Optional[str] = None, max_hits: typing.Optional[int] = None) -> Observation: ...
    def query(self, spec: typing.Dict[str, typing.Any]) -> Observation: ...
    def list_sources(self) -> Observation: ...
    def describe_source(self, name: str, *, path: typing.Optional[str] = None) -> Observation: ...


@solution("write-through-mcp", kind="event", entry="write_operation", example={"name": "issues:create", "args": {"title": "Draft the launch note"}})
@runtime_checkable
class OperationWriting(OperationWriter, typing.Protocol):
    """The operation-writer interface (a named, schema-described mutating operation, reported as a value) over the MCP servers a consumer connects:
    a write is made only when an explicit write allowlist permits it."""
