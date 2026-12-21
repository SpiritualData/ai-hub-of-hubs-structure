"""The standard for standing work: work that repeats unattended is judged by what it changes outside itself.

``STANDING_WORK_STANDARD`` is a prompt constant (and ``STANDING_INSTRUCTIONS_STANDARD`` its companion for the text of the instructions themselves, ``INCOMING_ITEMS_STANDARD`` the one for what arrives between runs). A consumer puts it into the brief of every unattended recurring run and shows it to
whoever writes the standing instructions of such a run. Proactivity says when the work is due; this says how the work is written and run.
Standard library only; no model call is made here."""
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text
from esoi import implementation

STANDING_WORK_STANDARD = brief_text("standing_work_standard")



@implementation("start-standing-work-when-due", "standing_work_standard")
class StandingWorkStandard:
    """The standard as a declared implementation of Proactivity: a text a consumer puts into a run's brief; it decides nothing and calls no model."""
    REQUIRES = ()     # standard library
    text = STANDING_WORK_STANDARD

STANDING_INSTRUCTIONS_STANDARD = brief_text("standing_instructions_standard")


@implementation("start-standing-work-when-due", "standing_instructions_standard")
class StandingInstructionsStandard:
    """The standard for writing the instructions themselves, as a declared implementation of Proactivity: a text a consumer shows to whoever writes or edits the standing instructions of a recurring run, and puts in that run's brief; it decides nothing and calls no model."""
    REQUIRES = ()     # standard library
    text = STANDING_INSTRUCTIONS_STANDARD


INCOMING_ITEMS_STANDARD = brief_text("incoming_items_standard")


@implementation("start-standing-work-when-due", "incoming_items_standard")
class IncomingItemsStandard:
    """The standard for what arrives between runs, as a declared implementation of Proactivity: a text a consumer puts into the brief of a run
    that is handed incoming items, and the rule its intake code follows (sources registered once, seen per reader, applied recorded on the
    item, nothing dropped by the cap, nothing moved by a failed run); it decides nothing and calls no model."""
    REQUIRES = ()     # standard library
    text = INCOMING_ITEMS_STANDARD
