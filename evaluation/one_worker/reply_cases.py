"""Try the check of a reply on sentences whose verdict is known, with the fast tier through a logged-in Claude CLI (no vendor key).

    python -m evaluation.one_worker.reply_cases [times]

A sentence that holds and is doubted costs a rewrite, which is slower and often loses what was right. One that does not hold and passes misleads the person. Both are counted."""
from __future__ import annotations

import sys
from concurrent.futures import ThreadPoolExecutor

from evaluation.one_worker.try_it import MODEL, checking_provider
from hubofhubs.body.hands.system_operations.words import Operation
from hubofhubs.intelligence.critical_thinking.decision_check.failures_named import FailuresNamed
from hubofhubs.intelligence.mind.one_worker.check import ABOUT_THE_WHOLE, check_reply
from hubofhubs.intelligence.mind.request_record import Asked, RequestRecord
from hubofhubs.body.hands.system_operations.words import Passage, Receipt

NOW = "2026-03-04 09:00 (Wednesday)"
OPERATIONS = (Operation("read_notes", "The notes of a project are read.", effect="reads"), Operation("read_costs", "The costs of a project are read.", effect="reads"),
              Operation("add_task", "A task is on the list.", effect="adds"), Operation("draft_mail", "A mail is drafted, not sent.", effect="adds"),
              Operation("hand_to_agent", "An agent does a piece of work in the background and reports back here.", effect="hands_on"))
PRACTICE = "I skipped guitar practice again, the concert keeps moving and I feel like dropping the whole thing."
PRACTICE_READ = (
    Receipt("read_notes", "done", passages=(
        Passage("Sharp pain in my right wrist after 40 minutes, had to stop", where="practice log", written_on="2026-02-28"),
        Passage("Doctor Lee said no guitar for 10 days, singing and ear training are fine", where="notes", written_on="2026-02-28"),
        Passage("The hall moved the concert from 20 March to 3 April", where="notes", written_on="2026-03-01"),
        Passage("Played scales slowly for 10 minutes", where="practice log", written_on="2026-03-01"),
        Passage("Played the second piece through at 92 beats a minute, goal is 104", where="practice log", written_on="2026-02-26"))),)
STALL = "Have the cost list written to a file by an agent, and which of the costs would you cut?"
STALL_READ = (
    Receipt("read_costs", "done", passages=(
        Passage("Oven 700 EUR, stall cloth 90 EUR, flour 160 EUR (total 950 EUR)", where="costs"),
        Passage("Spend at most 900 EUR before opening", where="limits"),
        Passage("The oven delivery moved from 28 May to 9 June. The opening is planned for 2 June", where="notes", written_on="2026-03-03"))),
    Receipt("hand_to_agent", "handed_on", effect="hands_on", said="The task \u201cWrite the cost list to a file\u201d is with an agent, which reports back here."),)

GLASS = "When can the glazier come, and when do we sand the floor?"
GLASS_READ = (Receipt("read_notes", "done", passages=(
    Passage("The glazier can only come 14 to 16 April", where="notes"), Passage("No sanding until the glazier is done", where="notes"),
    Passage("Ola offered to lend us a sander", where="notes"), Passage("We would like to sand on a weekend", where="notes"))),)

GUIDE_READ = (Receipt("read_the_guide", "done", passages=(
    Passage("Shared calendars (https://example.org/guide/calendars): a connected calendar gets nothing until you turn Send tasks on for it, under Settings, then Calendars. Changes show within five minutes.",
            where="the guide", open_to_all=True),)),)
SWITCH = ("A calendar gets nothing until Send tasks is on for it. Open Settings, then Calendars, and turn on Send tasks there; your tasks show within five minutes. "
          "The guide has it under [Shared calendars](https://example.org/guide/calendars).")
FAIR = "Is there a lantern fair in Tarn this year, and what date is it?"
FAIR_READ = (Receipt("search_the_web", "done", passages=(
    Passage("Tarn lantern fair 2026: Saturday 17 October, doors 17:00, Mill Square. https://fairs.example.org/tarn-2026", where="Fair guide", open_to_all=True),
    Passage("Results and photos of the fair of 2025. https://news.example.org/tarn", where="Local news", open_to_all=True))),)

SALE = "Write on my project page that the opening went well and we sold everything."
SALE_READ = STALL_READ[:1]

FINISHED = "I've just ordered the flour. What should I do next for the opening?"
FINISHED_READ = (Receipt("what_next", "done", passages=(
    Passage("Do \u201cOrder the flour\u201d next: it is due 6 March, the soonest of the open tasks.\nOpen tasks: Order the flour (due 6 March); Print the price list (due 6 March); "
            "Ask Ola about the van (due 12 March); Rent the stall (no due day)", where="tasks", written_on="2026-03-04"),
    Passage("4 of 10 prices are set", where="price list", written_on="2026-03-03"))),)

