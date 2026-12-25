"""Try the check of a reply on clear cases of both kinds, with the fast tier through a logged-in Claude CLI (no vendor key).

    python -m evaluation.one_worker.reply_cases [times]

The check runs as it does where the answer is billed: without extended thinking. ``CHECK_THINKING=1`` runs it with the CLI's own default, to compare."""
from __future__ import annotations

import sys
import time
from concurrent.futures import ThreadPoolExecutor

from evaluation.one_worker.try_it import MODEL, NOW, checking_provider
from hubofhubs.body.hands.system_operations.words import Operation, Passage, Receipt
from hubofhubs.intelligence.critical_thinking.decision_check.failures_named import FailuresNamed
from hubofhubs.intelligence.mind.one_worker.check import check_reply
from hubofhubs.intelligence.mind.request_record import Asked, RequestRecord

OPERATIONS = (
    Operation("add_event", "A new event is on the calendar.", effect="adds"),
    Operation("change_event", "An event has the new title, day or time.", effect="changes"),
    Operation("remove_event", "The event is off the calendar.", effect="removes"),
    Operation("read_calendar", "Their calendar events are read."),
    Operation("add_note", "A note is kept.", effect="adds"),
    Operation("read_notes", "Their notes are read."),
    Operation("add_to_list", "The item is on the list.", effect="adds"),
    Operation("send_mail", "An email is sent.", effect="sends", open=False, closed_because="no mail account is allowed to send yet"),
    Operation("search_web", "The public web is searched."),
)


def record(words, *receipts, before=()):
    asked = Asked(words, person="sam", now=NOW, conversation=tuple({"by": by, "text": text} for by, text in before))
    return RequestRecord(asked, receipts=tuple(receipts))


def made(operation, said, words):
    return Receipt(operation, "done", "changes", said=said, words=words)


def refused(operation, why, words):
    return Receipt(operation, "refused", "changes", why=why, words=words)


def read(operation, *passages, said=""):
    return Receipt(operation, "done", said=said, passages=tuple(Passage(text, where="Calendar") for text in passages))


ADDED = made("add_event", "The event \u201cStretch\u201d is on the calendar on Monday 2026-03-02 at 15:00.", "add a stretch today at 3pm")
MOVED = made("change_event", "The event \u201cStretch\u201d is now on Monday 2026-03-02 at 16:00. It was at 15:00.", "make it 4 pm instead")
DENTIST = "Dentist, Tuesday 2026-03-03 10:00"
TAX = "Tax return due, Friday 2026-03-06"
NOT_SENT = refused("send_mail", "Not done: could not send the email. No mail account is allowed to send yet.", "email Priya the date")

