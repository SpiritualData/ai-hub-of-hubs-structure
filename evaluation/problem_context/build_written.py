"""Writes ``written.json``: ten invented people for the real-reader stage. Each entry names what it is: ``p<n>`` shows named problem n, ``new`` shows the problem nobody named, "" shows none.
Three people have no trouble in their entries at all, and their right answer is nothing."""
import json
from pathlib import Path

PEOPLE = []


def person(name, vision, problems, entries):
    PEOPLE.append({"id": name, "intent": {"name": name, "vision": vision}, "problems": [{"id": f"p{n}", "description": d} for n, d in enumerate(problems, 1)],
                   "items": [{"id": f"e{n}", "source": s, "when": f"2026-04-{n:02}", "text": t, "owner": "me"} for n, (_, s, t) in enumerate(entries, 1)],
                   "truth": {f"e{n}": mark for n, (mark, _, _) in enumerate(entries, 1)}})


person("Write a novel", "My novel is finished and in readers' hands.", ["Writing time is given to other work."], [
    ("p1", "journal", "Blocked two hours for the book, then took a client call in the middle of it and never went back."),
    ("", "journal", "Nice walk by the river before breakfast."), ("new", "notes", "Opened chapter 4 and could not remember what Ana already knows. Spent the hour rereading."),
    ("", "journal", "Finished chapter 3. Proud of the ending."), ("p1", "goal update", "No pages this week, the invoice deadline ate every evening."),
    ("new", "notes", "Wrote a scene where Ana is surprised by the letter, then found she read it in chapter 2. Deleted it."), ("", "notes", "Idea: open the last part at the station.")])
person("Learn Spanish", "I speak with my neighbours with ease.", [], [
    ("new", "journal", "The baker answered me in English again as soon as I paused."), ("", "habit", "Flashcards, 20 minutes."), ("", "habit", "Flashcards, 25 minutes."),
    ("new", "journal", "Froze when the neighbour asked about the bins. I knew the words afterwards."), ("", "journal", "Watched a film with subtitles, enjoyed it."), ("", "note", "Book the exam in June.")])
person("Sleep well", "I wake rested.", ["Screens are used until late.", "The bedroom is noisy."], [
    ("p1", "journal", "Said one episode, watched three, lights out at 1:20."), ("p2", "journal", "The bins were collected at five again and I was up."), ("", "journal", "Slept eight hours. Felt great."),
    ("p1", "feedback", "Phone in bed again, scrolled for an hour."), ("", "note", "Try the blue pillow."), ("", "journal", "Dinner with Sam, good talk.")])
person("Run the shop", "The shop pays for itself.", ["Few people come in on weekdays."], [
    ("p1", "note", "Tuesday: four customers all day."), ("new", "note", "Third customer this month who asked for the green mug and we had none in the back."), ("", "note", "New sign is up and looks good."),
    ("new", "feedback", "Ordered mugs too late, supplier needs three weeks and we ran out on the ninth."), ("", "note", "Rent is due on the first."), ("p1", "goal update", "Wednesday was empty until noon.")])
person("Play the piano", "I play for friends without fear.", ["Practice stops when a piece gets hard."], [
    ("p1", "habit", "Skipped the left hand part again, played the old songs instead."), ("", "habit", "Scales, 15 minutes."), ("new", "journal", "Mia asked me to play and I said the piano was out of tune. It was not."),
    ("", "habit", "Scales and the waltz, went well."), ("", "journal", "Bought new candles for the living room."), ("new", "journal", "Closed the lid when the visitors came in.")])
person("Care for my father", "My father is safe and we enjoy our time.", ["Visits are hard to plan with work."], [
    ("p1", "journal", "Meeting ran over and I missed the visiting hour."), ("new", "note", "The nurse and my brother told me two different doses for the evening pill."), ("", "journal", "We laughed about the old boat today."),
    ("new", "note", "Called the clinic a second time because nobody wrote down who changed the pill."), ("", "note", "He likes the soup from the corner place.")])
person("Teach the course", "Students leave able to do it alone.", ["Students fall behind after week three."], [
    ("p1", "note", "Six of twenty handed in the week four task."), ("", "note", "Room 4 has the better projector."), ("p1", "note", "Two students wrote that they stopped at lesson 9 and do not know how to catch up."),
    ("", "note", "Great questions in the first session."), ("", "goal update", "Slides for week five are ready.")])
person("Garden", "The garden feeds us in summer.", ["Watering is forgotten in hot weeks."], [
    ("", "journal", "Planted the beans along the fence."), ("", "journal", "First strawberries, sweet."), ("", "note", "Buy string and labels."), ("", "journal", "Sat outside with tea for an hour."), ("", "note", "The neighbour gave us two tomato plants.")])
person("Meditate daily", "I am calm in the middle of my day.", [], [
    ("", "habit", "Ten minutes, quiet."), ("", "habit", "Twelve minutes, birds outside."), ("", "habit", "Ten minutes before work."), ("", "journal", "I would like to go on a retreat one day."), ("", "note", "The bell sound is nice.")])
person("Save for a house", "We own a home we love.", ["Eating out takes what was meant for savings."], [
    ("", "note", "Transferred 400 to savings."), ("", "note", "The bank visit is on Thursday."), ("", "journal", "Cooked together, pasta and salad."), ("", "note", "Saw a house with a red door, lovely street."), ("", "goal update", "On plan for March.")])
(Path(__file__).resolve().parent / "written.json").write_text(json.dumps(PEOPLE, indent=1) + "\n", encoding="utf-8")
print(len(PEOPLE), "people,", sum(bool(v) for p in PEOPLE for v in p["truth"].values()), "signals among", sum(len(p["items"]) for p in PEOPLE), "entries")
