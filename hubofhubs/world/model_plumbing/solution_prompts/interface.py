"""The interfaces of Solution Prompts: Protocols declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Callable, Mapping, Optional, Sequence, Tuple, runtime_checkable
from esoi import solution


@solution("form-a-prompt-from-its-solution", kind="event", entry="run", example={"solution_id": "read-how-sure-a-person-is-from-their-words", "values": {"words": "probably Lisbon"}})
@runtime_checkable
class PromptForming(typing.Protocol):
    """Forms the prompt of a prompt solution from its own record (application question first, then the chosen spec fields with each slot's explanatory phrase, the
    risks of its tags, the knowledge for each slot), asks the model through ``ask`` and reads the reply in the standard shape: a value and a certainty per slot of the
    parameters (newly integrating a solution) or the inputs (the structure exists). ``render`` forms the prompt without asking; ``parse`` reads a reply."""

    def render(self, solution_id: str, values: Optional[Mapping[str, Any]] = None, **options: Any) -> Any: ...

    def parse(self, rendered: Any, reply: Any) -> Any: ...

    def run(self, solution_id: str, values: Optional[Mapping[str, Any]], ask: Callable[[str], str], **options: Any) -> Any: ...


@solution("select-knowledge-for-a-slot", kind="event", entry="select", example={"solution_id": "read-how-sure-a-person-is-from-their-words"})
@runtime_checkable
class KnowledgeSelecting(typing.Protocol):
    """Selects the knowledge items of a solution (and of the solutions on its chain) for each parameter or input: all of a place's items when it holds a
    threshold number or fewer, else the best few for the request through the hub's ranked retrieval. Returns ``{slot: Selection}``."""

    def select(self, records: Any, solution_id: str, request: str = "", slots: Sequence[str] = (), kinds: Optional[Sequence[str]] = None,
               also: Sequence[str] = (), lessons: Optional[Mapping[str, Sequence[str]]] = None) -> Mapping[str, Any]: ...


@solution("rate-a-prompt-solution", kind="event", entry="rate", example={"solution_id": "read-how-sure-a-person-is-from-their-words"})
@runtime_checkable
class PromptRating(typing.Protocol):
    """Rates one prompt solution: the deterministic checks (``rate``), then, only when they all pass, ESOI's Tier 1 questions as a ``brief`` for the agent and its
    answers ``record``-ed through ESOI."""

    def rate(self, solution_id: str, cases: Sequence[Mapping[str, Any]] = ()) -> Mapping[str, Any]: ...

    def brief(self, config: Any, metric_id: str, arm: str, solution_id: str, cases: Sequence[Mapping[str, Any]] = ()) -> Mapping[str, Any]: ...

    def record(self, config: Any, metric_id: str, arm: str, solution_id: str, answers: Sequence[Tuple[float, str]], by: str, **options: Any) -> Mapping[str, str]: ...


@solution("write-a-prompt-solution-spec", kind="event", entry="draft", example={"request": "Classify a request as urgent or not."})
@runtime_checkable
class SpecWriting(typing.Protocol):
    """Drafts, or revises from feedback, the spec row of a prompt solution from a request in words, through the core path: the model fills the new spec's
    parameters, inputs and outputs, each with its explanatory phrase and a certainty. Returns the row, the core it ``uses`` and the ``mark`` row that records that,
    the certainty per field and what is missing."""

    def draft(self, request: str, ask: Callable[[str], str], existing: Optional[Mapping[str, Any]] = None, feedback: str = "") -> Mapping[str, Any]: ...


@solution("get-the-data-for-named-slots", kind="event", entry="get", example={"solution_id": "read-how-sure-a-person-is-from-their-words", "slots": ["words"]})
@runtime_checkable
class SlotSupplying(typing.Protocol):
    """Gets the data for the named slots of a prompt solution that the caller did not give: each slot is supplied by the solution the prompt solution uses whose
    Outputs cell names it, one supplier once for all its slots and independent suppliers in parallel. Returns ``data`` (each slot as a named value with its
    provenance and certainty), ``selections`` (the large sources that were ranked and cut) and ``problems``."""

    def get(self, records: Any, solution_id: str, slots: Sequence[str], given: Optional[Mapping[str, Any]] = None, request: str = "") -> Mapping[str, Any]: ...


@solution("migrate-a-prompt-to-a-solution", kind="event", entry="check", example={"solution_id": "read-how-sure-a-person-is-from-their-words"})
@runtime_checkable
class PromptMigration(typing.Protocol):
    """Checks that a prompt moved into a solution lost nothing: with an old text and the homes proposed for its units, the problems with the accounting; with a
    solution id alone, the stored migration (accounting, digest and checks). ``compare`` runs the old and new prompts on the same cases and gates on the paired scores."""

    def check(self, solution_id: str, old_text: str = "", homes: Sequence[Mapping[str, Any]] = ()) -> Mapping[str, Any]: ...

    def compare(self, cases: Sequence[Mapping[str, Any]], old_prompt: Callable[[Mapping[str, Any]], str], new_prompt: Callable[[Mapping[str, Any]], str],
                ask: Callable[[str], str], score: Callable[[Mapping[str, Any], str], float]) -> Mapping[str, Any]: ...


@solution("brief-a-worker-session", kind="event", entry="render", example={"part": "wrap_up_message"})
@runtime_checkable
class WorkerBriefing(typing.Protocol):
    """Forms the brief of a worker session (its rules of work, a message to continue, finish or wrap up, a standards text) from the recorded lines of one part: the lines
    that fit the options given, joined in the order of their ids, with the named values put in. A brief asks no question and reads no reply. Returns the text and the ids
    of the lines it holds."""

    def render(self, part: str, values: Optional[Mapping[str, Any]] = None, options: Sequence[str] = ()) -> Any: ...


@solution("form-a-compact-prompt-from-its-solution", kind="event", entry="run", example={"solution_id": "write-search-queries-for-a-task", "values": {"task": "find the ferry times", "count": 3}})
@runtime_checkable
class CompactPromptForming(typing.Protocol):
    """Forms a prompt solution's prompt in the compact form (the question and its slots, without the connection one-liners and measures of success), for a call
    where critical thinking is not the point and its own measurement shows the compact form holds quality; otherwise as Form a prompt from its solution."""

    def render(self, solution_id: str, values: Optional[Mapping[str, Any]] = None, **options: Any) -> Any: ...

    def run(self, solution_id: str, values: Optional[Mapping[str, Any]], ask: Callable[[str], str], **options: Any) -> Any: ...
