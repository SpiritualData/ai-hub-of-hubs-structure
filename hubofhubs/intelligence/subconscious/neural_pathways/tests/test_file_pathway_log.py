"""FilePathwayLog: a file-backed ``PathwayLog``, one JSON-lines file per scope."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5]))
from hubofhubs.api import FilePathwayLog, PathwayLog  # noqa: E402

ENTRY = {"request": "what is on my schedule tomorrow", "steps": [{"kind": "read", "name": "events", "args": {"day": "tomorrow"}}], "met": True,
         "scope_tags": ["project-a"]}


def test_the_store_satisfies_the_port(tmp_path):
    assert isinstance(FilePathwayLog(str(tmp_path)), PathwayLog)


def test_an_unread_scope_loads_nothing(tmp_path):
    assert FilePathwayLog(str(tmp_path)).load("nobody") == []


def test_a_recorded_entry_loads_back_with_its_fields_and_a_computed_age(tmp_path):
    store = FilePathwayLog(str(tmp_path))
    store.record("alice", ENTRY)
    got = store.load("alice")
    assert len(got) == 1
    assert got[0]["request"] == ENTRY["request"] and got[0]["steps"] == ENTRY["steps"] and got[0]["met"] is True
    assert got[0]["scope_tags"] == ["project-a"] and got[0]["age_days"] >= 0.0


def test_two_scopes_never_see_each_other(tmp_path):
    store = FilePathwayLog(str(tmp_path))
    store.record("alice", ENTRY)
    assert store.load("bob") == []


def test_only_the_newest_entries_are_kept(tmp_path):
    store = FilePathwayLog(str(tmp_path))
    store.directory = str(tmp_path)
    import hubofhubs.intelligence.subconscious.neural_pathways.file_pathway_log as module

    old = module.KEEP_NEWEST
    module.KEEP_NEWEST = 2
    try:
        for n in range(4):
            store.record("alice", {"request": f"request {n}", "steps": [], "met": True})
        got = store.load("alice")
        assert len(got) == 2 and got[-1]["request"] == "request 3"
    finally:
        module.KEEP_NEWEST = old


def test_a_store_a_consumer_cannot_write_to_records_nothing_and_never_raises(tmp_path):
    missing = tmp_path / "does" / "not" / "exist"
    store = FilePathwayLog(str(missing / "sub"))
    store.directory = "/this/path/cannot/be/created/at/all/\x00bad"
    store.record("alice", ENTRY)        # never raises
    assert store.load("alice") == []
