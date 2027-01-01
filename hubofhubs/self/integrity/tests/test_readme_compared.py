"""The README's "in use" line is read by people: it never carries the tracker's raw statistics."""
from types import SimpleNamespace

from hubofhubs.self.integrity import readme_compared

REGISTRY = SimpleNamespace(implementations=[{"implementation_id": "s:cheap", "name": "Cheap One"}])
ROWS = {impl: {"impl": impl, "passed": passed, "cases": "10", "cost_usd": "0.1"} for impl, passed in (("strong@tier=fast", "10"), ("cheap@tier=fast", "8"))}
DETAIL = ("lead 0.928 vs 0.893 not significant at 0.05 (two-sided exact sign test on per-case balanced scores, p=0.359); "
          "cheap@tier=fast cheaper per case. The latest run of each alone: cheap@tier=fast is ahead of strong@tier=fast (p=1)")


def line(status: str, detail: str = DETAIL) -> str:
    return readme_compared.in_use_line(REGISTRY, {"selected": "cheap@tier=fast"}, (status, detail), ROWS)


def test_a_tie_reads_in_plain_words():
    assert line("TIE") == ("**In use: Cheap One.** A rival leads on the runs that decide (0.928 against 0.893), but the gap could be chance "
                           "and this one costs less per case, so it stays until a rival wins clearly.")


def test_no_verdict_prints_the_statistics():
    for status in ("TIE", "WIN", "UNMEASURED", ""):
        for detail in (DETAIL, "cheap@tier=fast is ahead of strong@tier=fast (two-sided exact sign test, p=1)"):
            said = line(status, detail)
            assert "sign test" not in said and "p=" not in said and "@" not in said, said
