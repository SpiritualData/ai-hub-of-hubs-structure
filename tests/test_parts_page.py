"""The page on how the parts relate to ESOI gives the results the status page records, names every part, and links to an entry for each."""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"
PAGE = (DOCS / "explanation/how-each-part-relates-to-esoi.md").read_text(encoding="utf-8")
ENTRIES = (DOCS / "explanation/the-parts-one-by-one.md").read_text(encoding="utf-8")
STATUS = (DOCS / "reference/status.md").read_text(encoding="utf-8")
ROWS = re.findall(r"^\| \**\[([^\]]+)\]\(the-parts-one-by-one\.md#([^)]+)\)\** \| .+ \| .+ \| (.+) \|$", PAGE, re.M)
#: Results that belong to one piece inside a part, by the name of that piece on the status page.
PIECES = {"Prepare information for the Mind": "Retrieve context within a token budget"}


def recorded(name: str) -> set:
    """Every "passed/cases" the status page gives for a solution, in its own row or among the conformance tests."""
    row = "\n".join(line for line in STATUS.splitlines() if line.startswith(f"| {name} ("))
    return set(re.findall(r"\d+/\d+", row)) | set(re.findall(re.escape(name) + r" \(`[^`]+`\) (\d+/\d+)", STATUS))


def test_every_part_has_a_row_and_an_entry():
    headings = [re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-") for title in re.findall(r"^###? (.+)$", ENTRIES, re.M)]
    assert len(ROWS) == 31 and [anchor for _, anchor, _ in ROWS] == headings[:-1]


def test_every_result_is_the_recorded_one():
    for name, _, result in ROWS:
        given = re.search(r"(\d+) of (\d+)", result)
        title = name.split(": ")[-1]
        if given:
            assert "/".join(given.groups()) in recorded(PIECES.get(title, title)), (name, result)
        elif "Not measured" in result:
            assert not recorded(title), (name, recorded(title))
