"""A link to a guide page that is not published yet is taken out before a model reads it."""
import threading

import httpx

from hubofhubs.api import PublishedPages

ORIGIN = "https://guide.example.com"


def known(pages, closed):
    published = PublishedPages()
    published.answers = {f"{ORIGIN}{page}": (__import__("time").monotonic(), page != closed) for page in pages}
    return published


def test_an_unpublished_page_loses_its_link_and_a_published_one_keeps_it():
    published = known(("/guide/calendar", "/reference/plans", "/guide"), closed="/guide/calendar")
    text = f"Guide page: {ORIGIN}/guide/calendar#connect\nSee [Calendar]({ORIGIN}/guide/calendar) and [Plans]({ORIGIN}/reference/plans)."
    out = published.live_links_only(text, ORIGIN)
    assert "guide/calendar" not in out and "not on the public guide yet" in out
    assert "See Calendar and" in out and f"[Plans]({ORIGIN}/reference/plans)" in out


def test_a_page_is_checked_once_an_hour_and_a_failed_check_keeps_the_link(monkeypatch):
    calls = []

    class Reply:
        status_code = 404

    published = PublishedPages()
    monkeypatch.setattr(httpx, "head", lambda page, **kwargs: calls.append(page) or Reply())
    assert published.closed([f"{ORIGIN}/a#x", f"{ORIGIN}/a#y"]) == {f"{ORIGIN}/a"}
    published.closed([f"{ORIGIN}/a"])
    assert calls == [f"{ORIGIN}/a"]

    def down(page, **kwargs):
        raise httpx.ConnectError("down")
    monkeypatch.setattr(httpx, "head", down)
    assert published.closed([f"{ORIGIN}/b"]) == frozenset()


def test_a_slow_site_does_not_hold_the_reply_and_an_old_answer_is_used_while_it_is_asked_again(monkeypatch):
    import time
    from concurrent.futures import wait
    release = threading.Event()

    class Reply:
        status_code = 200

    published = PublishedPages()
    published.wait_seconds = 0.05
    published.answers = {f"{ORIGIN}/old": (time.monotonic() - 2 * published.live_seconds, False)}
    monkeypatch.setattr(httpx, "head", lambda page, **kwargs: release.wait(5) and Reply())
    began = time.monotonic()
    assert published.closed([f"{ORIGIN}/new", f"{ORIGIN}/old"]) == {f"{ORIGIN}/old"}
    assert time.monotonic() - began < 1
    checks = list(published.running.values())
    release.set()
    wait(checks, timeout=5)
    assert published.closed([f"{ORIGIN}/new", f"{ORIGIN}/old"]) == frozenset()
