"""Answers stores: where answered ask ids are kept. ``FileAnswers`` is the default arm (one JSON file, replaced whole through a temporary file); ``MemoryAnswers`` keeps them in the process
(no path given, tests). Standard library only."""
import json
import os
import tempfile
from typing import Any, Dict, Mapping


class FileAnswers:
    """One JSON file; an unreadable or missing file is an empty store."""

    def __init__(self, path: str) -> None:
        self.path = path

    def read(self) -> Dict[str, Any]:
        try:
            with open(self.path, encoding="utf-8") as handle:
                data = json.load(handle)
            return data if isinstance(data, dict) else {}
        except (OSError, ValueError):
            return {}

    def write(self, data: Mapping[str, Any]) -> None:
        folder = os.path.dirname(os.path.abspath(self.path))
        os.makedirs(folder, exist_ok=True)
        handle, temporary = tempfile.mkstemp(dir=folder, prefix=".answers_", suffix=".json")
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            json.dump(dict(data), out, indent=1, sort_keys=True)
        os.replace(temporary, self.path)


class MemoryAnswers:
    def __init__(self) -> None:
        self.data: Dict[str, Any] = {}

    def read(self) -> Dict[str, Any]:
        return dict(self.data)

    def write(self, data: Mapping[str, Any]) -> None:
        self.data = dict(data)
