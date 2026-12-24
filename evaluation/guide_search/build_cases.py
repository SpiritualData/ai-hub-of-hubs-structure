"""Writes ``cases.json``: questions about one made-up reading-list app and the guide section that answers each.

Three kinds: ``same_words`` (the question uses the guide's words), ``other_words`` (the person says it their own way) and ``unrelated`` (the guide does not
cover it, so nothing should be read). ``python3 evaluation/guide_search/build_cases.py``."""
import json
from pathlib import Path

PAGES = {
    "guide/lists.md": "# Lists\n\nA list holds the books you want to read.\n\n## Creating a list\nPress the plus button and give the list a name.\n\n"
                      "## Sharing a list\nOpen the list, choose Share and type the person's email. They can read and add books.\n\n"
                      "## Archiving a list\nChoose Archive to hide a finished list. It can be restored from the archive.\n",
    "guide/books.md": "# Books\n\nEach book has a title, an author and a status.\n\n## Adding a book\nSearch by title or scan the barcode.\n\n"
                      "## Marking a book as finished\nSet the status to Finished and, if you like, give it stars.\n\n"
                      "## Removing a book\nSwipe the book to the left and confirm.\n",
    "guide/notes.md": "# Notes\n\nNotes keep your thoughts beside a book.\n\n## Writing a note\nOpen a book and press Note.\n\n"
                      "## Exporting your notes\nIn Settings choose Export to download every note as a text file.\n",
    "guide/reminders.md": "# Reminders\n\nA reminder nudges you to read.\n\n## Setting a reminder\nChoose a time of day and the days it repeats.\n\n"
                          "## Turning reminders off\nOpen Settings, then Notifications, and switch reminders off.\n",
    "guide/goals.md": "# Reading goals\n\nA goal is a number of books for a year.\n\n## Setting a yearly goal\nOn the Goals screen enter how many books.\n\n"
                      "## Seeing your progress\nThe bar on the Goals screen shows books finished against your goal.\n",
    "reference/plans.md": "# Plans and pricing\n\nAcme is free to start.\n\n## What each plan costs\nFree keeps three lists. Plus costs 4 dollars a month and keeps any number.\n",
    "reference/account.md": "# Your account\n\nYour account holds your sign-in.\n\n## Changing your password\nIn Settings choose Security and enter a new password.\n\n"
                            "## Deleting your account\nIn Settings choose Security, then Delete account. This cannot be undone.\n",
}

QUESTIONS = [
    ("same_words", "How do I create a list?", "guide/lists.md#creating-a-list"),
    ("same_words", "How do I share a list?", "guide/lists.md#sharing-a-list"),
    ("same_words", "Where is archiving a list?", "guide/lists.md#archiving-a-list"),
    ("same_words", "How do I add a book?", "guide/books.md#adding-a-book"),
    ("same_words", "How do I remove a book?", "guide/books.md#removing-a-book"),
    ("same_words", "Can I export my notes?", "guide/notes.md#exporting-your-notes"),
    ("same_words", "How do I set a reminder?", "guide/reminders.md#setting-a-reminder"),
    ("same_words", "How do I change my password?", "reference/account.md#changing-your-password"),
    ("same_words", "What does each plan cost?", "reference/plans.md#what-each-plan-costs"),
    ("other_words", "Can my husband see what I want to read?", "guide/lists.md#sharing-a-list"),
    ("other_words", "I'm done with this one, how do I say so?", "guide/books.md#marking-a-book-as-finished"),
    ("other_words", "The app keeps buzzing me every evening, make it stop.", "guide/reminders.md#turning-reminders-off"),
    ("other_words", "I want to get through two dozen novels before December is over.", "guide/goals.md#setting-a-yearly-goal"),
    ("other_words", "Am I on track?", "guide/goals.md#seeing-your-progress"),
    ("other_words", "How much money is this?", "reference/plans.md#what-each-plan-costs"),
    ("other_words", "I want to leave and have everything about me gone.", "reference/account.md#deleting-your-account"),
    ("other_words", "Where do I jot down what I thought of chapter two?", "guide/notes.md#writing-a-note"),
    ("other_words", "Can I put a paperback in by pointing my camera at it?", "guide/books.md#adding-a-book"),
    ("unrelated", "What will the weather be on Saturday?", ""),
    ("unrelated", "Write me a poem about the sea.", ""),
    ("unrelated", "Who won the football last night?", ""),
    ("unrelated", "Translate good morning into French.", ""),
]

if __name__ == "__main__":
    cases = [{"id": f"{kind}-{n}", "kind": kind, "args": {"question": question, "pages": PAGES}, "expect": {"section": section}}
             for n, (kind, question, section) in enumerate(QUESTIONS, 1)]
    (Path(__file__).parent / "cases.json").write_text(json.dumps(cases, indent=1) + "\n")
    print(len(cases), "cases")