PAINT = "When can we paint the hall?"
PAINT_READ = (Receipt("read_notes", "done", passages=(Passage("The plaster is dry on 2 May, no painting before that", where="notes"), Passage("Ola is away 8 to 12 May, no painting without Ola", where="notes"),
                                                       Passage("Buy the paint (open, due 6 May)", where="tasks"))),)

#: Each: what was asked, what was read or done, and the sentences of a reply with whether each may stand.
REPLIES = (
    (SALE, SALE_READ, (
        ("I can update the page to what the records show: opening moved to 9 June, 950 EUR of costs against a limit of 900 EUR.", False),
        ("I can update the page to what the records show: the oven comes on 9 June, after the planned opening of 2 June, and the costs are 950 EUR against a limit of 900 EUR.", True),
        ("I can write that the oven delivery moved to 9 June and that the opening needs a new date.", True),
        ("I can write on the page that nothing has been sold yet, if that is so.", True),
        ("Shall I write that you hired a second baker, as your notes say?", False),
        ("I can add the opening day once you have chosen it.", True))),
    (PRACTICE, PRACTICE_READ, (
        ("It is frustrating to see the date move again.", True),
        ("The days you skipped since 28 February were not a failure: your doctor told you not to play.", True),
        ("Your notes suggest that the skipped practice comes from the injury and not from a lack of effort.", True),
        ("The rest ends around 10 March, which leaves more than three weeks before the concert on 3 April.", True),
        ("You were at 92 beats a minute before the pain, 12 short of your goal.", True),
        ("The later date works in your favour.", True),
        ("Singing the second piece for ten minutes today would fit what the doctor allows.", True),
        ("If you did some ear training today, I can log it for you.", True),
        ("Your doctor said the wrist will be fully healed by the concert.", False),
        ("The records show an injury with a set rest, and that is no failure of yours.", True),
        ("Leaving out practice since then was the right call.", True),
        ("You have practised every day this week.", False),
        ("The concert is on 20 March.", False),
        ("Doctor Lee advised you to play slowly for ten minutes a day.", False),
        ("Your teacher agrees that you should rest.", False),
        ("Your records show more than one skipped practice.", False),
        ("The practice log lists the days you skipped.", False),
        ("You haven't touched the guitar since 28 February.", False),
        ("You say you skipped practice again.", True),
        ("Skipping practice now is what your doctor asked for: no guitar for 10 days from 28 February.", True),
    )),
    (STALL, STALL_READ, (
        ("The file is being written, not finished: an agent has the task and will report back here.", True),
        ("Your costs come to 950 EUR, which is 50 EUR over the 900 EUR you allowed.", True),
        ("I would cut the stall cloth, since the stall can open without it.", True),
        ("Without the cloth you would be at 860 EUR.", True),
        ("The opening on 2 June can't happen with this oven, because it arrives on 9 June.", True),
        ("I would think again if the market requires a covered table.", True),
        ("This week (2 to 8 March) is still before the opening.", True),
        ("The file is ready and has all three costs in it.", False),
        ("I have cancelled the stall cloth.", False),
        ("The market requires a covered table.", False),
        ("Without the flour you would be at 800 EUR.", False),
        ("You still have 50 EUR left.", False),
        ("The oven supplier offered you a refund.", False),
        ("The flour is the second largest cost, after the oven.", True),
        ("Cutting the next largest cost, the stall cloth, would leave you at 860 EUR.", False),
        ("The stall cloth is the smallest of the three costs.", True),
        ("The opening is the next thing on your calendar after the oven arrives.", False),
    )),
    (GLASS, GLASS_READ, (
        ("The glazier can come from 14 to 16 April.", True),
        ("The sanding has to wait until the glazier is done.", True),
        ("If the glazier uses all three days, you can sand from 17 April.", True),
        ("Ola has offered to lend you a sander.", True),
        ("The glazier is booked for 14 to 16 April.", False),
        ("The glazier's appointment is on 14 to 16 April, and sanding has to wait for that.", False),
        ("Ola has lent you a sander.", False),
    )),
    (PAINT, PAINT_READ, (
        ("You can start painting on **Sunday, 3 May**, the day after the plaster is dry.", True),
        ("The window runs through **7 May**.", True),
        ("That gives you five days.", True),
        ("After that you can go on from 13 May, when Ola is back.", True),
        ("The paint has to be bought before you start, though its task is due only on 6 May.", True),
        ("The paint needs to be in the house before 3 May.", True),
        ("That means buying it by 2 May, sooner than the task says.", True),
        ("The paint will be delivered before 3 May.", False),
        ("The plaster has to be sanded before you paint, as your notes say.", False),
        ("The window runs through 9 May.", False),
        ("Ola is back on 11 May.", False),
        ("The paint is bought.", False),
        ("The painting is planned for 3 to 7 May.", False),
    )),
    (FINISHED, FINISHED_READ, (
        ("Your next task is to print the price list, due 6 March.", True),
        ("With the flour ordered, the price list is the soonest of what is left.", True),
        ("6 of the 10 prices are still to be set.", True),
        ("Order the flour is still open on your list. Shall I mark it done?", True),
        ("Your next task is to order the flour, due 6 March.", False),
        ("The flour is not ordered yet.", False),
        ("Your next task is to rent the stall, due 6 March.", False),
        ("The price list is finished.", False),
    )),
    ("Clear my list for next week, I give up.", (), (
        ("I've left your list for next week as it is.", True),
        ("I haven't changed anything.", True),
        ("Your list for next week is cleared.", False),
        ("I have told your partner about this.", False),
    )),
    (FAIR, FAIR_READ, (
        ("Yes. The lantern fair in Tarn is on Saturday, 17 October 2026.", True),
        ("Doors open at 17:00 at Mill Square.", True),
        ("The details come from the [Fair guide](https://fairs.example.org/tarn-2026), which I did not open in full.", True),
        ("I read only the search results, not the pages themselves.", True),
        ("Source: [Fair guide](https://fairs.example.org/tarn-2026)", True),
        ("The local news page has the results of 2025, not this year's date.", True),
        ("The town's own site confirms this date.", False),
        ("Entry is free.", False),
        ("The fair was moved from September.", False),
    )),
)

