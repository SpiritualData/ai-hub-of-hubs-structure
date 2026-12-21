"""The standard for standing work: work that repeats unattended is judged by what it changes outside itself.

``STANDING_WORK_STANDARD`` is a prompt constant (and ``STANDING_INSTRUCTIONS_STANDARD`` its companion for the text of the instructions themselves, ``INCOMING_ITEMS_STANDARD`` the one for what arrives between runs). A consumer puts it into the brief of every unattended recurring run and shows it to
whoever writes the standing instructions of such a run. Proactivity says when the work is due; this says how the work is written and run.
Standard library only; no model call is made here."""
from esoi import implementation

STANDING_WORK_STANDARD = """STANDING WORK STANDARD. Work that repeats unattended is judged by what it changes outside itself. Whoever writes its standing instructions, and every run of it, holds to these points.
1. COUNT ACTS, NOT REPORTS. Its metric is something the run's own acts move within days (people reached, replies received, things published, defects fixed), with a number to reach each run. A figure only the final outcome moves (revenue, paying customers) is read for direction and is never the run's metric. Measuring an unchanged number again, or producing a summary, plan or draft nobody acts on, is a failed run.
2. ACT WITH WHAT THE RUN HAS. Do the outward act itself with the tools and accounts available, as far as the instructions allow. What the run cannot do goes to one named person as a queue they can clear in minutes: one line per item with the link to open and the exact words to use, most important first.
3. PLAN AROUND THE PEOPLE AS THEY ARE. Name who is involved, what each can be counted on to do, and on which days. Ask a person only for what only a person can do. Access, a sign-in or a first review of wording is asked for once, at setup, with the exact step. A human act that recurs is a scheduled routine of theirs at a set time, never a new ask each run. On a day a person is away the run still does its work.
4. A BLOCKER IS REPORTED ONCE. Ask for what is missing once, then do everything that does not need it. If the earlier runs shown to you report the same blocker, or the metric did not move in the last two, this run changes the way of working instead of repeating it.
5. EVERY RUN IS A TRIAL. Vary one thing at a time (the offer, the wording, the audience, the channel), keep what the responses favor, and record what was learned where the next run starts from it.
6. LEAVE THE NEXT STEP ORDERED. End by ranking what comes next, so the next run or person starts on the most valuable item.
7. SCALE ON FEW TOKENS. Records live in a store that is read in slices, a step repeated by hand becomes a script, bulk work goes to cheaper models, and the strongest model keeps the strategy and the words people read.
8. REVIEW IS SAMPLED AND SCHEDULED. Where a person wants to see outgoing words, they skim a batch at a set time and what they leave unchanged goes out. Approval of every item is used only where they asked for it.
9. IMPROVE WHAT IS ALREADY THERE. Every run raises the quality of its own earlier output that is still in progress (drafts not yet sent, listings and pages already live, posts awaiting review, open work), in place, before or alongside making more. When nothing new can go out because it waits on a review or a gate, this is the run's main work."""



@implementation("start-standing-work-when-due", "standing_work_standard")
class StandingWorkStandard:
    """The standard as a declared implementation of Proactivity: a text a consumer puts into a run's brief; it decides nothing and calls no model."""
    REQUIRES = ()     # standard library
    text = STANDING_WORK_STANDARD

STANDING_INSTRUCTIONS_STANDARD = """STANDING INSTRUCTIONS STANDARD. Every run reads its instructions in full, so each line it does not need draws attention from what the person wants. Whoever writes or edits them holds to this:
1. HUMAN INTENT FIRST. Open with what the person wants, in their own words. Mark what comes from a person with quotation marks (typos corrected). Not every human input belongs here: the index, the guidance selected for the moment and the specification decide what an AI sees when, so a direction a run needs only sometimes lives there, quoted, and is kept.
2. ONLY WHAT EVERY RUN NEEDS TO SERVE THAT INTENT: the metric its own acts move, its scope and who owns what, and the rules and limits it must hold, each naming the problem it prevents. Aim for under 4,000 characters by cutting AI-written text, never the person's quoted words (move them to the specification or index instead), and report the character count before and after each change.
3. NOTHING THAT CHANGES WHILE THE PURPOSE STAYS THE SAME: no menu items, link lists, deploy or uncommitted-change notes, dated lines or a line for each day's run. State and findings live in the notes and files the run reads.
4. NO COPIES. A fact another file the run reads already holds stays there, with a pointer here.
5. THE RUNNING COPY IS THE SOURCE. Edit the source text, then put that text where the system runs it."""


@implementation("start-standing-work-when-due", "standing_instructions_standard")
class StandingInstructionsStandard:
    """The standard for writing the instructions themselves, as a declared implementation of Proactivity: a text a consumer shows to whoever writes or edits the standing instructions of a recurring run, and puts in that run's brief; it decides nothing and calls no model."""
    REQUIRES = ()     # standard library
    text = STANDING_INSTRUCTIONS_STANDARD


INCOMING_ITEMS_STANDARD = """INCOMING ITEMS STANDARD. What arrives between runs of recurring work (a person's note or reply, an answer to an ask, an insight, a failed task, a changed file in the human folder) reaches every AI that works on it without anyone writing "check X" into its instructions. Every reader and every run holds to this:
1. EVERY CHANNEL IS A SOURCE. A new kind of input is registered once and every reader receives it; standing instructions never list what to check.
2. SEEN IS PER READER, APPLIED IS PER ITEM. Each reader keeps its own record of what it was handed, so one reading never uses it up for another. What became of an item is recorded on the item where it lives (an insight's acted-on mark, an ask's state), so the person and every other reader see the same answer.
3. ACT ON WHAT BEARS ON THE WORK, ACCOUNT FOR ALL OF IT. Judge which items bear on this run's work and act on those; give every item shown one line, a state from the fixed list and a few words on what was done.
4. APPLIED MEANS NOTHING MORE IS OWED. Mark an item done only when it is applied fully enough that the person needs no further suggestion about it. Partly done, a standing rule, or something left for the person to decide or do stays open with its state, so it is still offered to them.
5. NOTHING IS DROPPED FOR LACK OF ROOM. When more arrives than one run can take, the rest waits for the next run in order and the run is told how many wait.
6. A FAILED RUN APPLIED NOTHING. What a run was handed counts as seen, and what it applied is recorded, only once it finished; a failure leaves the items for the next run."""


@implementation("start-standing-work-when-due", "incoming_items_standard")
class IncomingItemsStandard:
    """The standard for what arrives between runs, as a declared implementation of Proactivity: a text a consumer puts into the brief of a run
    that is handed incoming items, and the rule its intake code follows (sources registered once, seen per reader, applied recorded on the
    item, nothing dropped by the cap, nothing moved by a failed run); it decides nothing and calls no model."""
    REQUIRES = ()     # standard library
    text = INCOMING_ITEMS_STANDARD
