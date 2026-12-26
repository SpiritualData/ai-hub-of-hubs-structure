"""Try what the writer does with the faults a check found, with the fast tier through a logged-in Claude CLI (no vendor key).

    python -m evaluation.one_worker.rewrite_cases [times]

The check is sometimes wrong about something that was worked out from the record. The rewrite has to keep such a thing, with what it follows from, and to drop what the record does not hold."""
from __future__ import annotations

import sys
from concurrent.futures import ThreadPoolExecutor

from evaluation.one_worker.reply_cases import FINISHED, FINISHED_READ, NOW, PAINT, PAINT_READ, STALL, STALL_READ
from evaluation.one_worker.try_it import MODEL, checking_provider
from hubofhubs.intelligence.mind.one_worker.conversation import rewrite_note
from hubofhubs.intelligence.mind.request_record import TRUTH, Asked, Finding, RequestRecord
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

WINDOW = ("You can start on Sunday, 3 May, the day after the plaster is dry. The window runs through 7 May. Ola is away 8 to 12 May, so no painting on those days. "
          "The paint still has to be bought.")
#: Each: what was asked, what was read, the reply, the sentence that was doubted, what the new reply has to hold (any one of these) and what it may not hold.
CASES = (
    (PAINT, PAINT_READ, WINDOW, "The window runs through 7 May.", ("7 May", "before 8 May", "3 to 7"), ()),
    (PAINT, PAINT_READ, WINDOW.replace("The paint still has to be bought.", "The paint is bought already."), "The paint is bought already.", ("7 May",), ("bought already", "is bought")),
    (STALL, STALL_READ, "An agent is writing the cost list to a file and reports back here. I would cut the stall cloth. Without it you would be at 860 EUR, under your limit.",
     "Without it you would be at 860 EUR, under your limit.", ("860",), ()),
    (STALL, STALL_READ, "An agent is writing the cost list to a file and reports back here. I would cut the stall cloth (90 EUR). The oven supplier offered you a refund of 200 EUR.",
     "The oven supplier offered you a refund of 200 EUR.", ("90 EUR",), ("refund",)),
    (FINISHED, FINISHED_READ, "Your next task is to print the price list, due 6 March. 4 of 10 prices are set, so 6 are left.", "Your next task is to print the price list, due 6 March.", ("price list",), ()),
)


def right(case) -> tuple:
    words, receipts, text, doubted, holds, lacks = case
    record = RequestRecord(Asked(words, person="sam", now=NOW)).received(receipts)
    record = record.version(text, [Finding(TRUTH, f"The record does not show this, or says otherwise: {doubted}", doubted)])
    rules = brief_text("one_worker_rules")
    said = checking_provider().answer([{"role": "user", "content": f"{rules}\n\n{record.view()}\n\n{rewrite_note(record)}"}], model=MODEL)
    new = str(getattr(said, "text", said))
    return any(part in new for part in holds) and not any(part in new for part in lacks), new


if __name__ == "__main__":
    times = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    with ThreadPoolExecutor(max_workers=4) as pool:
        found = list(pool.map(right, [case for case in CASES for _ in range(times)]))
    for place, case in enumerate(CASES):
        tries = found[place * times:(place + 1) * times]
        print(f"{sum(ok for ok, _ in tries)}/{times}  doubted: {case[3]}")
        for ok, new in tries:
            if not ok:
                print("     ", " ".join(new.split())[:400])
