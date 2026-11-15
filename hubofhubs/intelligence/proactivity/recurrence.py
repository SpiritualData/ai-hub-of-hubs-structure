"""When recurring work next happens: a calendar rule for daily, weekly, monthly, quarterly and yearly work, and the next time anything is due.

A ``Recurrence`` is the richer sibling of a ``Window``: one occasion per period on the day its rule picks, opening at ``run_time`` on the local clock
of ``time_zone`` and closing ``grace_minutes`` later. ``cadence`` is ``daily``, ``weekly``, ``monthly``, ``quarterly`` or ``yearly`` and ``on`` says
which day of the period:

- weekly: ``days`` (``mon`` to ``sun``; empty is every day).
- monthly: ``{"month_day": 1..31}`` (a month shorter than the number runs on its last day, never skipped), ``{"month_day": "last"}`` or
  ``{"nth": 1|2|3|4|"last", "weekday": "mon".."sun"}`` ("first Sunday", "last Friday").
- quarterly: the monthly shapes, plus ``start_month`` 1 to 3 (which month of each quarter, default 1: January, April, July, October).
- yearly: the monthly shapes, plus ``month`` 1 to 12.

``next_due(schedule, now, count)`` is the time the hub's Proactivity answers "when next" with, for any schedule it can answer "is it due" for: a
``recurrence``, a ``window``, or a bare ``cadence`` (the start of its next calendar period in its ``zone``). Standard library only."""
import calendar
from dataclasses import dataclass, field
from datetime import date, datetime, time, timedelta, timezone
from typing import Any, List, Mapping, Optional, Union

from hubofhubs.intelligence.proactivity.window import DAYS, zone_of

CADENCES = ("daily", "weekly", "monthly", "quarterly", "yearly")
NTH = (1, 2, 3, 4, "last")


def day_name(raw: Any) -> str:
    name = str(raw).strip().lower()[:3]
    if name not in DAYS:
        raise ValueError(f"a weekday must be one of {DAYS}, got {raw!r}")
    return name


