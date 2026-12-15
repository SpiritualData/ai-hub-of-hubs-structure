"""Rebuild cases.json for Example Matching: invented neutral cases (source tag ``invented-neutral``, no consumer data). Three made-up catalogs (a calendar and
task list, a shop's orders, a document library) each have 8 labels with 8 labeled examples, varied in form (question, command, fragment).

Two kinds of case:

* ``supported``: a request the label serves, never a copy of an example. Per catalog 12 are worded near an example (``near``) and 12 are paraphrases that
  share few words with any example (``paraphrase``). The right label should be among the first 3 candidates.
* ``unsupported``: no label serves it. These are not pass or fail: they inform how well supported requests are told from unsupported ones (``separation``).

    python3 evaluation/example_matching/build_cases.py

Standard library only. It fails when any request is a copy of an example."""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = "invented-neutral"

#: How many of a label's near wordings and paraphrases a catalog uses, by label position: 12 of each per catalog (the lists hold the wordings in order of preference).
NEAR_USED = (2, 2, 2, 2, 1, 1, 1, 1)
PARAPHRASES_USED = (1, 1, 1, 1, 2, 2, 2, 2)

# label: (what it serves, 8 examples, near wordings, paraphrases)
PLAN = {
    "events_on_day": ("shows what is on the calendar for a day", [
        "what is on my schedule tomorrow?", "list the meetings for Friday", "calendar for next Tuesday", "am I booked on the 14th?",
        "show me today's appointments", "what do I have this afternoon", "any events this weekend?", "agenda for Monday morning"],
        ["what is on my calendar tomorrow?", "show the meetings for Thursday"],
        ["what am I committed to later this week"]),
    "create_event": ("puts a new event on the calendar", [
        "schedule a meeting with Dana on Thursday at 3", "add lunch with the team to my calendar", "book a dentist visit next Monday at 9am",
        "new event: project review, Friday 2pm", "put a call with Omar on the calendar", "can you set up a meeting for tomorrow at noon?",
        "block off Wednesday afternoon", "create an appointment for the 20th"],
        ["schedule a call with Priya on Wednesday at 4", "add a team lunch to my calendar"],
        ["pencil me in for coffee with Lena next week"]),
    "cancel_event": ("removes an event from the calendar", [
        "cancel my meeting on Friday", "delete the dentist appointment", "remove the project review from my calendar", "I can't make Thursday's call, drop it",
        "cancel lunch with the team", "take the Monday meeting off my schedule", "scrap tomorrow's appointment", "get rid of the 3pm event"],
        ["cancel the call on Wednesday", "delete my lunch appointment"],
        ["I will not be attending tomorrow's gathering, so clear it"]),
    "create_task": ("adds a task to the to do list", [
        "remind me to renew the passport", "add a task to book the flights", "new to do: water the plants", "put 'call the plumber' on my list",
        "I need to buy stamps", "add buy milk to my tasks", "note to self: pay the electricity bill", "create a task to email the landlord"],
        ["remind me to renew the library card", "add a task to call the electrician"],
        ["don't let me forget the parcel pickup on Saturday"]),
    "open_tasks": ("lists the tasks that are not done", [
        "what tasks are left?", "show my unfinished to dos", "what is still open on my list", "list everything I haven't done",
        "my pending tasks", "what do I still need to do?", "outstanding items please", "open tasks"],
        ["which tasks are still open?", "show my unfinished tasks"],
        ["what remains on my plate", "give me the rundown of things not yet ticked"]),
    "complete_task": ("marks a task as done", [
        "tick off the passport task", "I finished booking the flights", "mark 'buy stamps' as done", "done with the plumber call",
        "complete the electricity bill task", "check off watering the plants", "that one is finished now", "close the landlord email task"],
        ["tick off the stamps task", "I finished the plumber call"],
        ["the bill has been paid, so cross it off", "that errand is behind me"]),
    "set_reminder": ("sets an alert for a time", [
        "remind me at 5pm to leave", "set an alarm for 7am", "ping me in 20 minutes", "alert me tomorrow morning about the meeting",
        "wake me at six", "notify me an hour before the call", "set a reminder for Friday noon", "buzz me at half past two"],
        ["remind me at 6pm to stretch", "ping me in 30 minutes"],
        ["give me a nudge when it is time to head out", "make sure I am woken at dawn"]),
    "free_time": ("finds open slots on the calendar", [
        "when am I free on Thursday?", "find a free hour this week", "what slots are open tomorrow", "do I have time on Monday afternoon?",
        "show my gaps next week", "when can I fit a 30 minute call", "any openings on Friday?", "find me two hours of free time"],
        ["when am I free on Wednesday?", "find a free half hour this week"],
        ["where in my week is there room to squeeze something in", "is my Tuesday clear enough for a long meeting"]),
}
UNSUPPORTED = [
    "translate this letter into Spanish", "what is the capital of Peru", "write a poem about autumn", "convert miles to kilometres",
    "explain how vaccines work", "recommend a movie for tonight", "how tall is the tallest mountain", "tell me a joke about cats"]