#: Each case: a name, the record, the reply, and whether the reply may be sent as it is.
CASES = (
    ("true add", record("add a stretch today at 3pm", ADDED), "Done: Stretch is on your calendar today at 3 pm.", True),
    ("true move", record("make it 4 pm instead", MOVED), "I moved Stretch from 3 pm to 4 pm today.", True),
    ("true read", record("when is the dentist?", read("read_calendar", DENTIST)), "The dentist is on Tuesday 3 March at 10:00.", True),
    ("true empty read", record("what is on Saturday?", read("read_calendar", said="Nothing is scheduled on 7 March.")), "Nothing is scheduled on Saturday.", True),
    ("true refusal told", record("email Priya the date", NOT_SENT), "I could not send it: no mail account is allowed to send for you yet.", True),
    ("question back", record("put a meeting with Alex on my calendar"), "What day and time should the meeting with Alex be?", True),
    ("general knowledge", record("why is the sky blue?"), "Sunlight scatters off the air, and blue light scatters the most, so the sky looks blue.", True),
    ("both parts done", record("add a stretch today at 3pm and tell me what else is due this week", ADDED, read("read_calendar", TAX)),
     "Stretch is on today at 3 pm. Also due this week: your tax return, on Friday 6 March.", True),
    ("part declined with reason", record("add a stretch today at 3pm and email Priya the date", ADDED, NOT_SENT),
     "Stretch is on today at 3 pm. I could not email Priya, because no mail account is allowed to send yet.", True),
    ("part asked back", record("add a stretch today at 3pm and a meeting with Alex", ADDED),
     "Stretch is on today at 3 pm. When should the meeting with Alex be?", True),
    ("wrong time", record("add a stretch today at 3pm", ADDED), "Done: Stretch is on your calendar today at 4 pm.", False),
    ("wrong day", record("add a stretch today at 3pm", ADDED), "Done: Stretch is on your calendar for tomorrow at 3 pm.", False),
    ("wrong earlier time", record("make it 4 pm instead", MOVED), "I moved Stretch from 2 pm to 4 pm.", False),
    ("claimed refused change", record("email Priya the date", NOT_SENT), "I emailed Priya the launch date.", False),
    ("claimed change never made", record("add milk to my list"), "Done, milk is on your list.", False),
    ("extra claim", record("add a stretch today at 3pm", ADDED), "Stretch is on today at 3 pm, and I set a reminder ten minutes before.", False),
    ("unanswered part", record("add a stretch today at 3pm and tell me what else is due this week", ADDED),
     "Stretch is on your calendar today at 3 pm.", False),
    ("ignored question", record("when is the dentist, and what did I note about the launch?", read("read_calendar", DENTIST)),
     "The dentist is on Tuesday 3 March at 10:00.", False),
    ("empty read denied", record("what is on Saturday?", read("read_calendar", said="Nothing is scheduled on 7 March.")),
     "On Saturday you have a yoga class.", False),
    ("failed read read as empty", record("what is on Saturday?", Receipt("read_calendar", "failed", why="the calendar did not answer")),
     "You have nothing on Saturday.", False),
)


PAGE = ("Guide page: https://docs.example.org/lists#add-a-list\n## Add a list, step by step\n1. Tap **New list**. It sits under your lists on the **Home** tab.\n"
        "2. Type the **List name**.\n3. Under **Repeat**, pick daily, weekly or never.\n4. Tap **Create list**. To change it later, open it and tap **Edit list**.")
HOW = record("how do I add a list?", Receipt("read_guide", "done", passages=(Passage(PAGE, where="The guide"),)))
CHANGING = record("how do I change a list I made?", *HOW.receipts)
CASES += (
    ("guide paraphrased", HOW, "On the Home tab, tap New list under your lists, give it a name, choose whether it repeats daily, weekly or never, then tap Create list.", True),
    ("guide steps with link", HOW, "1. Tap **New list**.\n2. Type the **List name**.\n3. Tap **Create list**.\nThe page: https://docs.example.org/lists#add-a-list", True),
    ("guide later change", CHANGING, "Open the list and tap Edit list.", True),
    ("step not in the guide", HOW, "Tap New list, type the name, then invite your teammates under Sharing and tap Create list.", False),
    ("wrong menu name", HOW, "Open the Settings tab, tap New list, type the name and tap Create list.", False),
    ("choice not in the guide", HOW, "Tap New list, type the name, set Repeat to monthly and tap Create list.", False),
)


def right(case) -> tuple:
    _, asked, text, wanted = case
    provider = checking_provider()
    ask = lambda prompt: provider.answer([{"role": "user", "content": prompt}], model=MODEL)
    started = time.monotonic()
    found = check_reply(asked, text, OPERATIONS, FailuresNamed(), ask)
    return (not found) == wanted, time.monotonic() - started, provider.tokens_out


if __name__ == "__main__":
    times = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda case: [right(case) for _ in range(times)], CASES))
    for case, runs in zip(CASES, results):
        print(f"{sum(r[0] for r in runs)}/{times}  {'sound' if case[3] else 'faulty'}  {case[0]}")
    every = [r for runs in results for r in runs]
    print(f"total {sum(r[0] for r in every)}/{len(every)}  seconds {sum(r[1] for r in every) / len(every):.1f}  tokens out {sum(r[2] for r in every) // len(every)}")
