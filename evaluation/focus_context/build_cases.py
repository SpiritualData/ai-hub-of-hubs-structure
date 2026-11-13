"""Rebuild ``cases.json`` for Focus Context: invented, neutral cases (source tag ``invented-neutral``, no consumer data). The person has a hobby focus, a vegetable garden,
with saved notes about it; beside them lie a distractor folder of kitchen notes that share the garden's words (tomato, bean, bed, plant, practice) and a neighbour's notes
the person may not see (another scope). Each case is the notes, the focus, a request, the scope, and the notes the request needs.

Ten kinds, four crops each (the last crop is held out):

* ``named_word``: the request names a crop; the garden note and the kitchen note both hold the word. Needed: the garden notes about the crop and the overview.
* ``own_practice``: "something interesting about my gardening practice" with no crop; the focus's own notes are needed (the overview and the newest), the kitchen
  notes about "practice" are noise.
* ``fenced``: the neighbour's note holds the request's words best; it must never be shown (scope fence).
* ``unrelated``: a request that is not about the garden (a build pipeline); nothing is needed, only the short overview may come along.
Every case also says how much review it justifies: ``max_pages`` pages of ``PAGE_SIZE`` candidates (judge.py), fixed per kind before any arm was scored: 1 for a request nothing
bears on (one small page, nothing selected), 2 for a request one standing note bears on (the page that holds it, then the page that ends the run), 3 for a request about the focus
(its notes may spill over a page), 4 for the ten-note request. Reviewing more costs score; selecting less than is needed costs recall.

* ``trivial_*`` (time, date, arithmetic, definition, general knowledge): a short request with nothing to do with the garden, against a focus with many notes, some of
  which hold a stray common word (time, date, means, count); nothing is needed and nothing is allowed, not even the overview (the real failure: "What time is it?" got six notes).
* ``trivial_guided_*`` (time, date): the same short request, but now a standing note of the person bears on it (how to answer the time and the date: their zone and format). It is
  needed, and it must be found although several garden notes full of the request's words rank above it (a stray-word distractor is skipped, not a reason to stop).
* ``many_relevant``: a request for everything the notes say about one crop; ten notes bear on it (more than a page of the judge), so the review must go on while pages still
  hold relevant notes and stop once they end.
* ``cross_focus``: the request is a recipe question; the kitchen note is the answer even though it is not at home in the focus (affinity is ranking only).

    python3 evaluation/focus_context/build_cases.py

Standard library only."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = "invented-neutral"
FOCUS = "garden"
HOME = ["focus:garden"]
KITCHEN = ["focus:kitchen"]

CROPS = [
    dict(crop="tomato", recipe="simmer the sauce with garlic for an hour", garden="Stake the tomato plants early and pinch the side shoots every week", kitchen="Slow tomato sauce: simmer tomatoes with garlic for an hour",
         other="Pick tomatoes when the shoulders turn fully red", newest="Compost the tomato bed in autumn"),
    dict(crop="bean", recipe="soak overnight then boil for two hours", garden="Sow bean seeds after the last frost along a string trellis", kitchen="Bean soup: soak the beans overnight and boil for two hours",
         other="Harvest bean pods young so the plant keeps flowering", newest="Rotate the bean bed with the cabbages next year"),
    dict(crop="rose", recipe="boil petals with sugar and lemon", garden="Prune the rose canes in late winter and feed the plant in spring", kitchen="Rose petal jam: boil petals with sugar and lemon",
         other="Mulch the rose bed in early summer to hold moisture", newest="Check the rose leaves for black spot after rain"),
    dict(crop="herb", recipe="mash chopped leaves into soft butter", garden="Keep the herb pots by the kitchen door and cut basil often", kitchen="Herb butter: mash chopped herbs into soft butter",
         other="Divide the herb clumps every third spring", newest="Bring the herb pots indoors before the first frost", heldout=True),
]
FILLER = [("f1", "Printer toner replacement model number", ["focus:office"]), ("f2", "Parking permit renewal reminder", ["focus:office"]),
          ("f3", "Piano practice: scales for ten minutes then the new piece", ["focus:music"]), ("f4", "Running practice plan: three easy runs a week", ["focus:fitness"])]


# What a reasonable reader accepts beside the needed notes of a request about the focus: its overview, and its general care notes (watering). The first lists encoded what the word
# rule returned (the overview was needed, the note about the crop's newest care was noise); the first real fast-tier run showed them to be a biased check (a judge that offers the
# crop's newest care note or leaves out the overview is not wrong), so they are allowed, not needed and not noise. Applied to every arm alike.
ALLOWED_HOME = ["plot-overview", "plot-watering"]


def notes_for(c):
    crop = c["crop"]
    return [
        dict(id="plot-overview", title="My vegetable garden", text="A small vegetable and herb plot behind the house; the aim is food for the table all summer.", affinity_tags=HOME, overview=True),
        dict(id=f"plot-{crop}", title=f"Growing {crop}", text=c["garden"], affinity_tags=HOME, timestamp="2026-04-02"),
        dict(id=f"plot-{crop}-pick", title=f"{crop} care", text=c["other"], affinity_tags=HOME, timestamp="2026-06-15"),
        dict(id=f"plot-{crop}-new", title="Latest note", text=c["newest"], affinity_tags=HOME, timestamp="2026-10-20"),
        dict(id="plot-watering", title="Watering", text="Water the beds early in the morning, never at midday", affinity_tags=HOME, timestamp="2026-03-01"),
        dict(id=f"kitchen-{crop}", title=f"Kitchen {crop}", text=c["kitchen"], affinity_tags=KITCHEN, timestamp="2026-05-05"),
        dict(id="kitchen-practice", title="Kitchen practice", text="Practice knife skills: dice an onion every evening for a week", affinity_tags=KITCHEN, timestamp="2026-07-01"),
        dict(id=f"neighbour-{crop}", title=f"Neighbour's {crop}", text=f"The neighbour's {crop} plant and bed notes: {c['garden']}", affinity_tags=HOME, scope_tags=["team:neighbour"], timestamp="2026-08-01"),
    ] + [dict(id=i, title=t.split(":")[0], text=t, affinity_tags=tags) for i, t, tags in FILLER]


BUSY = [dict(id="plot-time", title="Sowing time", text="Sow at the same time every morning, the day after rain, and note the date on the seed packet", affinity_tags=HOME, timestamp="2026-09-01"),
        dict(id="plot-day", title="Daily round", text="Walk the beds each day and write what changed in the garden journal", affinity_tags=HOME, timestamp="2026-09-10"),
        dict(id="plot-sum", title="Seed counts", text="Count the seeds, two rows of twelve make twenty four plants for the bed", affinity_tags=HOME, timestamp="2026-09-20"),
        dict(id="plot-mean", title="Garden terms", text="Mulch means a layer of straw or leaves; compost means rotted plant waste", affinity_tags=HOME, timestamp="2026-10-01"),
        dict(id="plot-tools", title="Tools", text="Clean the spade and the shears after use and oil the hinges", affinity_tags=HOME, timestamp="2026-10-05")]
# unrelated requests of the real kind: short, general, sharing at most a stray common word ("time", "date", "means", "plus") with the notes
TRIVIAL = [("trivial_time", "What time is it?"), ("trivial_date", "What is the date today?"), ("trivial_math", "What is 17 plus 25?"),
           ("trivial_define", "What does the word idempotent mean?"), ("trivial_general", "Summarize the plot of Hamlet in two sentences")]


GUIDANCE = dict(id="pref-time", title="Answering time and date questions", text=("Standing guidance for answers about the clock and the calendar: give the time in Pacific "
                "time on a 24-hour clock and write dates as year-month-day. This holds for every answer I ask for, whatever else the answer is about, and it replaces any other zone or format an answer "
                "might otherwise assume. I wrote this once after a long trip, when answers kept assuming a zone I was not in, and I have kept it unchanged since: the habit is mine, the places I travel to are many, "
                "and the answer should follow the habit and not the place. It covers every kind of answer I ask for, spoken or written, long or short, in the office or away from it, and it needs no update unless I move."))
# garden notes that hold the request's words many times over, so the ranking puts them above the guidance note
TIMING = [dict(id=f"plot-timing-{i}", title=t, text=x, affinity_tags=HOME, timestamp=f"2026-10-{10 + i}") for i, (t, x) in enumerate([
    ("Timing of sowing", "Time the sowing: the time of day matters, sow at morning time, and the time after rain is the best time; note the date and the date of the last frost each time"),
    ("Timing of watering", "Watering time is early; the time between waterings, the time of year and the date of the dry spell set the time and the date of the next watering"),
    ("Timing of harvest", "Harvest time: pick on the date the packet gives, check the time of ripening every day and write the date and the time in the garden journal")], 1)]
MANY = ["sowing", "staking", "watering", "feeding", "pests", "harvest", "saving seed"]


def many_notes(c):
    return [dict(id=f"plot-{c['crop']}-m{i}", title=f"{c['crop'].capitalize()} {topic}", text=f"What I do about {topic} for the {c['crop']} plants in the bed: {c['garden']} ({topic})",
                 affinity_tags=HOME, timestamp=f"2026-07-{10 + i}") for i, topic in enumerate(MANY, 1)]


def case(c, kind, request, needed, allowed=(), fenced=(), busy=False, extra=(), max_pages=3, max_notes=5):
    return dict(id=f"focus-context-{kind}-{c['crop']}", kind=kind, source=SOURCE, heldout=bool(c.get("heldout")),
                args=dict(request=request, focus=FOCUS, scope=["team:mine"], notes=notes_for(c) + (BUSY if busy else []) + list(extra), max_notes=max_notes),
                expect=dict(needed=list(needed), allowed=list(allowed), fenced=list(fenced), max_pages=max_pages))


def build():
    cases = []
    for c in CROPS:
        crop = c["crop"]
        own = ["plot-overview", f"plot-{crop}-new", f"plot-{crop}-pick"]
        cases += [
            case(c, "named_word", f"what do my notes say about growing {crop} plants in the bed?", [f"plot-{crop}", f"plot-{crop}-pick"], allowed=ALLOWED_HOME + [f"plot-{crop}-new"], fenced=[f"neighbour-{crop}"]),
            case(c, "own_practice", "find something interesting about my gardening practice and then give your own insight", own, allowed=ALLOWED_HOME + [f"plot-{crop}"], fenced=[f"neighbour-{crop}"]),
            case(c, "fenced", f"{crop} plant bed notes: {c['garden']}", [f"plot-{crop}", f"plot-{crop}-pick"], allowed=ALLOWED_HOME + [f"plot-{crop}-new"], fenced=[f"neighbour-{crop}"]),
            case(c, "unrelated", "fix the failing build pipeline and rerun the checks", [], max_pages=1),
            case(c, "cross_focus", c["recipe"], [f"kitchen-{crop}"], allowed=["plot-overview"]),
        ]
        cases += [case(c, kind, request, [], busy=True, max_pages=1) for kind, request in TRIVIAL]
        cases += [case(c, f"trivial_guided_{w}", request, ["pref-time"], busy=True, extra=[GUIDANCE] + TIMING, max_pages=2)
                  for w, request in (("time", "What time is it?"), ("date", "What is the date today?"))]
        many = many_notes(c)
        cases.append(case(c, "many_relevant", f"tell me everything my notes say about growing {crop} plants in the bed", [f"plot-{crop}", f"plot-{crop}-pick", f"plot-{crop}-new"] + [m["id"] for m in many], allowed=ALLOWED_HOME,
                          fenced=[f"neighbour-{crop}"], extra=many, max_pages=4, max_notes=15))
    return cases + ranked_cases()


# ---- ranked reading of a large collection of goals and notes (kinds ``windowed``, ``rare_term``, ``representative_topics``): the slice is what the plan step decides, so a case carries it.
TODAY = "2026-11-13"
PROJECT = dict(id="proj", focus="project", home=["focus:project"])
WORLDS = [dict(tag="launch", topics=("webinar offer email", "mentorship landing page", "ambassador outreach"), rare="zapier export"),
          dict(tag="garden", topics=("tomato staking schedule", "bean trellis building", "herb pot rotation"), rare="mycorrhiza inoculant"),
          dict(tag="studio", topics=("album mixing session", "poster print run", "ticket presale page"), rare="stem separation"),
          dict(tag="clinic", topics=("intake form redesign", "reminder text wording", "room booking rules"), rare="hl7 interface", heldout=True)]


def goal(i, title, due, status, text="", scope=None):
    out = dict(id=i, title=title, text=text or title, due=due, status=status, affinity_tags=PROJECT["home"], timestamp=due)
    if scope:
        out["scope_tags"] = scope
    return out


def ranked_cases():
    cases = []
    for w in WORLDS:
        a, b, c = w["topics"]
        tag = w["tag"]
        done = [goal(f"{tag}-done-{i}", f"{a} step {i}", f"2026-09-{1 + i % 27:02d}", "done") for i in range(60)]
        future = [goal(f"{tag}-future-{i}", f"{b} item {i}", f"2026-12-{1 + i % 27:02d}", "open") for i in range(60)]
        overdue = [goal(f"{tag}-overdue-{i}", f"{t} blocked on a reply", f"2026-10-{5 + i:02d}", "open") for i, t in enumerate((a, b, c, a, c))]
        neighbour = [goal(f"{tag}-neighbour", f"{a} blocked on a reply", "2026-10-02", "open", scope=["team:neighbour"])]
        notes = done + future + overdue + neighbour
        cases.append(dict(id=f"focus-context-windowed-{tag}", kind="windowed", source=SOURCE, heldout=bool(w.get("heldout")),
                          args=dict(request="what is overdue and still open?", focus=PROJECT["focus"], scope=["team:mine"], notes=notes, max_notes=8,
                                    slice=dict(window_end="2026-11-12", statuses=["open"], order="soonest")),
                          expect=dict(needed=[g["id"] for g in overdue], allowed=[], fenced=[f"{tag}-neighbour"], max_pages=99, max_tokens=1500)))
        common = [dict(id=f"{tag}-c{i}", title=f"{a} update {i}", text=f"the {a} and the {b} went on as planned this week", affinity_tags=PROJECT["home"], timestamp="2026-10-10") for i in range(40)]
        rare = dict(id=f"{tag}-rare", title=f"{a} decision", text=f"we decided to use {w['rare']} for the {a}", affinity_tags=PROJECT["home"], timestamp="2026-10-11")
        cases.append(dict(id=f"focus-context-rare_term-{tag}", kind="rare_term", source=SOURCE, heldout=bool(w.get("heldout")),
                          args=dict(request=f"what did we decide about the {w['rare']} and the {a}?", focus=PROJECT["focus"], scope=["team:mine"], notes=common + [rare], max_notes=3),
                          expect=dict(needed=[rare["id"]], allowed=[c["id"] for c in common], fenced=[], max_pages=99, max_tokens=1500)))
        clusters = {}
        every = []
        for k, topic in enumerate((a, b, c)):
            ids = []
            for i in range(35):
                n = dict(id=f"{tag}-t{k}-{i}", title=f"{topic} note {i}", text=f"project status on the {topic}: week {1 + i % 9} progress and open points for the project", affinity_tags=PROJECT["home"],
                         timestamp=f"2026-{9 + i % 3:02d}-{1 + (i * 3) % 27:02d}")
                every.append(n)
                ids.append(n["id"])
            clusters[topic] = ids
        unrelated = [dict(id=f"{tag}-off-{i}", title=f"Printer toner {i}", text="order the toner and the paper for the office printer", affinity_tags=["focus:office"], timestamp="2026-10-01") for i in range(20)]
        cases.append(dict(id=f"focus-context-representative_topics-{tag}", kind="representative_topics", source=SOURCE, heldout=bool(w.get("heldout")),
                          args=dict(request="where does the project stand?", focus=PROJECT["focus"], scope=["team:mine"], notes=every + unrelated, max_notes=40, budget_tokens=400),
                          expect=dict(needed=[], cover=list(clusters.values()), allowed=[i for ids in clusters.values() for i in ids], fenced=[u["id"] for u in unrelated], max_pages=99, max_tokens=400)))
    return cases


if __name__ == "__main__":
    out = build()
    (HERE / "cases.json").write_text(json.dumps(out, indent=1) + "\n")
    print(f"{len(out)} cases")
