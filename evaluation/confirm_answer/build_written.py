"""Rebuild written.json: sixty written messages, each with one application question, its options and how likely each option is for a person who wrote that message (stated here, before any model saw it).
The person's real answer is then DRAWN from those chances with a fixed seed, so an answer that the words leave open is sometimes one and sometimes the other, as with real people.

    python3 evaluation/confirm_answer/build_written.py

Standard library only. The chances are the author's reading: a different reader would move some of them."""
import json
import random
from pathlib import Path

ROWS = [
    # words that settle it
    ("I can only train on Saturday mornings, the rest of the week is work.", "When will you do your long session?", {"Saturday morning": .98, "Sunday evening": .01, "Weekday evening": .01}),
    ("Please keep it under 200 dollars in total, I really cannot go over.", "What is the most you want to spend?", {"200": .98, "300": .01, "No limit": .01}),
    ("My daughter is allergic to nuts so nothing with nuts for the party.", "What must the menu leave out?", {"Nuts": .98, "Dairy": .01, "Nothing": .01}),
    ("I already told the team we meet by video, half of us are abroad.", "How will the team meet?", {"By video": .97, "In person": .01, "By phone": .02}),
    ("I want to write it myself, just tell me what is weak in it.", "What should the AI do with your draft?", {"Comment only": .96, "Rewrite it": .02, "Finish it": .02}),
    ("I hate running. Anything but running.", "Which exercise fits you?", {"Swimming": .97, "Running": .01, "Sprint intervals": .02}),
    ("Send it to Ana only, the others should not see it yet.", "Who receives it?", {"Ana only": .98, "The whole team": .01, "Nobody": .01}),
    ("We launch on 3 March, that date is fixed with the venue.", "Can the date move?", {"No": .97, "By a week": .02, "Freely": .01}),
    ("I am vegetarian and so is my partner.", "What kind of recipes do you want?", {"Vegetarian": .98, "With fish": .01, "Any": .01}),
    ("I speak Spanish at home and want the letters in Spanish.", "Which language should the letters be in?", {"Spanish": .98, "English": .01, "Both": .01}),
    ("I have done this course twice already, skip the basics.", "Where should the lessons start?", {"Advanced": .93, "From the beginning": .01, "A short recap first": .06}),
    ("No notifications after nine at night please.", "When may reminders come?", {"Before nine at night": .98, "Any time": .01, "Only at night": .01}),
    ("The report is for my doctor.", "Who is the report written for?", {"A doctor": .97, "Your family": .02, "Yourself": .01}),
    ("I want to stop smoking completely by summer, not cut down.", "What is the goal?", {"Stop completely": .97, "Smoke half as much": .02, "Smoke at weekends only": .01}),
    ("I will do it with my sister, she is keen too.", "Who joins you?", {"Your sister": .97, "Nobody": .02, "A group": .01}),
    # words that lean
    ("I am exhausted by the evening, the kids drain me.", "When do you want to study?", {"Early morning": .72, "Evening": .08, "Lunch break": .20}),
    ("I have tried strict plans and I always rebel against them.", "How should your plan be built?", {"A few flexible choices": .80, "A fixed daily schedule": .10, "No plan": .10}),
    ("My savings are for the house, but I could use some of the bonus.", "Where does the money come from?", {"The bonus": .85, "The savings": .05, "A loan": .10}),
    ("I like seeing numbers go up.", "How do you want to see progress?", {"A chart": .75, "A written summary": .10, "A weekly call": .15}),
    ("The last tutor talked too much and I lost interest.", "How should lessons be?", {"Mostly practice": .78, "Mostly explanation": .07, "Half and half": .15}),
    ("I get anxious before I speak in public.", "Where do you want to practice first?", {"With a friend": .62, "In a small group": .28, "On a stage": .10}),
    ("We are four and the flat is small.", "Where will you hold the dinner?", {"At a restaurant": .55, "At home": .45}),
    ("I would like to be there for my mother more often.", "How often do you want to visit?", {"Every week": .60, "Every month": .33, "Every day": .07}),
    ("I am new here and do not know anybody yet.", "What matters most in a club?", {"Meeting people": .82, "Winning": .05, "Low cost": .13}),
    ("My back hurts after gardening.", "What should the exercises work on?", {"Back strength": .80, "Endurance": .05, "Flexibility": .15}),
    ("I have been putting this book off for ten years.", "How big should the first step be?", {"Ten minutes a day": .68, "A chapter a week": .27, "A full draft in a month": .05}),
    ("I want my students to discover it, not be told.", "How does a lesson open?", {"With a question": .84, "With a definition": .04, "With a story": .12}),
    ("The shop is quiet on Mondays.", "Which day do you want to close?", {"Monday": .80, "Sunday": .15, "Friday": .05}),
    ("I want something calm to end the day.", "Which practice do you want in the evening?", {"Meditation": .60, "Stretching": .32, "Strength training": .08}),
    ("I am tired of guessing what customers want.", "What do you want to do first?", {"Interview customers": .70, "Buy ads": .05, "Send a survey": .25}),
    ("I am paid by the hour and every meeting costs me.", "How do you want updates?", {"A short written note": .86, "A weekly meeting": .06, "A daily call": .08}),
    ("I tend to forget things unless they are in front of me.", "How do you want to be reminded?", {"A note on the wall": .42, "A phone reminder": .52, "Not at all": .06}),
    ("My son loves dinosaurs and hates sitting still.", "What should the party be?", {"An outdoor dinosaur hunt": .85, "A film afternoon": .05, "A craft table": .10}),
    ("I would rather do less and do it well.", "How many goals this quarter?", {"One": .66, "Three": .32, "Six": .02}),
    ("I am saving for a trip next year.", "How do you want to spend this month?", {"Carefully": .85, "Freely": .05, "As usual": .10}),
    ("My team is new and nervous about the change.", "How do you want to start?", {"With a small pilot": .74, "All at once": .06, "After more training": .20}),
    ("I read on my phone on the train.", "How long should each text be?", {"Five minutes": .76, "Twenty minutes": .22, "An hour": .02}),
    ("I love the sea but my wife gets seasick.", "What kind of holiday?", {"By the beach": .84, "On a cruise": .04, "In the mountains": .12}),
    ("I am behind on everything and feel guilty about it.", "What would help first?", {"Dropping some of it": .56, "A catch-up plan": .39, "Working longer": .05}),
    ("I want to sound like me, not like a brochure.", "How should the page be written?", {"Plain and personal": .90, "Formal": .03, "Playful": .07}),
    # words that leave it open
    ("I want to learn the guitar.", "How often will you practice?", {"Daily": .35, "Three times a week": .45, "At weekends": .20}),
    ("I want to get healthier this year.", "What do you want to change first?", {"Food": .38, "Movement": .42, "Sleep": .20}),
    ("Help me plan my sister's birthday.", "What does she enjoy most?", {"A quiet dinner": .36, "A big party": .34, "A day trip": .30}),
    ("We need a logo for the project.", "Which color should lead?", {"Blue": .34, "Green": .33, "Orange": .33}),
    ("I would like to read more.", "What do you want to read?", {"Novels": .45, "History": .25, "Science": .30}),
    ("Set up a savings plan for me.", "What are you saving for?", {"A home": .34, "Safety": .40, "Travel": .26}),
    ("I want to grow my newsletter.", "What is your aim by summer?", {"500 readers": .34, "1000 readers": .46, "5000 readers": .20}),
    ("I need a new routine.", "When does your day start?", {"At six": .33, "At seven": .40, "At eight": .27}),
    ("I am planning a garden.", "What should it give you?", {"Food": .38, "Flowers": .32, "A place to rest": .30}),
    ("I want to meditate.", "How long is one sitting?", {"Five minutes": .30, "Ten minutes": .45, "Twenty minutes": .25}),
    ("Plan my trip to Italy.", "Which city do you want most?", {"Rome": .40, "Florence": .32, "Venice": .28}),
    ("I want to change jobs.", "What matters most in the next one?", {"Pay": .32, "Meaning": .36, "Free time": .32}),
    ("Let us start a book club.", "How often should it meet?", {"Monthly": .62, "Weekly": .12, "Every two weeks": .26}),
    ("I want to write to my father.", "What do you want the letter to do?", {"Thank him": .40, "Make peace": .38, "Tell him news": .22}),
    ("I need a gift for a colleague.", "What is your limit?", {"20": .38, "30": .36, "50": .26}),
    ("I want to volunteer.", "Who do you want to help?", {"Children": .36, "Older people": .30, "Animals": .34}),
    ("I would like to run a workshop.", "How many people should come?", {"Eight": .32, "Fifteen": .40, "Thirty": .28}),
    ("Make me a playlist for work.", "What kind of music helps you focus?", {"Instrumental": .58, "Pop": .20, "Jazz": .22}),
    ("I want a pet.", "Which animal?", {"A dog": .46, "A cat": .40, "A rabbit": .14}),
    ("I want to learn a language.", "Which one?", {"Spanish": .42, "French": .30, "Japanese": .28}),
]


def build():
    draw = random.Random(20261222)
    out = []
    for n, (words, question, chances) in enumerate(ROWS, 1):
        options = list(chances)
        kept = draw.choices(options, list(chances.values()))[0]
        shown = options[:]
        draw.shuffle(shown)
        out.append({"id": f"w{n:02d}", "words": words, "question": question, "options": shown, "truth": kept})
    return out


if __name__ == "__main__":
    (Path(__file__).resolve().parent / "written.json").write_text(json.dumps(build(), indent=1) + "\n", encoding="utf-8")
