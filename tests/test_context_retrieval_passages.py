"""The passage check of context_retrieval: a needed file counts as found only when a shown unit holds a line the change added. No model, no network."""
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "evaluation"))

from context_retrieval import passages

DIFF = """diff --git a/pkg/a.py b/pkg/a.py
+++ b/pkg/a.py
@@ -3,0 +4,2 @@
+    return compute_the_total(items)
+    x = 1
-    return old_total(items)
"""


def test_added_lines_keep_only_lines_long_enough_to_identify_a_passage():
    assert passages.added_lines(DIFF) == {"return compute_the_total(items)"}


def test_a_shown_slice_that_misses_the_passage_is_slice_only(monkeypatch):
    monkeypatch.setattr(passages, "passage", lambda case, file, repo: {"return compute_the_total(items)"})
    files = {"pkg/a.py": "def head():\n    pass\n\ndef total(items):\n    return compute_the_total(items)\n", "pkg/b.py": "nothing"}
    units = {"pkg/a.py:1": "def head():\n    pass", "pkg/a.py:4": "def total(items):\n    return compute_the_total(items)"}
    case = dict(kind="topic", needed=["pkg/a.py", "pkg/b.py"], commit="c")
    slice_hit = [SimpleNamespace(file="pkg/a.py", id="pkg/a.py:1", tokens=5)]
    passage_hit = [SimpleNamespace(file="pkg/a.py", id="pkg/a.py:4", tokens=9)]
    tokens = dict(outside_tokens=0)
    assert passages.judge(case, slice_hit, units, files, Path(".")) == dict(judged=1, found=0, slice_only=1, shown_tokens=5, off_passage_tokens=5, **tokens)
    assert passages.judge(case, passage_hit, units, files, Path(".")) == dict(judged=1, found=1, slice_only=0, shown_tokens=9, off_passage_tokens=0, **tokens)


def test_tokens_are_split_into_passage_off_passage_and_outside_every_labelled_file(monkeypatch):
    monkeypatch.setattr(passages, "passage", lambda case, file, repo: {"return compute_the_total(items)"})
    files = {"pkg/a.py": "def head():\n    pass\n\ndef total(items):\n    return compute_the_total(items)\n"}
    units = {"pkg/a.py:1": "def head():\n    pass", "pkg/a.py:4": "def total(items):\n    return compute_the_total(items)", "pkg/h.py:1": "helper",
             "pkg/z.py:1": "unrelated"}
    case = dict(kind="topic", needed=["pkg/a.py"], helpful=["pkg/h.py"], commit="c")
    hits = [SimpleNamespace(file="pkg/a.py", id="pkg/a.py:4", tokens=9), SimpleNamespace(file="pkg/a.py", id="pkg/a.py:1", tokens=5),
            SimpleNamespace(file="pkg/h.py", id="pkg/h.py:1", tokens=3), SimpleNamespace(file="pkg/z.py", id="pkg/z.py:1", tokens=7)]
    got = passages.judge(case, hits, units, files, Path("."))
    assert (got["shown_tokens"], got["off_passage_tokens"], got["outside_tokens"]) == (24, 5, 7)


def test_a_case_with_no_judgeable_file_is_left_out(monkeypatch):
    monkeypatch.setattr(passages, "passage", lambda case, file, repo: {"a line that is no longer in the file"})
    case = dict(kind="topic", needed=["pkg/a.py"], commit="c")
    assert passages.judge(case, [], {}, {"pkg/a.py": "other text"}, Path(".")) is None
