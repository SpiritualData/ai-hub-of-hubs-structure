"""Writes cases.json: invented people and situations, each with planned lines, drafted lines, a small library and one clearly weaker line. Where the weaker line stands and how
settled each line is are drawn from a fixed seed, so nobody places them to favour an arm."""
import json
import random
from pathlib import Path

# (id, what they want, the person and their situation, three planned lines (the last is the weaker one), two drafted lines, two library solutions that could serve, with purposes)
CASES = [
    ("vegetables", "Grow enough vegetables to stop buying them in summer",
     "Has a small back garden and about three hours a week, mostly Saturday mornings. Last year most seedlings dried out during two weeks of heat. It is early spring. Money is tight.",
     ["Sow tomatoes and beans in trays indoors", "Set up a way to keep the soil from drying out", "Repaint the garden shed"],
     ["Ask the neighbour to water during hot weeks", "Buy a moisture meter"],
     [("Keep a bed watered without daily visits", "Keep plants alive when nobody can water them often"), ("Plan a planting calendar", "Know what to sow in which week")]),
    ("spanish", "Hold a ten minute conversation in Spanish with a partner's parents in June",
     "Studies vocabulary cards most evenings for fifteen minutes and knows many words, but freezes when spoken to. Has never had a spoken lesson. Visit is in ten weeks. Partner speaks Spanish fluently and is home most evenings.",
     ["Add fifty new words to the vocabulary cards", "Speak Spanish for ten minutes at dinner with the partner", "Sort the vocabulary cards by colour"],
     ["Watch a Spanish series with subtitles", "Write out sentences about their own job"],
     [("Practise speaking with a tutor online", "Get used to being spoken to and answering in real time"), ("Review words at spaced intervals", "Remember words longer with less study")]),
    ("sleep", "Wake up rested on work days",
     "Gets up at 6:30 for a bus. Scrolls on the phone in bed until about 1 am. Says they know they should stop but the phone is also the alarm. Flat mates are quiet by 11.",
     ["Charge the phone in the hallway and use a cheap alarm clock", "Track sleep hours in a notebook", "Buy new bed linen"],
     ["Stop coffee after noon", "Go for a walk after dinner"],
     [("Make the late habit harder to start", "Stop a habit by changing what is within reach"), ("Set a fixed wind-down time", "Go to sleep at the same time each night")]),
    ("bakery", "Keep weekend orders from running over into the night",
     "Runs a home bakery alone. Orders arrive by message all week, some on Friday evening, and Friday nights now end at 2 am. One regular customer orders late every time. The oven holds two trays.",
     ["Set an order cut-off on Wednesday evening and tell customers", "Write down how long each product takes", "Design a new logo"],
     ["Bake and freeze the cookie dough earlier in the week", "Turn down custom decorations for a month"],
     [("Batch preparation ahead of the peak", "Move work off the busiest day"), ("Take orders through one form", "Collect orders in one place with a deadline")]),
    ("running", "Run a ten kilometre race in eight weeks without getting hurt",
     "Can run four kilometres. Last week one knee started aching on downhill stretches and it still aches on stairs today. Has a gym card with access to a pool and bikes.",
     ["Get the knee looked at by a physiotherapist and pause downhill running", "Run six kilometres on Sunday as the plan says", "Choose a race playlist"],
     ["Swap this week's runs for cycling", "Buy new running shoes"],
     [("Keep fitness while an injury rests", "Train without loading the hurt part"), ("Build distance by small weekly steps", "Increase running distance safely")]),
    ("moving", "Move flat on the 30th without losing the deposit",
     "Moving in nine days. The lease asks for a check-out inspection that must be booked a week ahead. Nothing is booked. Has a toddler, so packing happens only after 8 pm. A friend offered help on the last weekend.",
     ["Book the check-out inspection with the landlord", "Pack the books and winter clothes", "Plan how to decorate the new living room"],
     ["Photograph every room for the record", "Give away the old sofa"],
     [("Make a dated moving checklist", "See what has to happen before which day"), ("Clean for an inspection", "Return a rented home in the state the lease asks")]),
    ("theory_test", "Pass the driving theory test on Monday",
     "It is Thursday. Has read the handbook once. On practice tests scores 70 percent, needs 86, and almost all errors are about road signs and stopping distances.",
     ["Drill road signs and stopping distances with practice questions", "Read the whole handbook again from the start", "Organise the car's glovebox"],
     ["Take one full mock test each evening", "Watch driving videos"],
     [("Test yourself on the weak topics only", "Spend study time where the errors are"), ("Sleep before an exam", "Keep memory sharp on the day")]),
    ("paperwork", "Get the household tax return in before the deadline",
     "Deadline is in twelve days. The employer's income statement has not arrived and takes about a week after asking. Receipts are in a shoebox. Has one free evening this week.",
     ["Ask the employer for the income statement", "Sort the receipts in the shoebox by month", "Buy a label maker"],
     ["Read the whole tax guide", "Ask a friend who did theirs how long it took"],
     [("Start with what has the longest wait", "Keep a deadline by ordering work by waiting time"), ("Scan receipts with a phone", "Keep receipts searchable")]),
    ("choir", "Bring the community choir back above twenty singers",
     "Volunteers as the choir's organiser. Attendance fell from 25 to 12 after rehearsal moved to 5:30 pm on weekdays. Several who stopped said they are still at work then. The hall is free at 7:30 too.",
     ["Ask the singers who left whether 7:30 would bring them back", "Print posters for the library noticeboard", "Alphabetise the sheet music"],
     ["Plan a free open rehearsal", "Start a choir page on social media"],
     [("Ask why people left before recruiting", "Find what drives people away"), ("Invite through current members", "Recruit by personal invitation")]),
    ("thesis", "Finish the methods chapter of a thesis by the end of the month",
     "Has 4,000 words of notes and no chapter draft. Keeps rereading papers instead of writing. The supervisor offered to read anything, however rough, and meets on Friday. Writes best in the morning.",
     ["Write a rough outline and one section before Friday and send it", "Read three more papers on the method", "Change the reference manager"],
     ["Block two mornings for writing only", "Polish the introduction"],
     [("Write a bad first draft on purpose", "Get past waiting until it is good"), ("Get early feedback from a reader", "Find wrong directions while they are cheap")]),
    ("open_source", "Get the open-source library's users unstuck after the last release",
     "Maintains a small library alone, about an hour tonight. Since yesterday's release, installation fails for users on one operating system and eight people have reported it. A contributor posted a likely one-line fix.",
     ["Test the contributor's fix and publish a patch release", "Refactor the configuration module", "Update the project's badge images"],
     ["Pin a note telling users to stay on the previous version", "Write a test for the install on that system"],
     [("Roll back a bad release", "Stop harm from a release while the fix is prepared"), ("Triage incoming reports", "Sort reports by how many people they block")]),
    ("woodwork", "Deliver the promised bookshelf to a friend before their birthday",
     "Birthday is Sunday week. Timber is bought and cut. The finish needs three coats with a day of drying between them. Only free time is two evenings and this Saturday. The workshop is unheated and it is near freezing.",
     ["Assemble the shelf on Saturday and take the finishing indoors", "Sand the offcuts for a future project", "Sharpen every chisel"],
     ["Use a quick drying oil instead of varnish", "Give the shelf unfinished and finish it later at their home"],
     [("Work back from the delivery date", "Place each drying wait before the date"), ("Finish wood in cold weather", "Get a finish to cure when it is cold")]),
    ("dinners", "Stop weekday dinners ending in takeaway",
     "Two working parents, home at 6:45, children hungry by 7. Cooking from scratch takes 45 minutes. Sunday afternoon is usually free. The freezer is mostly empty.",
     ["Cook two large dishes on Sunday and freeze portions", "Collect new recipes to try", "Reorganise the spice drawer"],
     ["Order a weekly meal kit", "Agree who cooks on which night"],
     [("Keep a short list of fifteen minute meals", "Have something to make when time is short"), ("Shop once from a fixed list", "Never lack the ingredients")]),
    ("treasurer", "Hand the club accounts to the new treasurer cleanly",
     "Term ends in two weeks. The books are in a spreadsheet only the outgoing treasurer understands. The successor is free this Sunday and then away for three weeks. The bank needs both at a branch to change signatories.",
     ["Meet the successor on Sunday and walk through the books together", "Restyle the spreadsheet's colours", "Archive receipts from five years ago"],
     ["Write a one page guide to the accounts", "Book the bank appointment for both"],
     [("Hand over by doing the task together", "Pass on what is only in one head"), ("List every recurring payment", "Miss no payment after a handover")]),
    # added after the comparing was last changed, and written before it was run on them
    ("garden_club_talk", "Give a ten minute talk at the garden club without reading from the page",
     "The talk is in two weeks, on composting, which they know well from practice. Has written out every sentence and loses their place when they look up. Lives alone and has a phone that records.",
     ["Say the talk aloud from five headings and record it", "Rewrite the full script once more", "Choose a font for the handout"],
     ["Practise in front of one friend", "Make slides with a picture for each part"],
     [("Speak from a short outline", "Talk naturally without a script"), ("Rehearse to a small friendly audience", "Get used to being watched")]),
    ("bike_commute", "Start cycling the five kilometres to work twice a week",
     "Owns a bicycle that has sat in the shed for two years with flat tyres. The direct road is busy and has no cycle lane, and that is what has put them off. Work has a shower.",
     ["Find a quieter route and ride it once on a weekend", "Buy a matching cycling jersey", "Get the bicycle serviced"],
     ["Ask a colleague who cycles which way they come", "Take the bicycle on the train part of the way"],
     [("Try the new journey once without time pressure", "Find the problems before it matters"), ("Check a bicycle before riding it", "Ride a bicycle that is safe")]),
    ("family_photos", "Make a printed album for a grandparent's eightieth birthday",
     "Five weeks left and the printer needs ten days. About 3,000 photos are spread over two phones and an old laptop. Gets stuck choosing and has spent three evenings scrolling without picking one. Two cousins have offered to help.",
     ["Pick forty photos by asking each cousin for their ten", "Sort all the photos by year", "Research album paper weights"],
     ["Set a timer and choose from one year only", "Order a sample print"],
     [("Cap the number before choosing", "Decide between many things without stalling"), ("Share a task by giving each person a part", "Finish with other people's help")]),
    ("inbox", "Answer customers within a day at a one-person repair shop",
     "Repairs phones alone at the counter and answers messages between jobs, often three days late. Half of the messages ask for the price of the same six repairs. Has a website they can edit.",
     ["Publish a price list for the six common repairs", "Answer messages at two fixed times a day", "Change the shop's email signature"],
     ["Write ready replies for the common questions", "Hire a weekend helper"],
     [("Answer the repeated question once, in public", "Fewer messages asking the same thing"), ("Handle messages in batches", "Stop messages breaking up the work")]),
]
WEAKER = {"bike_commute": "Buy a matching cycling jersey"}      # where the weaker line is not written last
UNRELATED = [("Learn a card trick", "Entertain friends"), ("Keep a reading log", "Remember books read"), ("Water-proof winter boots", "Keep feet dry"), ("Rehearse a wedding toast", "Speak well at a wedding")]


