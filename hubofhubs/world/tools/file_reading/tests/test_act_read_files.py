"""File Reading: lists and reads the text files of a folder, never outside it."""
import pytest

from hubofhubs.world.tools.file_reading.read_files import FolderReader


def test_lists_and_reads_text_files_and_skips_what_is_not_text(tmp_path):
    (tmp_path / "a.py").write_text("print('a')\n")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "b.md").write_text("# b\n")
    (tmp_path / "blob.bin").write_bytes(b"\xff\xfe\x00\x80")
    (tmp_path / ".git").mkdir()
    (tmp_path / ".git" / "config").write_text("x")
    reader = FolderReader()
    assert reader.list(str(tmp_path)) == ["a.py", "blob.bin", "sub/b.md"]
    assert reader.list(str(tmp_path), (".md",)) == ["sub/b.md"]
    assert reader.read(str(tmp_path)) == {"a.py": "print('a')\n", "sub/b.md": "# b\n"}


def test_a_path_outside_the_folder_is_refused(tmp_path):
    (tmp_path / "inner").mkdir()
    (tmp_path / "secret.txt").write_text("s")
    with pytest.raises(ValueError, match="outside the folder"):
        FolderReader().read(str(tmp_path / "inner"), ["../secret.txt"])


def test_the_names_of_a_folder_come_nearest_first_and_say_when_there_are_more(tmp_path):
    from hubofhubs.world.tools.file_reading import read_files
    (tmp_path / "notes" / "old").mkdir(parents=True)
    (tmp_path / ".git").mkdir()
    for name in ("prices.csv", "notes/a.md", "notes/old/b.md", ".git/config", ".env"):
        (tmp_path / name).write_text("x")
    assert read_files.names_in(str(tmp_path)) == "prices.csv, notes/a.md, notes/old/b.md"
    for n in range(read_files.MOST_NAMES):
        (tmp_path / f"f{n:03}.txt").write_text("x")
    assert read_files.names_in(str(tmp_path)).endswith(", and more") and read_files.names_in(str(tmp_path / "nowhere")) == ""
