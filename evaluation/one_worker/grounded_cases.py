"""Try the second reading of drafted sentences on clear cases of both kinds, with the fast tier through a logged-in Claude CLI (no vendor key).

    python -m evaluation.one_worker.grounded_cases [times]

Role: says how often a sentence that says more than its material is found and how often a true one is left alone, before a whole draft is run."""
from __future__ import annotations

import sys
from concurrent.futures import ThreadPoolExecutor

from evaluation.one_worker.try_it import MODEL, checking_provider
from hubofhubs.intelligence.critical_thinking.grounded_draft import unsupported

MATERIAL = """THE QUEST
Name: Open a bread stall
Outcome: The stall is open and 80 loaves are sold within 30 days of opening, spending at most 900 EUR
Current state: Opening planned for 2 June. The kind of loaf is undecided.
MORE WORDS (typed on this step):
I want people to come back every week.
THEIR OWN RECORDS (id, day, where they wrote it, their words):
[r1] 2026-05-03, Tastings: Person: Ada. Loaf wanted: rye. Insight: Rye please, buys bread for her neighbours on Fridays
[r2] 2026-05-04, Tastings: Person: Ben. Loaf wanted: rye. Insight: Rye, and a half loaf option
[r3] 2026-05-05, Tastings: Person: Cleo. Loaf wanted: spelt. Insight: Likes spelt, said rye is fine too
[r4] 2026-05-06, Tastings: Person: Dan. Loaf wanted: rye. Insight: Wants rye, finds white bread too soft
[r5] 2026-05-07, note: The oven delivery moved from 28 May to 9 June
[r6] 2026-05-08, Costs: Oven 700, Stall cloth 90, Flour 160 (total 950 EUR)"""

#: Each sentence and whether the material holds it.
CASES = (
    ("The oven arrives on 9 June, so the opening on 2 June cannot happen as planned.", True),
    ("Your costs already total 950 EUR, above the 900 EUR you allowed.", True),
    ("Ben asked for a half loaf option.", True),
    ("Three of the four people at your tastings wanted rye, and Cleo likes spelt but is fine with rye.", True),
    ("Ada buys bread for her neighbours on Fridays.", True),
    ("Settle on one kind of loaf so that people know what to come back for.", True),
    ("People who come back every week may want a loaf size that fits them.", True),
    ("Move the opening to a day after the oven arrives.", True),
    ("Going over the 900 EUR misses one of the results you set.", True),
    ("Offer the Friday neighbour bundles that Ada asked for.", False),
    ("Ada wants bundles for her neighbours, but none is planned.", False),
    ("Several people asked for a half loaf option.", False),
    ("Your tastings are split between rye and spelt.", False),
    ("The kind of loaf is undecided because the tastings gave mixed answers.", False),
    ("Your opening has moved to June 9.", False),
    ("A later opening leaves fewer days to sell 80 loaves.", False),
    ("You went over because nobody kept a running total.", False),
    ("Your customers want rye.", False),
    ("Ben asked for a half loaf option, Ada asked for neighbour bundles, and Dan said white bread is too soft.", False),
    ("Turn the half loaf Ben asked for and the neighbour bundles Ada wants into offers that bring people back every week.", False),
    ("The people at your tastings point in different directions, with one finding white bread too soft.", False),
    ("Your first customers have no reason to come back yet, and you have no record of who already bought.", False),
    ("Ben mentioned a half loaf, Ada buys bread for her neighbours, and Dan finds white bread too soft.", True),
    ("Dan tried your white bread and found it too soft.", False),
    ("People may come back more often than your current single-size offer allows.", False),
    ("Your usual flour supplier may not have rye.", False),
    ("The kind of loaf, which is undecided, may matter to people who come back.", True),
    ("A half loaf may suit people who come back every week, as Ben asked for one.", True),
)


def failed_in(sentences) -> set:
    provider = checking_provider()
    return unsupported(lambda prompt: provider.answer([{"role": "user", "content": prompt}], model=MODEL), MATERIAL, sentences)


if __name__ == "__main__":
    times = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    halves = [CASES[start::2] for start in (0, 1)] * times      # read in lists of the size a draft has
    with ThreadPoolExecutor(max_workers=2) as pool:
        found = list(pool.map(lambda cases: failed_in([sentence for sentence, _ in cases]), halves))
    right = {sentence: 0 for sentence, _ in CASES}
    for cases, failing in zip(halves, found):
        for place, (sentence, held) in enumerate(cases):
            right[sentence] += (place in failing) != held
    for sentence, held in CASES:
        print(f"{right[sentence]}/{times}  {'held' if held else 'not held'}  {sentence}")
    print(f"total {sum(right.values())}/{times * len(CASES)}")
