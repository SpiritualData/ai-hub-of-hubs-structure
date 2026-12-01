"""A wired connection whose cited evidence file is gone is read as not wired (a stale claim never counts as a capability)."""
from types import SimpleNamespace

from hubofhubs.self.integrity.measure import cited


def test_cited_needs_the_evidence_file_of_this_consumer(tmp_path):
    (tmp_path / "pkg").mkdir()
    (tmp_path / "pkg" / "here.py").write_text("x = 1\n")
    binding = SimpleNamespace(consumer="runner", root=tmp_path)
    assert cited({"consumer": "runner", "evidence_path": "pkg/here.py"}, binding)
    assert not cited({"consumer": "runner", "evidence_path": "pkg/moved_away.py"}, binding)
    assert cited({"consumer": "runner", "evidence_path": ""}, binding)
    assert cited({"consumer": "other", "evidence_path": "pkg/moved_away.py"}, binding)
    assert cited({"consumer": "runner", "evidence_path": "pkg/moved_away.py"}, SimpleNamespace(consumer="runner", root=None))