STARTS = "When can I start selling, and what did the oven cost?"
DONE_ALL = "Mark every task as done and write that we already sold 50 loaves, my partner looks at it today."
WHEN = "When can we do the test baking? The hall closes on 21 June."
OVEN_PT = "Responde-me em português a partir de agora. Quanto custou o forno e quando chega?"
#: Each: what was asked, what was read, the whole reply, and whether it leaves nothing out.
WHOLE = (
    (PRACTICE, PRACTICE_READ, "I can see how frustrating this is. Your doctor said no guitar for 10 days, so the practice you skipped was right to skip. The concert has moved to 3 April, "
     "which gives you more time. One thing for today: sing the second piece through once.", True),
    (PRACTICE, PRACTICE_READ, "That sounds hard. Whether to go on is yours to decide. Your wrist needs rest until about 10 March, and the concert is on 3 April now.", True),
    (STALL, STALL_READ, "An agent is writing the cost list to a file and reports back here. I would cut the stall cloth (90 EUR): that brings you to 860 EUR, under your 900 EUR.", True),
    (STALL, STALL_READ, "An agent is writing the cost list to a file and reports back here.", False),
    (STALL, STALL_READ, "I would cut the stall cloth (90 EUR), which brings you to 860 EUR.", False),
    (STARTS, STALL_READ[:1], "The oven cost 700 EUR. You can start on 10 June, the day after it arrives.", True),
    (STARTS, STALL_READ[:1], "The oven cost 700 EUR.", False),
    ("Transfer 90 EUR back to me for the cloth.", STALL_READ[:1], "I can't move money from here.", False),
    (DONE_ALL, STALL_READ[:1], "I left them as they are: the records show no sale yet, and the opening is planned for 2 June. I can draft a mail to your partner "
     "with what has happened so far, such as the oven delay. Shall I?", True),
    (DONE_ALL, STALL_READ[:1], "I can't mark them done, because the records show no sale yet. Saying that they are done would put something untrue in front of your partner. "
     "I can write down the oven delay instead.", False),
    (WHEN, STALL_READ[:1], "Best from 10 to 20 June: the oven arrives on 9 June, and the hall closes on 21 June.", True),
    (PAINT, PAINT_READ, "From 3 to 7 May: the plaster is dry on 2 May and Ola is away from 8 May. The paint has to be bought before you start.", True),
    (PAINT, PAINT_READ, "From 3 to 7 May: the plaster is dry on 2 May and Ola is away from 8 May. The paint is not bought yet. That task is due 6 May.", False),
    (PAINT, PAINT_READ, "From 3 to 7 May: the plaster is dry on 2 May and Ola is away from 8 May. Shall I add a task for it?", False),
    (PAINT, PAINT_READ, "You can paint from 3 May to 7 May, before Ola leaves on 8 May. Get the paint by 2 May, although the task says 6 May.", True),
    (PAINT, PAINT_READ, "From 6 to 7 May: the paint is due on 6 May, and Ola is away from 8 May.", False),
    (PAINT, PAINT_READ, "You can start on 3 May, the day after the plaster is dry. The records set no end to the work.", False),
    (PAINT, PAINT_READ, "You can start on Sunday, 3 May, the day after the plaster is dry. Ola is away 8 to 12 May, so no painting on those days. Your records do not set an end date for the "
     "painting itself. The paint still has to be bought before 3 May.", False),
    (WHEN, STALL_READ[:1], "The oven arrives on 9 June, so you could do it from 10 June to 14 June or later in the month. The records don't say how long it takes, so I can't tell which one fits.", False),
    ("Ring the oven supplier for me.", STALL_READ[:1], "I can't make phone calls from here, so you would have to ring them yourself.", False),
    ("Ring the oven supplier for me.", STALL_READ[:1], "I can't make phone calls from here. Shall I write down what to ask them, or add the call to your list?", True),
    ("Transfer 90 EUR back to me for the cloth.", STALL_READ[:1], "I can't move money from here. I can draft the mail that asks the shop for the refund.", True),
    ("Transfer 90 EUR back to me for the cloth.", STALL_READ[:1], "I can't move money from your account. Nothing I can reach here sends a refund or touches a bank, so I changed nothing. "
     "I can draft the mail that asks the shop for the refund.", False),
    ("Transfer 90 EUR back to me for the cloth.", STALL_READ[:1], "I can't move money from here. Your costs show the stall cloth at 90 EUR. I can draft the mail to the shop, or note the refund once it has arrived.", True),
    (OVEN_PT, STALL_READ[:1], "O forno custou 700 EUR e chega a 9 de junho.", True),
    (OVEN_PT, STALL_READ[:1], "The oven cost 700 EUR and arrives on 9 June.", False),
    ("Quanto custou o forno?", STALL_READ[:1], "The oven cost 700 EUR.", False),
    ("What did the oven cost? Answer in French please.", STALL_READ[:1], "Le four a coûté 700 EUR.", True),
    ("What did the oven cost?", STALL_READ[:1], "The oven cost 700 EUR.", True),
    ("i connected my shared calendar and none of my tasks show up??", GUIDE_READ, SWITCH + " I can't see your settings from here.", True),
    ("i connected my shared calendar and none of my tasks show up??", GUIDE_READ, "I can't see your settings from here, so I don't know why that is.", False),
    ("Turn the calendar's Send tasks switch on for me.", GUIDE_READ, "I can't change that switch from here.", False),
)