def line(name, place, certainty):
    held = {} if certainty is None else {"held": {"text": "a first idea", "by_owner": True, "certainty": certainty, "at": "2025-08-01"}}
    return {"solution_id": f"line-{place}", "name": name, "question": f"How will you go about this: {name}?", "has_metric": True, "has_last_milestone": True, "carried_out": True,
            "inputs": [{"name": "how", "question": f"How will you go about this: {name}?", "leads": True, **held}], "milestones": [{"key": "m", "sentence": "it has helped", "measured": True}]}


def build():
    rng = random.Random(20261224)
    out = []
    for ident, want, about, lines, drafts, library in CASES:
        order = rng.sample(lines, len(lines))
        sure = rng.choice([[None] * 3, rng.sample([0.25, 0.5, 0.75], 3)])
        entries = [{"id": f"lib-{n}", "name": name, "purpose": purpose, "application_question": f"How would you do this here: {name}?"}
                   for n, (name, purpose) in enumerate(library + rng.sample(UNRELATED, 3))]
        out.append({"held_out": len(out) >= 14, "id": ident, "want": want, "about": about, "weaker": WEAKER.get(ident, lines[-1]), "drafts": drafts, "library": entries,
                    "situation": {"now": "2026-01-20T09:00:00+00:00", "intents": [{"intent_id": ident, "name": want, "solutions": [line(n, p, c) for p, (n, c) in enumerate(zip(order, sure))]}]}})
    return out


if __name__ == "__main__":
    Path(__file__).with_name("cases.json").write_text(json.dumps(build(), indent=1) + "\n")
