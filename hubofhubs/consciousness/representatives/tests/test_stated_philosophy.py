"""A representative that asks to be judged by a stated philosophy carries the framework ESOI's Interpret philosophy makes from it; one that does not carries none and nothing is interpreted."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from esoi.standards.interpret_philosophy.interface import AuthorLayer, JudgedMerge  # noqa: E402

from hubofhubs.consciousness.representatives.representatives import DeclaredAuthority  # noqa: E402

STATED = {"philosophy": {"name": "plain dealing"}, "assumptions": [{"id": "a1", "kind": "value", "text": "A reply is good when it is true and short."}]}


def test_interpret_philosophy_is_called_only_when_a_stated_philosophy_is_asked_for(monkeypatch):
    calls = []
    for arm in (AuthorLayer, JudgedMerge):
        real = arm.interpret
        monkeypatch.setattr(arm, "interpret", lambda self, *args, real=real: calls.append(args) or real(self, *args))
    both = DeclaredAuthority({"p1": {"judged_by": STATED}, "p2": {}})
    assert "framework" not in both.represent("p2", "p2") and not calls
    framework = both.represent("p1", "p1")["framework"]
    assert len(calls) == 1
    assert framework["philosophy"] == STATED["philosophy"] and framework["assumptions"] == STATED["assumptions"]       # the stated ones, none of the author's
