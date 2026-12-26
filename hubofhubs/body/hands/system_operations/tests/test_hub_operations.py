"""The hub's operations for one request: whoever is to read the person's files is told which there are."""
from hubofhubs.body.hands.system_operations.hub_operations import READ_FILES, HubOperations


class NothingFound:
    def delegate(self, pieces, **kw):
        return [{**pieces[0], "text": "I could not find that file in this folder", "items": [], "met": False, "final": True}]


def test_the_files_of_the_folder_are_named_with_the_operation_and_after_a_wrong_name(tmp_path, monkeypatch):
    (tmp_path / "comparison.md").write_text("Bruns is cheaper.")
    monkeypatch.chdir(tmp_path)
    operations = HubOperations(NothingFound(), gate=None)
    assert "It holds: comparison.md." in next(op.does for op in operations.offered() if op.name == READ_FILES)
    receipt = operations.carry_out(READ_FILES, {"paths": ["suppliers.md"]})
    assert "comparison.md" in receipt.passages[-1].text
