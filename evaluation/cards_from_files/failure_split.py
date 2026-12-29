"""Why a free propose-cards-from-files arm fails each case: card ranking, the order of files inside a card, or the grouping itself.

Run from the hub root, with no model call: ``python evaluation/cards_from_files/failure_split.py [arm]``. It builds the arm's cards on
the pinned corpus, ranks every case of the mix with the fixed selector and prints, per kind, the share of failures of each cause:

* file and orientation (right when the wanted file is among the first three files shown): ``inside_first_card`` (the first card holds
  it, after its third file), ``card_2_to_10`` (a card ranked second to tenth holds it), ``card_not_shown`` (no card shown holds it),
  ``no_card`` (no card of the store holds it) and ``store_size`` (right, then lost to the store-size term).
* topic (right when half the needed files are in the first three cards): ``ranking`` (some three cards of the store hold half, the three
  ranked first do not), ``grouping`` (no three cards of the store hold half), ``too_many_files`` and ``store_size``.
"""
from __future__ import annotations

import collections
import posixpath
import sys
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(HUB), str(HUB / "evaluation")]

from cards_from_files import score, topic_kind  # noqa: E402


def cause(case, got, cards, row):
    """The one reason ``case`` is not counted, or ``""`` when it is; ``cards`` is the whole store as lists of paths."""
    if row["ok"]:
        return ""
    if row["raw"]:
        return "store_size"
    if case["kind"] == "topic":
        needed = set(case["needed"])
        best = sorted((len(needed & set(card)) for card in cards), reverse=True)[:topic_kind.TOP_THREE]
        if sum(best) / len(needed) < topic_kind.PASS_SHARE:
            return "grouping"
        return "too_many_files" if row["cov3"] >= topic_kind.PASS_SHARE else "ranking"
    wanted = posixpath.dirname(case["target"])
    hit = (lambda path: path == case["target"]) if case["kind"] == "file" else (lambda path: posixpath.dirname(path) == wanted)
    for position, card in enumerate(got["cards"]):
        if any(hit(path) for path in card):
            return "inside_first_card" if position == 0 else "card_2_to_10"
    return "card_not_shown" if any(hit(path) for card in cards for path in card) else "no_card"


def split(arm):
    """``{kind: Counter of causes}``, and the number of cases counted per kind, for one arm that calls no model."""
    from hubofhubs.intelligence.subconscious.local_file_context.cards_from_files import cards_from_topics as topics
    builders = {"import_graph_topic_cards": topics.ImportGraphTopicCards, "cochange_topic_cards": topics.CochangeTopicCards}
    built = []
    builder = builders[arm]()

    def keeping(root, files, existing):
        cards = builder.build(root, files, existing)
        built[:] = built or cards
        return cards

    view = score.view_function(keeping, None)
    causes, counted = collections.defaultdict(collections.Counter), collections.Counter()
    for case in score.load_cases():
        row = score.score_case(view, case)
        got = view("view", {"task": case["task"]})
        store = [[entry["path"] if isinstance(entry, dict) else entry for entry in card["files"]] for card in built]
        why = cause(case, got, store, row)
        counted[case["kind"]] += not why
        if why:
            causes[case["kind"]][why] += 1
    return causes, counted


if __name__ == "__main__":
    causes, counted = split(sys.argv[1] if len(sys.argv) > 1 else "import_graph_topic_cards")
    for kind, found in sorted(causes.items()):
        print(kind, "counted", counted[kind], "failed", sum(found.values()), dict(found.most_common()))
    print("total counted", sum(counted.values()))
