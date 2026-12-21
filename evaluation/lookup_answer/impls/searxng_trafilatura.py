"""SearXNG (self-hosted metasearch, AGPL-3.0) for hits, the hub's page fetcher, trafilatura (Apache-2.0) for the main text, one model call. Needs a SearXNG instance
(SEARXNG_URL, default http://127.0.0.1:8888) and the ``pages`` and ``web`` extras."""
from hubofhubs.world.tools.web_search import page_extract  # noqa: F401  (the hub's fetch and extraction code this arm measures)
from lookup_answer.pipeline import make

PAID = True


def build(meter, tier=None):
    return make(meter, tier, "trafilatura")