@dataclass(frozen=True)
class Recurrence:
    cadence: str = "daily"
    days: tuple = ()
    on: Mapping[str, Any] = field(default_factory=dict)
    run_time: str = "09:00"
    time_zone: str = ""
    grace_minutes: int = 60

    def __post_init__(self):
        cadence = str(self.cadence).strip().lower()
        if cadence not in CADENCES:
            raise ValueError(f"cadence must be one of {CADENCES}, got {self.cadence!r}")
        object.__setattr__(self, "cadence", cadence)
        object.__setattr__(self, "days", tuple(day_name(d) for d in self.days))
        time.fromisoformat(self.run_time)
        if int(self.grace_minutes) < 0:
            raise ValueError("grace_minutes cannot be negative")
        on = dict(self.on or {})
        if cadence in ("monthly", "quarterly", "yearly") and on:
            if "nth" in on:
                if on["nth"] not in NTH:
                    raise ValueError(f"nth must be one of {NTH}, got {on['nth']!r}")
                day_name(on.get("weekday"))
            elif "month_day" in on:
                if on["month_day"] != "last" and not 1 <= int(on["month_day"]) <= 31:
                    raise ValueError(f"month_day must be 1 to 31 or 'last', got {on['month_day']!r}")
            else:
                raise ValueError("on must carry month_day, or nth with weekday")
        object.__setattr__(self, "on", on)

    @classmethod
    def of(cls, raw: Union["Recurrence", Mapping[str, Any]]) -> "Recurrence":
        if isinstance(raw, Recurrence):
            return raw
        known = {k: raw[k] for k in ("cadence", "days", "on", "run_time", "time_zone", "grace_minutes") if k in raw}
        return cls(**known)

    def keeps(self, day: date) -> bool:
        """Whether ``day`` is the day of its period that the rule picks."""
        if self.cadence == "daily":
            return True
        if self.cadence == "weekly":
            return not self.days or DAYS[day.weekday()] in self.days
        month = int(self.on.get("month", 1)) if self.cadence == "yearly" else None
        if self.cadence == "yearly" and day.month != month:
            return False
        if self.cadence == "quarterly" and (day.month - 1) % 3 != int(self.on.get("start_month", 1)) - 1:
            return False
        last = calendar.monthrange(day.year, day.month)[1]
        if "nth" in self.on:
            if DAYS[day.weekday()] != day_name(self.on["weekday"]):
                return False
            nth = self.on["nth"]
            return day.day + 7 > last if nth == "last" else (day.day - 1) // 7 + 1 == int(nth)
        wanted = self.on.get("month_day", 1)
        return day.day == (last if wanted == "last" else min(int(wanted), last))

    def opens(self, day: date) -> datetime:
        return datetime.combine(day, time.fromisoformat(self.run_time), tzinfo=zone_of(self.time_zone)).astimezone(timezone.utc)

    def latest_start(self, now: datetime) -> Optional[datetime]:
        """The last moment at or before ``now`` when an occasion opened, or None when none opened within the grace window and a day before."""
        today = now.astimezone(zone_of(self.time_zone)).date()
        for back in range(0, int(self.grace_minutes) // 1440 + 2):
            day = today - timedelta(days=back)
            if self.keeps(day) and self.opens(day) <= now:
                return self.opens(day)
        return None

    def is_due(self, last_run: Optional[datetime], now: datetime) -> bool:
        opened = self.latest_start(now)
        if opened is None or now - opened > timedelta(minutes=int(self.grace_minutes)):
            return False
        return last_run is None or last_run < opened

    def next_starts(self, now: datetime, count: int = 1) -> List[datetime]:
        """The next ``count`` moments an occasion opens, strictly after ``now`` (UTC)."""
        out: List[datetime] = []
        day = now.astimezone(zone_of(self.time_zone)).date()
        for _ in range(366 * 12):
            if len(out) >= count:
                break
            if self.keeps(day) and self.opens(day) > now:
                out.append(self.opens(day))
            day += timedelta(days=1)
        return out


def parse_moment(raw: Any) -> datetime:
    try:
        moment = datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
    except ValueError:
        return datetime.now(timezone.utc)
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)


def next_due(schedule: Mapping[str, Any], now: str = "", count: int = 1) -> List[str]:
    """The next ``count`` times the schedule becomes due after ``now`` (ISO, UTC), in order.

    A ``recurrence`` and a ``window`` open at their ``run_time`` on the days they keep. A bare ``cadence`` becomes due at the start of its next
    calendar period in its ``zone`` (daily: the next local midnight; weekly: the next Monday; monthly: the first of the next month). A schedule
    that is only a run request, or only events, has no time and answers an empty list."""
    moment = parse_moment(now) if now else datetime.now(timezone.utc)
    if schedule.get("recurrence") is not None:
        starts = Recurrence.of(schedule["recurrence"]).next_starts(moment, count)
    elif schedule.get("window") is not None:
        window = dict(schedule["window"])
        starts = Recurrence(cadence="weekly", days=tuple(window.get("days") or DAYS), run_time=window.get("run_time", "09:00"),
                            time_zone=window.get("time_zone", ""), grace_minutes=int(window.get("grace_minutes", 60))).next_starts(moment, count)
    elif schedule.get("cadence") and not schedule.get("reactive"):
        zone = zone_of(str(schedule.get("zone") or ""))
        cadence = str(schedule["cadence"]).lower()
        start = moment.astimezone(zone).date()
        starts = []
        while len(starts) < count:
            if cadence == "daily":
                start += timedelta(days=1)
            elif cadence == "monthly":
                start = (start.replace(day=1) + timedelta(days=32)).replace(day=1)
            else:
                start += timedelta(days=7 - start.weekday())
            starts.append(datetime.combine(start, time(0), tzinfo=zone).astimezone(timezone.utc))
    else:
        starts = []
    return [s.strftime("%Y-%m-%dT%H:%M:%SZ") for s in starts]
