"""The record of one decision: what is chosen, why it stands, what came of it and what was dropped. Each change makes a new record."""
import dataclasses
from typing import Any, Mapping, Optional

from hubofhubs.consciousness.judgment_calls.next_focus.types import Choice, Done, Dropped, Look, Option, Record


def record_of(data: Any) -> Record:
    """A record as saved (``dataclasses.asdict``) read back into its types."""
    if data is None or isinstance(data, Record):
        return data or Record()
    held = dict(data)
    held["options"] = tuple(Option(**{**o, "also": tuple(o.get("also") or ())}) for o in held.get("options") or ())
    held["choice"] = Choice(**held["choice"]) if held.get("choice") else None
    held["dropped"] = tuple(Dropped(**d) for d in held.get("dropped") or ())
    held["looked_back"] = tuple(Look(**r) for r in held.get("looked_back") or ())
    return Record(**held)


def option_of(record: Record, option_id: str) -> Optional[Option]:
    """The option of this id, or None."""
    return next((o for o in record.options if o.id == option_id), None)


def day(moment: Any) -> str:
    """The day of a moment in words."""
    return str(moment or "")[:10] or "an earlier day"


def current_of(record: Record) -> Optional[Option]:
    """What was chosen, or else what was recommended."""
    return option_of(record, record.choice.option_id if record.choice else record.recommended)


def why_of(record: Record) -> str:
    """Why the choice or the recommendation stands, in words, from the record alone."""
    one, choice = current_of(record), record.choice
    if one is None:
        return ""
    if choice is None:
        return f"\"{one.text}\" was recommended: {record.reason}".strip()
    who = "You chose" if choice.by == "owner" else "Within the limits you set, AI chose"
    in_words = f", in your words \"{choice.words}\"" if choice.words else ""
    return f"{who} \"{one.text}\" on {day(choice.at)}{in_words}. {choice.reason}".strip()


def ended_because(record: Record) -> str:
    """Why what stands no longer can, as far as the record itself says; "" when it can."""
    one = current_of(record)
    if record.choice and not record.choice.holds:
        return record.choice.ended
    if one is not None and any(d.option_id == one.id for d in record.dropped):
        return "that way was dropped"
    return ""


def ended(choice: Optional[Choice], why: str) -> Optional[Choice]:
    """The choice, no longer holding."""
    return dataclasses.replace(choice, holds=False, ended=why) if choice else None


def looked_back(record: Record, worked: Optional[bool] = None, right: Optional[bool] = None, words: str = "", now: str = "") -> Done:
    """Did it work, and was it the right choice. One that did not work but was right stays, and another way of it is looked for; a wrong one is opened again."""
    choice = record.choice
    if choice is None:
        return Done(False, record, "nothing was chosen, so there is nothing to look back at", next="choose")
    look = Look(choice.option_id, choice.option_id == record.recommended, worked, right, words, now)
    record = dataclasses.replace(record, looked_back=(*record.looked_back, look))
    if right is False:
        return Done(True, dataclasses.replace(record, choice=ended(choice, words or "you found it was not the right choice")), next="choose_again")
    return Done(True, record, next="try_another_way_of_it" if worked is False else "keep" if worked else "look_again_later")


def proved(record: Record) -> str:
    """How often the recommendation proved right, as "right of judged"."""
    judged = [r for r in record.looked_back if r.was_recommended and r.right is not None]
    return f"{sum(1 for r in judged if r.right)} of {len(judged)}"


def dropped_way(record: Record, option_id: str, tried: str, over: str, brings_back: str, now: str = "") -> Done:
    """A way is dropped only with what was tried, over which range, and what would bring it back."""
    one = option_of(record, option_id)
    missing = [name for name, value in (("what was tried", tried), ("over which range", over), ("what would bring it back", brings_back)) if not str(value or "").strip()]
    if one is None or missing:
        return Done(False, record, "no such option in this record" if one is None else "before this way is dropped, say " + ", ".join(missing))
    record = dataclasses.replace(record, dropped=(*record.dropped, Dropped(option_id, one.text, tried, over, brings_back, now)))
    if record.choice and record.choice.option_id == option_id:
        record = dataclasses.replace(record, choice=ended(record.choice, f"that way was dropped after {tried}"))
    return Done(True, record)


def line_of_reason(record: Record) -> list:
    """Why the last choice was made, as a line later comparing is told."""
    one, choice = current_of(record), record.choice
    if choice is None or one is None or not choice.reason:
        return []
    return [f"Why \"{one.text}\" was chosen before ({'their own reason' if choice.reason_by == 'owner' else 'worked out by AI'}): {choice.reason}"]


def lines_of_dropped(record: Record) -> list:
    """What was dropped, as lines a question is told."""
    return [f"Already tried and dropped: {d.text} (tried {d.tried}, over {d.over})" for d in record.dropped]


def options_known(record: Record) -> set:
    """The ids of every option the record holds, in any of its words."""
    from hubofhubs.consciousness.judgment_calls.next_focus.options import option
    return {o.id for o in record.options} | {option(t).id for o in record.options for t in o.also}
