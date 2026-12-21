"""The interface of RoleUnderstanding: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, runtime_checkable
from esoi import solution
from hubofhubs.self.step_action import declares_step_action


@declares_step_action("read")
@solution("define-each-parts-role", kind="event", entry="state_role", example="assemble-the-whole-hub")
@runtime_checkable
class RoleUnderstanding(typing.Protocol):
    """States the role of a part (what it is responsible for, what it is not, who owns that) from its record, so a part and the Assembler can both
    read it. The result names the part, says whether any record states it (``stated``), and carries ``purpose``, ``out_of_scope`` and ``hands_work_to``
    (the ids of the owners); an arm that checks the role also lists ``contradictions``, each a ``code`` and a ``detail``."""

    def state_role(self, part_id: str) -> Mapping[str, Any]: ...
