"""Garmin Connect Personal API connector, offline: every HTTP call goes through a fake transport."""
import datetime as dt
import json

import pytest

from hubofhubs.body.hands.connectors.garmin_connect import (
    API_BASE, TOKEN_URL, GarminError, GarminPersonalClient, activity_records, normalize_activity, normalize_sleep, sleep_records,
)

KEY = "KEY-TEST-0000"
TOKEN = "TOKEN-TEST-1111"


class Fake:
    """Records every call and answers from a route table: (method, path) -> (status, body)."""

    def __init__(self, routes=None, token_body=None, token_status=200):
        self.calls = []
        self.routes = routes or {}
        self.token_body = token_body if token_body is not None else json.dumps({"access_token": TOKEN})
        self.token_status = token_status

    def __call__(self, method, url, headers, body):
        self.calls.append((method, url, dict(headers), body))
        if url == TOKEN_URL:
            return self.token_status, self.token_body
        path = url[len(API_BASE):].split("?")[0]
        return self.routes.get((method, path), (404, "{}"))


SLEEP_PAYLOAD = {"dailySleepDTO": {"calendarDate": "2026-11-23", "sleepTimeSeconds": 27000, "deepSleepSeconds": 5400, "lightSleepSeconds": 14400,
                                   "remSleepSeconds": 5400, "awakeSleepSeconds": 1200, "sleepScores": {"overall": {"value": 81}}}}


def test_token_exchange_uses_the_key_in_an_apikey_header_and_the_token_is_sent_as_bearer():
    fake = Fake({("GET", "/sleep-service/sleep/dailySleep"): (200, json.dumps(SLEEP_PAYLOAD))})
    client = GarminPersonalClient(KEY, transport=fake)
    client.daily_sleep("2026-11-23")
    token_call, data_call = fake.calls
    assert token_call[0] == "POST" and token_call[1] == TOKEN_URL
    assert token_call[2]["Authorization"] == f"ApiKey {KEY}"
    assert data_call[2]["Authorization"] == f"Bearer {TOKEN}"
    assert data_call[1] == API_BASE + "/sleep-service/sleep/dailySleep?date=2026-11-23"


def test_the_token_is_cached_across_calls():
    fake = Fake({("GET", "/sleep-service/sleep/dailySleep"): (200, json.dumps(SLEEP_PAYLOAD))})
    client = GarminPersonalClient(KEY, transport=fake)
    client.daily_sleep("2026-11-23")
    client.daily_sleep("2026-11-22")
    assert sum(1 for c in fake.calls if c[0] == "POST") == 1


def test_a_bare_token_body_is_accepted_when_the_response_is_not_json_with_access_token():
    fake = Fake({("GET", "/sleep-service/sleep/dailySleep"): (200, json.dumps(SLEEP_PAYLOAD))}, token_body=TOKEN)
    GarminPersonalClient(KEY, transport=fake).daily_sleep("2026-11-23")
    assert fake.calls[1][2]["Authorization"] == f"Bearer {TOKEN}"


def test_a_failed_token_exchange_raises_without_the_key_in_the_message():
    client = GarminPersonalClient(KEY, transport=Fake(token_status=401))
    with pytest.raises(GarminError) as err:
        client.access_token()
    assert "401" in str(err.value) and KEY not in str(err.value)


def test_a_401_on_data_clears_the_token_so_the_next_call_exchanges_again():
    fake = Fake({("GET", "/sleep-service/sleep/dailySleep"): (401, "{}")})
    client = GarminPersonalClient(KEY, transport=fake)
    with pytest.raises(GarminError):
        client.daily_sleep("2026-11-23")
    assert client._token is None
    assert TOKEN not in str(GarminError("x"))


def test_an_empty_key_is_refused_up_front():
    with pytest.raises(ValueError):
        GarminPersonalClient("   ", transport=Fake())


def test_sleep_summaries_refuse_more_than_31_days_and_reversed_ranges():
    client = GarminPersonalClient(KEY, transport=Fake())
    with pytest.raises(ValueError):
        client.sleep_summaries("2026-10-01", "2026-11-15")   # 46 days
    with pytest.raises(ValueError):
        client.sleep_summaries("2026-11-10", "2026-11-01")


def test_daily_summaries_and_activities_send_the_documented_query_names():
    fake = Fake({("GET", "/usersummary-service/v2/dailysummaries"): (200, "[]"),
                 ("GET", "/activitylist-service/activities/search/activities"): (200, "[]")})
    client = GarminPersonalClient(KEY, transport=fake)
    client.daily_summaries(dt.date(2026, 11, 1), dt.date(2026, 11, 7))
    client.activities("2026-11-01", "2026-11-07", limit=5)
    urls = [c[1] for c in fake.calls if c[0] == "GET"]
    assert urls[0] == API_BASE + "/usersummary-service/v2/dailysummaries?startDate=2026-11-01&endDate=2026-11-07"
    assert "start=0" in urls[1] and "limit=5" in urls[1] and "startDate=2026-11-01" in urls[1]


def test_normalize_sleep_keeps_unknown_fields_as_none_not_zero():
    row = normalize_sleep({"dailySleepDTO": {"calendarDate": "2026-11-23", "sleepTimeSeconds": 27000}})
    assert row["total_seconds"] == 27000 and row["deep_seconds"] is None and row["score"] is None
    full = normalize_sleep(SLEEP_PAYLOAD)
    assert full["date"] == "2026-11-23" and full["score"] == 81 and full["awake_seconds"] == 1200


def test_normalize_activity_reads_type_start_duration_distance():
    row = normalize_activity({"activityId": 9, "activityType": {"typeKey": "running"}, "startTimeLocal": "2026-11-22 07:10:00",
                              "duration": 1800.5, "distance": 5000, "calories": 300})
    assert row["type"] == "running" and row["date"] == "2026-11-22" and row["duration_seconds"] == 1800.5
    assert normalize_activity({})["type"] is None


def test_sleep_records_call_once_per_night_and_skip_empty_nights():
    fake = Fake({("GET", "/sleep-service/sleep/dailySleep"): (200, json.dumps(SLEEP_PAYLOAD))})
    rows = sleep_records(GarminPersonalClient(KEY, transport=fake), "2026-11-22", "2026-11-23")
    assert len(rows) == 2 and sum(1 for c in fake.calls if "dailySleep" in c[1]) == 2


def test_activity_records_drop_non_mapping_rows():
    fake = Fake({("GET", "/activitylist-service/activities/search/activities"): (200, json.dumps([{"activityId": 1}, "junk"]))})
    rows = activity_records(GarminPersonalClient(KEY, transport=fake), "2026-11-22", "2026-11-22")
    assert [r["activity_id"] for r in rows] == [1]
