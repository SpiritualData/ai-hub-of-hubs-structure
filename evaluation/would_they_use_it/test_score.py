"""The scoring and the counting of reviews, on made-up reviews. No model is called. Run by its path."""
import json
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from would_they_use_it import interface, keep_reviews, prepare, score  # noqa: E402


def ratings(purpose, rest=1):
    return {name: purpose if name == "purpose" else rest for name in interface.NAMES}


def review(number, purpose=1, stops=False):
    issues = [{"severity": "stops me", "where": "README.md", "saw": "made up", "better": "made up"}] if stops else []
    return {"id": f"P-{number:03d}", "judge": "made-up", "tried": "nothing", "issues": issues, "ahohs": ratings(purpose), "usual_way": ratings(0.5, 0.5), "decision": "try", "feedback": "I made this up."}


@pytest.fixture
def folder(tmp_path, monkeypatch):
    shutil.copy(HERE / "cases.json", tmp_path)
    monkeypatch.setattr(interface, "HERE", tmp_path)
    return tmp_path


def keep(folder, name, rows, version="v1"):
    path = folder / f"{name}.json"
    path.write_text(json.dumps(rows))
    keep_reviews.keep(version, [str(path)])
    return interface.reviews()


def cases():
    return {case["id"]: case for case in json.loads((HERE / "cases.json").read_text())}


def one(identifier, way="ahohs"):
    return score.score_case(interface.reader(way), cases()[identifier])


def test_the_hundred_and_the_first_thirty():
    people = [case for case in cases().values() if case["kind"] == "perspective"]
    assert len(people) == 100 and len({case["args"]["doubt"] for case in people}) == 100
    assert [case["id"] for case in people if case["stratum"].startswith("first-")] == [f"P-{n:03d}" for n in range(1, 31)]
    assert {case["area"] for case in people} == {case["area"] for case in people[:30]} == set(keep_reviews.AREAS)


@pytest.mark.parametrize("purpose, rest, got, ok", [(1, 1, 1.0, True), (0.5, 1, 0.75, True), (0.75, 0.75, 0.75, True), (0.5, 0.75, 0.625, False), (0, 1, 0.5, False)])
def test_value_and_the_level_that_passes(purpose, rest, got, ok):
    assert interface.value(ratings(purpose, rest)) == got and (got >= score.LIKELY) is ok


def test_nobody_asked_is_an_error_never_a_zero(folder):
    with pytest.raises(interface.NotAsked):
        one("P-001")
    assert not one("A-1")["ok"]


def test_the_one_skeptic_alone_is_a_whole_run(folder):
    keep(folder, "one", [review(1, 0.5)])
    assert one("A-1")["ok"] and one("P-001")["ok"] and one("P-001", "usual_way")["value"] == 0.5


def test_the_one_skeptic_is_not_asked_again_on_the_same_version(folder):
    keep(folder, "one", [review(1, 0)])
    assert keep(folder, "again", [review(1, 1)])["P-001"]["run"] == "one"
    assert keep(folder, "fixed", [review(1, 1)], "v2")["P-001"]["run"] == "fixed"
    assert len((folder / "rounds.jsonl").read_text().splitlines()) == 3


def test_thirty_count_once_and_one_asked_again_never_replaces_a_result(folder):
    keep(folder, "thirty", [review(n, 1 if n <= 27 else 0, stops=n > 27) for n in range(1, 31)])
    assert sum(one(f"P-{n:03d}")["ok"] for n in range(1, 31)) == 27 and one("A-1")["ok"]
    keep(folder, "alone", [review(30, 1)])
    keep(folder, "same-version", [review(n) for n in range(1, 31)])
    assert not one("P-030")["ok"] and one("P-030")["stops"] == 1 and interface.reviews()["P-030"]["run"] == "thirty"
    keep(folder, "next", [review(n) for n in range(1, 31)], "v2")
    assert one("P-030")["ok"] and one("A-1")["ok"]


def test_part_of_the_thirty_and_a_review_with_a_hole_do_not_count(folder):
    holed = review(3)
    del holed["ahohs"]["honest"]
    assert keep(folder, "part", [review(1), review(2)]) == {}
    assert keep(folder, "holed", [holed, {"id": "P-004", "error": "no review"}]) == {}
    assert not one("A-1")["ok"]


def test_a_later_review_counts_only_on_the_version_of_the_thirty(folder):
    keep(folder, "dozen", [review(n) for n in range(31, 43)], "v0")
    keep(folder, "thirty", [review(n) for n in range(1, 31)], "v1")
    with pytest.raises(interface.NotAsked):
        one("P-031")
    keep(folder, "rest", [review(n) for n in range(31, 101)], "v1")
    assert one("P-031")["ok"] and one("P-100")["ok"]


def test_the_sheet_keeps_the_owners_feedback(folder):
    keep(folder, "one", [review(1)])
    sheet = folder / "perspectives.csv"
    lines = sheet.read_text().splitlines()
    lines[1] += "look at this"
    sheet.write_text("\n".join(lines) + "\n")
    keep_reviews.table(interface.reviews())
    assert "look at this" in sheet.read_text()


def test_a_reviewer_is_not_told_what_is_hoped_for(tmp_path):
    (tmp_path / "evaluation" / "would_they_use_it").mkdir(parents=True)
    (tmp_path / "metrics.csv").write_text('metric_id,bar\nmetric-would-they-use-it,"90 of\n100"\nmetric-other,x\n')
    (tmp_path / "page.md").write_text("Would they use it: 90 of 100\nAnother line\n")
    prepare.strip(tmp_path)
    assert not (tmp_path / "evaluation" / "would_they_use_it").exists()
    assert "90 of" not in (tmp_path / "metrics.csv").read_text() + (tmp_path / "page.md").read_text() and "metric-other" in (tmp_path / "metrics.csv").read_text()
    how = (HERE / "how_to_review.md").read_text()
    assert not any(word in how for word in ("0.75 or more", "27", "90 of", "Tier", "tier", " bar "))