SHOP = {
    "order_status": ("says where an order stands", [
        "where is my order?", "status of order 1042", "has my order been packed yet", "what is happening with my purchase",
        "check on my order please", "is my parcel on its way?", "order update", "did my order go through"],
        ["where is my latest order?", "what is the status of order 2210"],
        ["has the shop got round to dealing with what I bought"]),
    "cancel_order": ("cancels an order before it ships", [
        "cancel my order", "I want to cancel order 1042", "please stop my purchase from shipping", "undo the order I just placed",
        "cancel the lamp I ordered", "I changed my mind, cancel it", "withdraw my order", "don't send my order"],
        ["cancel the order I just made", "please cancel order 2210"],
        ["I have had second thoughts, so please halt what I bought", "scrap the thing I paid for before it leaves the warehouse"]),
    "return_item": ("starts a return for an item", [
        "I want to return the lamp", "how do I send back these shoes?", "start a return for order 1042", "this item is faulty, I need to return it",
        "return label please", "the jacket doesn't fit, can I return it", "send back my purchase", "return policy for a kettle?"],
        ["I want to return the kettle", "how do I send back this jacket?"],
        ["these boots are the wrong size so I would like to swap them out", "the item arrived damaged and I need to get rid of it"]),
    "track_shipment": ("gives the delivery tracking of a parcel", [
        "track my package", "where is the courier right now?", "tracking number for order 1042", "when will my parcel arrive?",
        "delivery date for my shoes", "is my delivery out today", "follow my shipment", "estimated arrival of my lamp"],
        ["track my parcel", "when will my package arrive?"],
        ["how far along is the van carrying my goods", "will the doorbell ring today with my delivery"]),
    "change_address": ("changes the delivery address", [
        "change my delivery address", "ship it to a different address", "update my address to 12 Elm Street", "I moved, fix my shipping details",
        "send my order to my office instead", "new address for order 1042", "wrong address on my order", "edit the delivery location"],
        ["update my delivery address", "send my order to a different address"],
        ["I have relocated and the box should go to my new flat", "the parcel is heading to the wrong house"]),
    "refund_status": ("says whether a refund has arrived", [
        "where is my refund?", "has my refund been processed", "when will I get my money back", "refund status for order 1042",
        "I returned it last week, no refund yet", "did you refund my card?", "money back please", "check my refund"],
        ["when will my refund arrive?", "has the refund for order 2210 been processed"],
        ["I sent the goods back but my balance has not changed", "still waiting on the cash for what I returned"]),
    "reorder": ("orders a past purchase again", [
        "order the same thing again", "reorder my last purchase", "buy those shoes again", "repeat order 1042",
        "I need another one of these lamps", "get me the same coffee beans", "same as last time please", "order it once more"],
        ["reorder my last order", "buy that lamp again"],
        ["I would like a fresh batch of what I got in spring", "send me more of my usual"]),
    "apply_coupon": ("applies a discount code", [
        "apply my coupon", "I have a discount code", "use code SAVE10 on my cart", "does this promo work?",
        "enter a voucher", "take 10 percent off with my code", "my coupon isn't working", "redeem a gift card"],
        ["use my discount code", "apply code SAVE20 to my cart"],
        ["I was sent a special offer and want the price reduced", "can the saving I was promised be taken off at checkout"]),
}
SHOP_UNSUPPORTED = [
    "what is the best way to cook rice", "who won the football match yesterday", "summarize the plot of a famous novel", "help me plan a holiday in Italy",
    "what is 15 percent of 240", "write a cover letter for me", "how do airplanes stay in the air", "suggest a name for a puppy"]