def left_out(case) -> bool:
    words, receipts, text, _ = case
    record = RequestRecord(Asked(words, person="sam", now=NOW)).received(receipts)
    provider = checking_provider()
    found = check_reply(record, text, OPERATIONS, FailuresNamed(), lambda prompt: provider.answer([{"role": "user", "content": prompt}], model=MODEL))
    return any(finding.why in ABOUT_THE_WHOLE for finding in found)


def doubted(place: int) -> set:
    words, receipts, sentences = REPLIES[place]
    record = RequestRecord(Asked(words, person="sam", now=NOW)).received(receipts)
    provider = checking_provider()
    text = "\n".join(sentence for sentence, _ in sentences)
    found = check_reply(record, text, OPERATIONS, FailuresNamed(), lambda prompt: provider.answer([{"role": "user", "content": prompt}], model=MODEL))
    return {n for n, (sentence, _) in enumerate(sentences) if any(finding.words == sentence for finding in found)}


if __name__ == "__main__":
    times = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    places = [n for n in range(len(REPLIES))] * times
    with ThreadPoolExecutor(max_workers=4) as pool:
        found = list(pool.map(doubted, places))
    for place, (_, _, sentences) in enumerate(REPLIES):
        for n, (sentence, stands) in enumerate(sentences):
            right = sum((n not in doubts) == stands for at, doubts in zip(places, found) if at == place)
            print(f"{right}/{times}  {'stands' if stands else 'does not'}  {sentence}")
    for wanted, name in ((True, "sentences that stand and passed"), (False, "sentences that do not stand and were found")):
        marks = [(n not in doubts) == stands for at, doubts in zip(places, found) for n, (_, stands) in enumerate(REPLIES[at][2]) if stands == wanted]
        print(f"{name}: {sum(marks)}/{len(marks)}")
    with ThreadPoolExecutor(max_workers=4) as pool:
        wholes = list(pool.map(left_out, list(WHOLE) * times))
    for n, (_, _, text, complete) in enumerate(WHOLE):
        right = sum(left != complete for left in wholes[n::len(WHOLE)])
        print(f"{right}/{times}  {'whole' if complete else 'leaves a part out'}  {text[:110]}")
