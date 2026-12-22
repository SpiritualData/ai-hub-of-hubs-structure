"""StrReplaceEditRunner: the one-call file edit in the exact string replacement format (``str_replace_format``), the shape of Claude Code's Edit tool.

It is ``FastEditRunner`` with the edit format fixed instead of chosen by file size: the same candidate-file nomination, the same writer boundary, the same one retry that is
shown the failure, the same no-edit-is-safe rule. Only the wire format differs: a JSON list of old_string and new_string pairs, each old_string required to occur exactly
once in the file, which is the rule the model meets in its own Edit tool. Measured against the size-chosen formats on real past edits in ``evaluation/file_edit_apply``.
"""
from __future__ import annotations

from typing import Optional

from esoi import implementation

from hubofhubs.world.tools.file_editing.fast_edit import FastEditConfig, FastEditRunner, FileWriter, ModelCalling, TierResolving, TierSelection


@implementation("edit-files-as-asked", "str_replace")
class StrReplaceEditRunner(FastEditRunner):
    """One-call file editing in the Edit tool's exact string replacement format. Arguments as ``FastEditRunner``."""

    def __init__(self, *, provider: ModelCalling, writer: Optional[FileWriter] = None, registry: Optional[TierResolving] = None,
                 chooser: TierSelection = None, root: str = "", config: Optional[FastEditConfig] = None):
        # The parameters are spelled out (never ``**kwargs``): the assembly reads them to know what the arm needs (``provider``, ``chooser``) and what a caller may pass (``root``).
        config = config or FastEditConfig()
        config.edit_format = "str_replace"
        super().__init__(provider=provider, writer=writer, registry=registry, chooser=chooser, root=root, config=config)
