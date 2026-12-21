"""The interface of FormAndContext: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, runtime_checkable
from esoi import solution
from hubofhubs.body.filemodes import match_umask  # noqa: F401  the one way the other parts give an atomically written file its normal permissions


@solution("fit-the-hub-to-a-system", kind="event", entry="describe", example="")
@runtime_checkable
class FormAndContext(typing.Protocol):
    """The AI system's form and internal context: ``describe`` reports where the system's data lives (each source says whether it belongs to the
    system or to a person), where its requests come from and which enduring integrations the AI may use and which common operations it supports with the response each supports (Muscle Memory), each declared
    by the system through an adapter; ``record_run`` keeps the run record the flow wrote. Body also owns the configuration, environment variables, secrets and stored
    authentication the tools need."""

    def describe(self, person: str = "") -> Mapping[str, Any]: ...
    def record_run(self, run: Mapping[str, Any]) -> str: ...
