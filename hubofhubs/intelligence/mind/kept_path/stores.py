"""Where a path's rows are kept: ``FolderKept`` (one JSON file for each path, for runs on one machine) and ``MemoryKept`` (one process). A host with a database gives its own store with the same
three calls. Also ``KeptAsk``, a model call that answers a prompt it already answered on this path from what was kept. Standard library and ``esoi`` only."""
import contextlib
import hashlib
import json
import os
import re
import threading
from pathlib import Path
from typing import Any, Callable, Dict, Mapping, Optional

from esoi.runtime.reuse_outputs import reuse

try:
    import fcntl
except ImportError:      # not on this system: the lock then holds within the process only
    fcntl = None      # type: ignore[assignment]


def plain(row: Mapping[str, Any]) -> Dict[str, Any]:
    """The row as a copy of plain JSON data; a TypeError when it holds something that is not data."""
    return json.loads(json.dumps(dict(row), ensure_ascii=False))


def unchanged(now: Optional[Mapping[str, Any]], held: Optional[Mapping[str, Any]]) -> bool:
    """Whether a slot still holds what the caller read from it."""
    if now is None or held is None:
        return now is None and held is None
    return now.get("stamp") == held.get("stamp")


class MemoryKept:
    """Rows in this process."""

    def __init__(self) -> None:
        self.rows: Dict[str, Dict[str, Dict[str, Any]]] = {}
        self.lock = threading.Lock()

    def read(self, path: str) -> Mapping[str, Mapping[str, Any]]:
        with self.lock:
            return {slot: plain(row) for slot, row in self.rows.get(path, {}).items()}

    def put(self, path: str, slot: str, row: Mapping[str, Any]) -> None:
        with self.lock:
            self.rows.setdefault(path, {})[slot] = plain(row)

    def claim(self, path: str, slot: str, row: Mapping[str, Any], held: Optional[Mapping[str, Any]] = None) -> bool:
        with self.lock:
            rows = self.rows.setdefault(path, {})
            if not unchanged(rows.get(slot), held):
                return False
            rows[slot] = plain(row)
            return True


class FolderKept:
    """Rows in one JSON file for each path under ``folder``. A write replaces the file whole, under a lock two processes share, so a reader never sees half a file."""

    def __init__(self, folder: Any) -> None:
        self.folder = Path(folder)
        self.lock = threading.Lock()

    def file_of(self, path: str) -> Path:
        name = re.sub(r"[^A-Za-z0-9._-]+", "-", path).strip("-.")[:60] or "path"
        return self.folder / f"{name}-{hashlib.sha256(path.encode('utf-8')).hexdigest()[:12]}.json"

    def load(self, path: str) -> Dict[str, Dict[str, Any]]:
        file = self.file_of(path)
        return json.loads(file.read_text(encoding="utf-8")) if file.is_file() else {}      # a file that cannot be read is an error: taken as empty, a write would be made twice

    @contextlib.contextmanager
    def alone(self, path: str):
        self.folder.mkdir(parents=True, exist_ok=True)
        with self.lock, open(self.file_of(path).with_suffix(".lock"), "w", encoding="utf-8") as handle:
            if fcntl is not None:
                fcntl.flock(handle, fcntl.LOCK_EX)
            yield

    def save(self, path: str, rows: Mapping[str, Any]) -> None:
        file = self.file_of(path)
        fresh = file.with_suffix(f".{os.getpid()}.tmp")
        fresh.write_text(json.dumps(rows, ensure_ascii=False, sort_keys=True), encoding="utf-8")
        os.replace(fresh, file)

    def read(self, path: str) -> Mapping[str, Mapping[str, Any]]:
        return self.load(path)

    def put(self, path: str, slot: str, row: Mapping[str, Any]) -> None:
        with self.alone(path):
            self.save(path, {**self.load(path), slot: plain(row)})

    def claim(self, path: str, slot: str, row: Mapping[str, Any], held: Optional[Mapping[str, Any]] = None) -> bool:
        with self.alone(path):
            rows = self.load(path)
            if not unchanged(rows.get(slot), held):
                return False
            self.save(path, {**rows, slot: plain(row)})
            return True


class KeptAsk:
    """A one-argument model call whose answers are kept on a path: the same prompt under the same ``version`` (the model, its tier) is answered from what was kept, so work that stops and starts again
    does not pay twice. An empty answer is never kept, and a store that fails only costs the call."""

    def __init__(self, ask: Callable[[str], str], store: Any, path: str, version: str = "") -> None:
        self.ask, self.store, self.path, self.version = ask, store, path, version
        self.asked, self.reused = 0, 0
        self.lock = threading.Lock()
        try:
            self.rows = dict(store.read(path))
        except Exception:      # noqa: BLE001  nothing kept is nothing reused
            self.rows = {}

    def __call__(self, prompt: str) -> str:
        slot = "call:" + reuse.digest(self.version, prompt)
        held = self.rows.get(slot)
        if held and held.get("output"):
            with self.lock:
                self.reused += 1
            return str(held["output"])
        with self.lock:
            self.asked += 1
        answer = self.ask(prompt)
        if answer:
            row = {"status": "done", "output": answer}
            self.rows[slot] = row
            try:
                self.store.put(self.path, slot, row)
            except Exception:      # noqa: BLE001  the answer is given either way
                pass
        return answer
