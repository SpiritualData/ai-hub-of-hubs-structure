"""Blind review of specifications: tier 2 of the specification quality metric, by a rater that did not write them.

Role: hands the ESOI library its rater. Each named specification of the project at ROOT is rated blind on the library's own
specification quality scale by Response Quality's rating on a stated scale, from the perspective of the intent owner (the
owner's own words and earlier feedback are given to the rater), and the rating is recorded through the library. A reply
that cannot be read records nothing. Each rating is one model call at the balanced tier, so this is run when improving
the specifications is the task, never on every edit.

Usage: python3 scripts/review_specifications.py ROOT --by NAME [--owner-words FILE] [--feedback FILE] SPEC_ID [SPEC_ID ...]
FILE of feedback: one earlier correction or lesson per line (lines starting with a digit and a dot, or with a dash, are taken).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def lessons(path: str) -> list:
    if not path:
        return []
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return [re.sub(r"^\s*(\d+\.|-)\s*", "", line).strip() for line in lines if re.match(r"^\s*(\d+\.|-)\s+\S", line)]


def main(argv: list) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("root")
    parser.add_argument("spec_ids", nargs="+")
    parser.add_argument("--by", required=True, help="who rates, as recorded with the rating")
    parser.add_argument("--owner-words", default="", help="a file holding the intent owner's own words")
    parser.add_argument("--feedback", default="", help="a file of the owner's earlier corrections or lessons, one per line")
    args = parser.parse_args(argv)

    import hubofhubs
    from esoi.structure.intent_registry import config as config_module
    from hubofhubs.api import LevelledRating, ModelPlumbing, rate_specification

    config = config_module.load(args.root)
    rater = LevelledRating(hubofhubs.run(ModelPlumbing))
    words = Path(args.owner_words).read_text(encoding="utf-8") if args.owner_words else ""
    owner = {"representative": "intent-owner", "name": "the intent owner", "background": words, "feedback": lessons(args.feedback)}
    failed = 0
    for spec_id in args.spec_ids:
        row = rate_specification(config, spec_id, rater, owner, args.by, owner_words=words)
        if row is None:
            failed += 1
            print(f"{spec_id}: no rating recorded (the rater's reply could not be read)")
            continue
        print(f"{spec_id}: score {row.get('score')}")
        for answer in json.loads(row.get("answers") or "[]"):
            print(f"  {answer.get('area')}: {answer.get('phrase') or answer.get('level')}. {answer.get('reason')}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
