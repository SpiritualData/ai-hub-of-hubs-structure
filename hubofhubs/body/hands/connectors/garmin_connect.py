"""Garmin Connect (Personal API) connector: one person reads their own sleep and activity data with their own Personal API key.

Scope and limits, from Garmin's Personal API FAQ: the key is created by the person in Garmin Connect (Settings, Personal API Key, shown once,
expires after 30, 90, 180 days or one year). It is exchanged for an access token that lasts 24 hours; there are no refresh tokens, so the
exchange is repeated. The tier is for an individual reading their own data and is not for a service serving many end users; that case needs
the Garmin Connect Developer Program (Business).

Standard library only. Nothing is stored here: the caller passes the key in and receives normalized records. The key and the access token are
never written to an error message or a record.

Unverified until run against a real account (the build environment had no account): the token response field name (``access_token``, with the
raw body as a fallback), the Bearer header on data calls, and the sleep and activity field names used by ``normalize_sleep`` and
``normalize_activity``. The paths and query names come from Garmin's own client (connect-personal-api-python, Apache-2.0).
"""
from __future__ import annotations

import datetime as dt
import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Callable, Dict, List, Mapping, Optional, Tuple

TOKEN_URL = "https://personal.connectapi.garmin.com/personalapitoken-service/personal-api/personal-api-key/token"
API_BASE = "https://personal.connectapi.garmin.com"
SLEEP_SUMMARY_MAX_DAYS = 31   # the Personal API limits sleep queries to 31 days per request (third-party report, see the module docstring)

# transport(method, url, headers, body_bytes_or_None) -> (status_code, body_text)
Transport = Callable[[str, str, Mapping[str, str], Optional[bytes]], Tuple[int, str]]


class GarminError(RuntimeError):
    """A failed call. The message names the endpoint and status only; it never carries the key or the token."""


