"""On which of the last days something was logged in a person's log or habit, counted by code.

A reply about how a habit is going rests on these three facts, and a model that counts them from a list of entries gets them wrong (three days read as two, a target of five days a week
read as seven). A read of such entries carries this line, so the reply quotes it. Standard library only."""
from __future__ import annotations

from datetime import date, timedelta
from typing import Iterable

WINDOW_DAYS = 7


def said(day: date) -> str:
    return f"{day.strftime('%a')} {day.day} {day.strftime('%b')}"


def logged_days_line(days: Iterable[str], today: date, window: int = WINDOW_DAYS) -> str:
    """The line for ``days`` (``YYYY-MM-DD``, any order, repeats and unreadable ones ignored); "" when none can be read. A day after today is left out."""
    seen = set()
    for value in days:
        try:
            seen.add(date.fromisoformat(str(value)[:10]))
        except ValueError:
            continue
    seen = sorted(day for day in seen if day <= today)
    if not seen:
        return ""
    first = today - timedelta(days=window - 1)
    recent = [day for day in seen if day >= first]
    named = f"on {len(recent)} of them ({', '.join(said(day) for day in recent)})" if recent else "on none of them"
    ago = (today - seen[-1]).days
    last = "today" if ago == 0 else "yesterday, nothing yet today" if ago == 1 else f"{ago} days ago, nothing logged since"
    return f"How often lately, counted by code (no total): the last {window} days are {said(first)} to {said(today)}; logged {named}. The last one is {said(seen[-1])}, {last}."