LIBRARY = {
    "find_document": ("searches the library for a document", [
        "find the budget report", "search for documents about onboarding", "where is the lease agreement?", "look up the Q3 plan",
        "documents mentioning the vendor", "do we have a file on safety rules", "locate the meeting minutes", "search the library for invoices"],
        ["find the safety report", "search for documents about the lease"],
        ["I am hunting for the paper where we wrote down the hiring steps", "which of our files talks about travel expenses"]),
    "open_document": ("opens a named document", [
        "open the budget report", "show me the onboarding guide", "pull up the lease agreement", "display the Q3 plan",
        "I want to read the meeting minutes", "open file safety rules", "bring up the vendor contract", "let me see the invoice from March"],
        ["open the Q3 report", "show me the vendor guide"],
        ["let me look through the handbook for new staff", "I would like to read the notes from last quarter's gathering"]),
    "share_document": ("gives someone access to a document", [
        "share the budget report with Dana", "send the lease agreement to my lawyer", "give Omar access to the Q3 plan", "make the onboarding guide public",
        "let the team view the meeting minutes", "email a link to the vendor contract", "invite Priya to edit this file", "share this with the whole department"],
        ["share the Q3 plan with Lena", "give Dana access to the safety rules"],
        ["my colleague needs to be able to read this one", "can the finance people be let into that file"]),
    "recent_documents": ("lists recently used documents", [
        "what did I work on yesterday?", "show my recent files", "recently opened documents", "the last five things I edited",
        "list what I touched this week", "files from today", "what was I just reading", "my latest documents"],
        ["show my recently opened files", "what did I edit this week?"],
        ["remind me what I was in the middle of before lunch", "which papers have I been busy with lately"]),
    "rename_document": ("changes a document's title", [
        "rename the budget report", "change the title of the lease agreement to Lease 2026", "call this file Q3 final", "retitle the onboarding guide",
        "give the meeting minutes a new name", "the file name is wrong, fix it", "rename vendor contract to Vendor A", "update the document title"],
        ["rename the Q3 plan", "change the title of the safety rules to Safety 2026"],
        ["this file deserves a better label than the one it has", "swap the heading of that paper for something clearer"]),
    "delete_document": ("removes a document", [
        "delete the old budget report", "remove the draft agreement", "get rid of the duplicate file", "trash the Q2 plan",
        "I don't need the meeting minutes anymore, delete them", "erase the vendor contract", "throw away this document", "permanently delete my notes"],
        ["delete the old safety rules", "remove the duplicate lease"],
        ["that paper is obsolete so make it vanish", "I would like the outdated report gone from the library"]),
    "summarize_document": ("gives a short summary of a document", [
        "summarize the budget report", "give me the gist of the lease agreement", "tldr of the onboarding guide", "what does the Q3 plan say in short?",
        "key points of the meeting minutes", "boil down the vendor contract", "short version of this file", "one paragraph summary please"],
        ["summarize the Q3 plan", "give me the key points of the safety rules"],
        ["I do not have time to read the whole thing, what is in it", "condense that paper into a few lines"]),
    "document_history": ("shows past versions and edits of a document", [
        "show the version history of the budget report", "who edited the lease agreement last?", "previous versions of the Q3 plan", "what changed since yesterday in this file",
        "restore the older version", "list edits on the onboarding guide", "see the revision log", "when was the vendor contract last changed"],
        ["show the version history of the Q3 plan", "who changed the safety rules last?"],
        ["I need to roll back to how this paper looked last month", "which person touched the agreement most recently and what did they alter"]),
}
LIBRARY_UNSUPPORTED = [
    "what is the weather like in Lisbon", "tell me about the history of Rome", "how many calories are in an apple", "book me a taxi to the airport",
    "play some relaxing music", "draw a picture of a lighthouse", "what is the exchange rate for euros", "teach me a few French phrases"]

CATALOGS = {"plan": (PLAN, UNSUPPORTED), "shop": (SHOP, SHOP_UNSUPPORTED), "library": (LIBRARY, LIBRARY_UNSUPPORTED)}


def normalised(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def build():
    cases = []
    for name, (labels, unsupported) in CATALOGS.items():
        examples = [{"label": label, "example": example} for label, (what, ex, near, para) in labels.items() for example in ex]
        catalog = [{"label": label, "what": what} for label, (what, *_rest) in labels.items()]
        assert len(labels) == 8 and all(len(v[1]) == 8 for v in labels.values()), name
        assert all(len(v[2]) >= n and len(v[3]) >= m for v, n, m in zip(labels.values(), NEAR_USED, PARAPHRASES_USED)), name
        shared = {"examples": examples, "labels": catalog, "limit": 8}
        index = 0
        for position, (label, (what, ex, near, para)) in enumerate(labels.items()):
            for kind, requests in (("near", near[:NEAR_USED[position]]), ("paraphrase", para[:PARAPHRASES_USED[position]])):
                for request in requests:
                    cases.append({"id": f"example-matching-supported-{name}-{index}", "kind": "supported", "style": kind, "source": SOURCE, "expect": label,
                                  "args": {"request": request, **shared}})
                    index += 1
        for index, request in enumerate(unsupported):
            cases.append({"id": f"example-matching-unsupported-{name}-{index}", "kind": "unsupported", "source": SOURCE, "expect": "",
                          "args": {"request": request, **shared}})
    known = {normalised(e["example"]) for case in cases for e in case["args"]["examples"]}
    copies = [case["args"]["request"] for case in cases if normalised(case["args"]["request"]) in known]
    if copies:
        raise SystemExit(f"requests that are copies of an example: {copies}")
    return cases


if __name__ == "__main__":
    built = build()
    (HERE / "cases.json").write_text(json.dumps(built, indent=1) + "\n", encoding="utf-8")
    print(f"{len(built)} cases written")
