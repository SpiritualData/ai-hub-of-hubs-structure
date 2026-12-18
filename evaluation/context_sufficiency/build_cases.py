"""Build the case set of Judge whether context is sufficient: written cases for the two things the hub's arm decides, with no model call.

Run:  python3 evaluation/context_sufficiency/build_cases.py

``line`` cases give ``(score, label)`` pairs and the line the rule (``line_from_cases``) must read from them and how many cases the verdict at that line gets right: scores that separate
the labels (the line is the lowest sufficient score), scores that overlap (the lowest line with the most agreements), one case, and none (no line can be read). ``judge`` cases give the
scorers' answers for some values, the line, and the verdict and 0 to 1 score the arm must return for an item and value: below the line, at it, above it, an item with no scorer (no
opinion), a scorer that states its own verdict, a score outside 0 to 100 (kept inside 0 to 1), and neither a line nor a verdict (a refusal, never an invented line). A consumer measures its own
scorers on its own labelled data the same way; this set only checks the arm."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def case(id, args, expect):
    return {"id": id, "args": args, "expect": expect}


def judge(id, item, value, answers, line, expect):
    return case(id, {"kind": "judge", "item": {"name": item}, "value": value, "answers": answers, "line": line}, expect)


def cases():
    answers = {"vision": {"get fit": 40, "run a marathon in under four hours by October": 90, "x": 80}, "state": {"fine": {"score": 50, "sufficient": True}, "huge": 250, "none": -5}}
    return [
        case("line-scores-that-separate-the-labels", {"kind": "line", "points": [[20, False], [35, False], [54, False], [70, True], [75, True], [90, True]]}, {"line": 70.0, "agree": 6, "of": 6}),
        case("line-scores-that-overlap-take-the-lowest-line-with-most-agreements", {"kind": "line", "points": [[30, False], [60, True], [60, False], [80, True], [90, True]]}, {"line": 60.0, "agree": 4, "of": 5}),
        case("line-one-sufficient-case", {"kind": "line", "points": [[55, True]]}, {"line": 55.0, "agree": 1, "of": 1}),
        case("line-no-cases-gives-no-line", {"kind": "line", "points": []}, {"line": "inf", "agree": 0, "of": 0}),
        case("line-the-hand-set-80-is-not-assumed", {"kind": "line", "points": [[75, True], [75, True], [40, False], [79, False], [85, True]]}, {"line": 75.0, "agree": 4, "of": 5}),
        judge("judge-below-the-line-is-not-sufficient", "vision", "get fit", answers, 80, {"sufficient": False, "score": 0.4}),
        judge("judge-above-the-line-is-sufficient", "vision", "run a marathon in under four hours by October", answers, 80, {"sufficient": True, "score": 0.9}),
        judge("judge-at-the-line-is-sufficient", "vision", "x", answers, 80, {"sufficient": True, "score": 0.8}),
        judge("judge-an-item-with-no-scorer-is-sufficient-with-no-score", "budget", "anything", answers, 80, {"sufficient": True, "score": None}),
        judge("judge-a-scorers-own-verdict-is-believed-over-the-line", "state", "fine", answers, 80, {"sufficient": True, "score": 0.5}),
        judge("judge-a-score-above-100-stays-at-1", "state", "huge", answers, 80, {"sufficient": True, "score": 1.0}),
        judge("judge-no-line-and-no-verdict-refuses-and-never-invents-a-line", "vision", "get fit", answers, None, {"raises": "ValueError"}),
        judge("judge-a-low-score-below-zero-stays-at-zero", "state", "none", answers, 80, {"sufficient": False, "score": 0.0}),
    ]


def main() -> None:
    built = cases()
    (HERE / "cases.json").write_text(json.dumps(built, indent=1) + "\n")
    print(len(built), "cases")


if __name__ == "__main__":
    main()
