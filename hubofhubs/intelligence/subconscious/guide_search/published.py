"""Which guide pages are open to the public right now, so a reply never points at one that is not.

The guide an assistant reads is often the copy beside the code, and the public site is published separately and can lag behind it. A model handed the
address of a page that is not up yet cites it, a link check then removes the 404, and the person gets a "Read more" that leads nowhere. So a page's address
is shown to the model only when the page answers."""
import re
import time
from concurrent.futures import Future, ThreadPoolExecutor, wait
from threading import Lock
from typing import Dict, Iterable, List, Tuple

NOT_PUBLISHED = "(not on the public guide yet: do not link it)"


def page_of(address: str) -> str:
    return address.split("#", 1)[0].rstrip("/")


class PublishedPages:
    """Asks the public site whether each page opens, beside the turn, and keeps the answer."""

    live_seconds = 3600.0
    timeout_seconds = 5.0       # of one check, which runs beside the turn
    wait_seconds = 0.5          # the longest a reply waits for the checks

    def __init__(self) -> None:
        self.answers: Dict[str, Tuple[float, bool]] = {}
        self.running: Dict[str, Future] = {}
        self.starting = Lock()
        self.pool = ThreadPoolExecutor(max_workers=8, thread_name_prefix="guide-page-check")

    def check_page(self, page: str) -> None:
        """Asks the public site once and keeps the answer. A check that could not be made keeps nothing."""
        import httpx
        try:
            self.answers[page] = (time.monotonic(), httpx.head(page, follow_redirects=True, timeout=self.timeout_seconds).status_code < 400)
        except httpx.HTTPError:
            pass
        finally:
            self.running.pop(page, None)

    def start(self, addresses: Iterable[str]) -> List[Future]:
        """Starts, without waiting, the check of every page with no answer from the last hour. The running checks are returned."""
        started = []
        for page in dict.fromkeys(page_of(address) for address in addresses):
            known = self.answers.get(page)
            if known and time.monotonic() - known[0] < self.live_seconds:
                continue
            with self.starting:
                check = self.running.get(page)
                if check is None:
                    check = self.running[page] = Future()
                    self.pool.submit(self._finish, page, check)
            started.append(check)
        return started

    def _finish(self, page: str, check: Future) -> None:
        try:
            self.check_page(page)
        finally:
            check.set_result(None)

    def closed(self, addresses: Iterable[str]) -> frozenset:
        """The pages that do not open. An answer older than an hour is used while it is asked again; a page never asked about is waited for
        briefly and counts as open when the site is slow: a link check still looks at what is sent."""
        pages = {page_of(address) for address in addresses}
        self.start(pages)
        unknown = [check for page in pages if page not in self.answers and (check := self.running.get(page))]
        if unknown:
            wait(unknown, timeout=self.wait_seconds)
        return frozenset(page for page in pages if page in self.answers and not self.answers[page][1])

    def live_links_only(self, text: str, root: str) -> str:
        """``text`` with every address under ``root`` of an unpublished page taken out: a markdown link keeps its label, a bare address becomes a short note."""
        if not root.startswith(("http://", "https://")):
            return text
        address = re.escape(root) + r"[^\s)\]]*"
        closed = self.closed(re.findall(address, text or ""))
        if not closed:
            return text
        text = re.sub(rf"\[([^\]\n]*)\]\(({address})\)", lambda m: m.group(1) if page_of(m.group(2)) in closed else m.group(0), text)
        return re.sub(address, lambda m: NOT_PUBLISHED if page_of(m.group(0)) in closed else m.group(0), text)


#: The pages of this process: one answer about a page serves every turn.
PUBLISHED_PAGES = PublishedPages()