def _urllib_transport(method: str, url: str, headers: Mapping[str, str], body: Optional[bytes]) -> Tuple[int, str]:
    req = urllib.request.Request(url, data=body, headers=dict(headers), method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as err:
        return err.code, err.read().decode("utf-8", "replace")


def _day(value: Any) -> dt.date:
    if isinstance(value, dt.date):
        return value
    return dt.date.fromisoformat(str(value))


class GarminPersonalClient:
    """Reads one person's data. Build with that person's Personal API key; ``transport`` is replaceable so tests never reach the network."""

    def __init__(self, api_key: str, transport: Optional[Transport] = None, user_agent: str = "hub-garmin-connector/0.1"):
        if not api_key or not api_key.strip():
            raise ValueError("a Garmin Personal API key is required")
        self._key = api_key.strip()
        self._transport = transport or _urllib_transport
        self._user_agent = user_agent
        self._token: Optional[str] = None

    # --- auth -------------------------------------------------------------------------------------------------------------------

    def access_token(self) -> str:
        """Exchange the key for an access token (POST, ``Authorization: ApiKey <key>``). Cached until a call is refused."""
        if self._token is None:
            status, text = self._transport("POST", TOKEN_URL, {"Authorization": f"ApiKey {self._key}", "User-Agent": self._user_agent}, b"")
            if status != 200:
                raise GarminError(f"token exchange failed with HTTP {status}")
            self._token = _token_from(text)
        return self._token

    def _get(self, path: str, query: Mapping[str, Any]) -> Any:
        qs = urllib.parse.urlencode({k: v for k, v in query.items() if v is not None})
        url = f"{API_BASE}{path}" + (f"?{qs}" if qs else "")
        headers = {"Authorization": f"Bearer {self.access_token()}", "User-Agent": self._user_agent, "Accept": "application/json"}
        status, text = self._transport("GET", url, headers, None)
        if status == 401:
            self._token = None   # the token may have lapsed (24 hours); the next call exchanges again
        if status != 200:
            raise GarminError(f"GET {path} failed with HTTP {status}")
        return json.loads(text) if text.strip() else None

    # --- data (paths from the Garmin client; dates are YYYY-MM-DD) -------------------------------------------------------------

    def daily_sleep(self, day: Any) -> Any:
        return self._get("/sleep-service/sleep/dailySleep", {"date": _day(day).isoformat()})

    def sleep_summaries(self, start: Any, end: Any) -> Any:
        s, e = _day(start), _day(end)
        if e < s or (e - s).days + 1 > SLEEP_SUMMARY_MAX_DAYS:
            raise ValueError(f"sleep range must be 1 to {SLEEP_SUMMARY_MAX_DAYS} days, from start to end")
        return self._get("/sleep-service/sleep/dailySleepSummariesByDate", {"startDate": s.isoformat(), "endDate": e.isoformat()})

    def daily_summaries(self, start: Any, end: Any) -> Any:
        return self._get("/usersummary-service/v2/dailysummaries", {"startDate": _day(start).isoformat(), "endDate": _day(end).isoformat()})

    def activities(self, start: Any, end: Any, limit: int = 20) -> Any:
        return self._get("/activitylist-service/activities/search/activities",
                         {"start": 0, "limit": int(limit), "startDate": _day(start).isoformat(), "endDate": _day(end).isoformat()})


def _token_from(text: str) -> str:
    """The token response: a JSON object with ``access_token`` (assumed, unverified), else the raw body if it is a bare token."""
    body = (text or "").strip()
    if not body:
        raise GarminError("token exchange returned no token")
    try:
        parsed = json.loads(body)
    except ValueError:
        return body
    if isinstance(parsed, dict) and parsed.get("access_token"):
        return str(parsed["access_token"])
    if isinstance(parsed, str) and parsed:
        return parsed
    raise GarminError("token exchange response had no access_token field")


# --- normalization: what the consumer records, not Garmin's raw shape ----------------------------------------------------------------

def _seconds(value: Any) -> Optional[int]:
    return int(value) if isinstance(value, (int, float)) else None


def normalize_sleep(payload: Mapping[str, Any]) -> Dict[str, Any]:
    """One night from ``dailySleep``. Missing fields stay None (never zero): an unknown value must not read as no sleep."""
    d = payload.get("dailySleepDTO") or {}
    score = (((d.get("sleepScores") or {}).get("overall")) or {}).get("value")
    return {
        "kind": "sleep",
        "date": d.get("calendarDate"),
        "total_seconds": _seconds(d.get("sleepTimeSeconds")),
        "deep_seconds": _seconds(d.get("deepSleepSeconds")),
        "light_seconds": _seconds(d.get("lightSleepSeconds")),
        "rem_seconds": _seconds(d.get("remSleepSeconds")),
        "awake_seconds": _seconds(d.get("awakeSleepSeconds")),
        "score": int(score) if isinstance(score, (int, float)) else None,
    }


def normalize_activity(item: Mapping[str, Any]) -> Dict[str, Any]:
    """One row from the activity list. Duration is in seconds and distance in metres, as Garmin reports them."""
    type_key = ((item.get("activityType") or {}).get("typeKey")) or None
    start = item.get("startTimeLocal") or ""
    return {
        "kind": "activity",
        "activity_id": item.get("activityId"),
        "type": type_key,
        "started_at": start or None,
        "date": start[:10] if start else None,
        "duration_seconds": item.get("duration") if isinstance(item.get("duration"), (int, float)) else None,
        "distance_m": item.get("distance") if isinstance(item.get("distance"), (int, float)) else None,
        "calories": item.get("calories") if isinstance(item.get("calories"), (int, float)) else None,
    }


def sleep_records(client: GarminPersonalClient, start: Any, end: Any) -> List[Dict[str, Any]]:
    """Sleep for each night from start to end inclusive, one daily call per night (the single-day endpoint is the one used here)."""
    s, e = _day(start), _day(end)
    out: List[Dict[str, Any]] = []
    day = s
    while day <= e:
        payload = client.daily_sleep(day)
        if payload:
            out.append(normalize_sleep(payload))
        day += dt.timedelta(days=1)
    return out


def activity_records(client: GarminPersonalClient, start: Any, end: Any, limit: int = 20) -> List[Dict[str, Any]]:
    rows = client.activities(start, end, limit) or []
    return [normalize_activity(r) for r in rows if isinstance(r, Mapping)]
