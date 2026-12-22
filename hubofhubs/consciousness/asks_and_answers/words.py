"""The words of asks and answers's interface (its vocabularies, limits and typed ports), kept apart so interface.py holds only the Protocol."""
import typing  # noqa: F401
from typing import Any, Callable, List, Mapping, Optional, Sequence  # noqa: F401

Runner = Callable[[Sequence[str], Optional[Mapping[str, str]], int], Any]
"""``(argument list, base environment or None, seconds) -> an object with returncode, stdout and stderr``. Run one program without a shell. The default runs a subprocess."""

Classifier = Callable[[str, Sequence[Mapping[str, str]]], Optional[str]]
"""``(free text, candidates [{"id", "label"}]) -> the id of the one candidate the text is about, or None``. The caller's fast-tier model call; the hub makes none."""
