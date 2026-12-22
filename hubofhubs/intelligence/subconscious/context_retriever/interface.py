"""The interface of ContextRetrieval: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Optional, Sequence, runtime_checkable
from esoi import solution


@solution("retrieve-context-within-a-token-budget", kind="event", entry="retrieve", example={"query": "where is the retry delay computed?", "files": {"net.py": "def retry_delay(attempt):\n    return 2 ** attempt\n", "ui.py": "def draw():\n    pass\n"}})
@runtime_checkable
class ContextRetrieval(typing.Protocol):
    """Picks, from a corpus of files, the pieces of text a task needs and returns them best first within a token budget (a list of hits: unit
    id, file, first line, score, tokens). An empty list means the arm judged that no context is needed. The corpus is passed as files (path to
    text), with an optional history of past changes (date, subject, files) that arms may learn from; an arm indexes a corpus once and keeps it."""

    def retrieve(self, query: str, files: Optional[Mapping[str, str]] = None, budget_tokens: int = 4000, history: Sequence[Mapping[str, Any]] = ()) -> Sequence[Any]: ...


@solution("write-search-queries-for-a-task", kind="event", entry="write", example={"task": "Who do I phone when the boat breaks down?", "count": 3})
@runtime_checkable
class QueryWriting(typing.Protocol):
    """Writes, by one model call formed from its own record, a few short and different search queries for a task (a list of strings, empty when the reply
    cannot be read)."""

    def write(self, task: str, count: int, ask: Any) -> Any: ...


@solution("write-keyword-queries-for-a-task", kind="event", entry="write", example={"task": "find every file that reads legacy_mode", "count": 3})
@runtime_checkable
class KeywordQueryWriting(typing.Protocol):
    """Writes, by one model call formed from its own record, a few keyword or phrase queries for a full-text search over source files (a list of strings, empty
    when the reply cannot be read)."""

    def write(self, task: str, count: int, ask: Any) -> Any: ...


@solution("choose-relevant-candidates-for-a-task", kind="event", entry="choose", example={"task": "fix the retry delay", "candidates": "[0] net.py retry_delay"})
@runtime_checkable
class CandidateChoosing(typing.Protocol):
    """Chooses, by one model call formed from its own record, the numbers of the candidates genuinely relevant to a task (a list of numbers, empty when none is,
    None when the reply cannot be read)."""

    def choose(self, task: str, candidates: Any, ask: Any) -> Any: ...


@solution("describe-what-a-task-touches", kind="event", entry="describe", example={"task": "fix the retry delay", "region": "files: net.py"})
@runtime_checkable
class TaskDescribing(typing.Protocol):
    """Describes, by one model call formed from its own record, what a task did and which region it touched in one short sentence ("" when the reply cannot be
    read)."""

    def describe(self, task: str, region: str, ask: Any) -> Any: ...


@solution("find-what-records-say-about-a-need", kind="event", entry="find", example={"values": {"need": "what helps me sleep?", "records": "[n:1] slept well after a walk"}})
@runtime_checkable
class NeedFinding(typing.Protocol):
    """Finds, by one model call formed from its own record, what one group of a person's records says about a need: findings, each citing the record ids it rests
    on, read in the standard shape."""

    def find(self, values: Mapping[str, Any], ask: Any) -> Any: ...
