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
    slice_hit = [SimpleNamespace(file="pkg/a.py", id="pkg/a.py:1")]
    passage_hit = [SimpleNamespace(file="pkg/a.py", id="pkg/a.py:4")]
    assert passages.judge(case, slice_hit, units, files, Path(".")) == dict(judged=1, found=0, slice_only=1)
    assert passages.judge(case, passage_hit, units, files, Path(".")) == dict(judged=1, found=1, slice_only=0)


def test_a_case_with_no_judgeable_file_is_left_out(monkeypatch):
    monkeypatch.setattr(passages, "passage", lambda case, file, repo: {"a line that is no longer in the file"})
    case = dict(kind="topic", needed=["pkg/a.py"], commit="c")
    assert passages.judge(case, [], {}, {"pkg/a.py": "other text"}, Path(".")) is None
