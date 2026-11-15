"""Logs and errors never reach the screen: the opencode client owns the terminal, so a raw log line or a stray write to the error stream is painted over its input rows.

While the client runs, the process's logging goes to a file in full, anything written to the error stream goes to the same file, and the person reads one short plain note in
the transcript (the one place that writes updates) for the first few distinct warnings and every new error: the first sentence, no time, level or logger name. The rest, and every repeat of a notice already shown (the same message with other values), are counted
in one closing line that says where the details are. A record that says ``in_transcript=False`` (its ``extra``: the program already tells the person in words of its own) goes to the
file only. Which warnings matter is for the call that raises them to say, by the level and that flag; nothing here reads the words of a message to decide that.
Standard library only; no environment reads."""
from __future__ import annotations

import logging
import re
import sys
import tempfile
import threading
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Any, Callable, Dict, Optional, Sequence, Union

NOTES_SHOWN = 3
LINE_CHARS = 400
SUMMARY_DELAY = 1.5
FILE_BYTES = 1_000_000
FORMAT = "%(asctime)s %(levelname)s %(name)s %(message)s"
Say = Callable[[Union[str, Sequence[str]]], None]


def first_sentence(message: str, limit: int = LINE_CHARS) -> str:
    """The first sentence of a message on one line, at most ``limit`` characters."""
    lines = [ln for ln in str(message).splitlines() if ln.strip()]
    first = " ".join(lines[0].split()) if lines else ""
    end = re.search(r"[.!?](?=\s|$)", first)
    if end:
        first = first[:end.start()]
    first = first.strip()
    return first if len(first) <= limit else first[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "..."


class ErrorStreamFile:
    """Stands in for the error stream while the client runs: whatever is written goes to the log file, never to the terminal."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self.lock = threading.Lock()

    def write(self, text: str) -> int:
        try:
            with self.lock, open(self.path, "a", encoding="utf-8") as out:
                out.write(text)
        except OSError:
            pass
        return len(text)

    def flush(self) -> None:
        return None

    def isatty(self) -> bool:
        return False


class ScreenLog(logging.Handler):
    """The root logging handler while a client owns the screen: every record in full to the file, short plain notes to the transcript through ``say``."""

    def __init__(self, say: Say, path: Path, shown: int = NOTES_SHOWN) -> None:
        super().__init__()
        self.say, self.path, self.shown = say, path, shown
        self.seen: Dict[Any, int] = {}
        self.lines_shown = 0
        self.more = 0
        self.timer: Optional[threading.Timer] = None
        self.lock_notes = threading.Lock()
        self.file: Optional[logging.Handler] = None
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            self.file = RotatingFileHandler(path, maxBytes=FILE_BYTES, backupCount=2, encoding="utf-8", delay=True)
            self.file.setFormatter(logging.Formatter(FORMAT))
            self.file.handleError = lambda record: None      # a full disk never reaches the screen
        except OSError:
            self.file = None

    def emit(self, record: logging.LogRecord) -> None:
        try:
            if self.file is not None:
                self.file.handle(record)
            note = self.note_of(record)
            if note:
                self.say(note)
            if self.more:
                self.arm_summary()
        except Exception:  # noqa: BLE001 -- a logging problem must never reach the screen; the file has the record
            pass

    def note_of(self, record: logging.LogRecord) -> str:
        """The one plain line this record adds to the transcript, or the empty string."""
        if getattr(record, "in_transcript", True) is False or record.levelno < logging.WARNING:
            return ""
        short = first_sentence(record.getMessage())
        if not short:
            return ""
        # One cause is one call site with one message template (``record.msg`` before its arguments are filled in), so "failed for area 'a'",
        # "failed for area 'b'" and the rest are one notice counted, not a line each. Which part of a message is the template is the call's
        # own structure; nothing here reads the words.
        cause = (record.name, str(record.msg))
        with self.lock_notes:
            if cause in self.seen:
                self.seen[cause] += 1
                self.more += 1
                return ""
            self.seen[cause] = 1
            if record.levelno < logging.ERROR:
                if self.lines_shown >= self.shown:
                    self.more += 1
                    return ""
                self.lines_shown += 1
        return short

    def arm_summary(self) -> None:
        if self.timer is not None:
            self.timer.cancel()
        self.timer = threading.Timer(SUMMARY_DELAY, self.write_summary)
        self.timer.daemon = True
        self.timer.start()

    def write_summary(self) -> None:
        """One closing line counting the notices not shown and saying where the details are."""
        with self.lock_notes:
            more, self.more = self.more, 0
        if more:
            try:
                self.say(f"{more} more notice{'' if more == 1 else 's'}. Details: {self.path}")
            except Exception:  # noqa: BLE001
                pass

    def close(self) -> None:
        if self.timer is not None:
            self.timer.cancel()
        if self.file is not None:
            self.file.close()
        super().close()


def keep_logs_off_the_screen(say: Say, path: str = "") -> Callable[[], None]:
    """Route logging and the error stream away from the terminal until the returned function is called, which restores both."""
    log_path = Path(path) if path else Path(tempfile.gettempdir()) / "ahohs-session.log"
    root = logging.getLogger()
    before_handlers, before_level, before_stderr = list(root.handlers), root.level, sys.stderr
    handler = ScreenLog(say, log_path)
    for old in before_handlers:
        root.removeHandler(old)
    root.addHandler(handler)
    root.setLevel(min(before_level or logging.WARNING, logging.WARNING) if before_level else logging.WARNING)
    sys.stderr = ErrorStreamFile(log_path)       # type: ignore[assignment]
    logging.captureWarnings(True)

    def restore() -> None:
        handler.write_summary()
        root.removeHandler(handler)
        handler.close()
        for old in before_handlers:
            root.addHandler(old)
        root.setLevel(before_level)
        sys.stderr = before_stderr
        logging.captureWarnings(False)
    return restore


__all__ = ["ScreenLog", "ErrorStreamFile", "keep_logs_off_the_screen", "first_sentence"]
