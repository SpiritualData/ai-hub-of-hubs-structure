"""Per-source conformance of the connected-source readers (``evaluation/read_connected_sources``): the same 21 questions, corpus, gather
policy and scorer drive each live reader ALONE over its own fake edge (no model, no network). Each source passes or fails the same bar,
and what a keyword gather cannot do is pinned as an expected failure. The sources are complementary, so no ranking is made."""
import importlib
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "evaluation"))

# impl -> cases that fail BY DESIGN (a keyword gather cannot bridge a paraphrase; a page index sees titles and properties, not bodies)
GAPS = {
    "mcp_server": {"RET-019", "RET-020"},
    "notion_pages": {"RET-004", "RET-010", "RET-019", "RET-020", "RET-021"},
    "drive_files": {"RET-019", "RET-020"},
    "chat_threads": {"RET-019", "RET-020"},
    "remote_files": {"RET-019", "RET-020"},
}


def run(impl):
    score = importlib.import_module("read_connected_sources.score")
    retrieve = importlib.import_module(f"read_connected_sources.impls.{impl}").build(None)
    cases = json.loads((ROOT / "evaluation" / "read_connected_sources" / "cases.json").read_text())
    return {c["id"]: score.score_case(retrieve, c) for c in cases}


@pytest.mark.parametrize("impl,gaps", sorted(GAPS.items()))
def test_each_live_reader_gathers_the_labelled_documents(impl, gaps):
    rows = run(impl)
    assert {i for i, r in rows.items() if not r["ok"]} == gaps


def test_the_sources_are_an_invariant_not_a_ranking():
    assert (ROOT / "evaluation" / "read_connected_sources" / "invariant.txt").read_text().strip()


def test_a_changed_fixture_fails_loudly():
    score = importlib.import_module("read_connected_sources.score")
    case = dict(json.loads((ROOT / "evaluation" / "read_connected_sources" / "cases.json").read_text())[0], corpus_sha="00000000")
    with pytest.raises(RuntimeError, match="corpus.json changed"):
        score.score_case(lambda q, c: {"ids": []}, case)
