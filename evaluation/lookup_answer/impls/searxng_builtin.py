"""The same as searxng_trafilatura but with the hub's stdlib extractor (the fallback it uses when trafilatura is absent): isolates what the extractor adds."""
from hubofhubs.world.tools.web_search import page_extract  # noqa: F401  (the hub's fetch and extraction code this arm measures)
from lookup_answer.pipeline import make

PAID = True


def build(meter, tier=None):
    return make(meter, tier, "builtin")
