"""Search, read, answer in the hub's own parts: SearXNG hits, the hub's page fetcher, one extractor, the hub's passage selector, one model call on the tier."""
import os

from file_edit_goals.score import claude_provider, tier_of
from lookup_answer.score import QUESTION_PROMPT, parse_reply

PAGES = 3
BUDGET_TOKENS = 1500


def make(meter, tier, extractor):
    from hubofhubs.world.tools.web_search import page_extract
    from hubofhubs.world.tools.web_search.backends import SearxngBackend
    from hubofhubs.world.tools.web_search.fetch import default_page_fetcher
    tier = tier_of(tier)
    provider, model = claude_provider(meter, tier)
    backend = SearxngBackend(base_url=os.environ.get("SEARXNG_URL", "http://127.0.0.1:8888"))
    extract = page_extract.extract_main_text if extractor == "trafilatura" else page_extract.extract_builtin

    def run(kind, args):
        meter.record()
        question = args["question"]
        pages = []
        for hit in backend.search(question, max_results=5).hits[:5]:
            if len(pages) >= PAGES:
                break
            try:
                page = default_page_fetcher(hit.url)
                title, text = extract(page.html)
            except Exception:  # noqa: BLE001 -- a page that cannot be read is skipped, as the hub's fetch does
                continue
            passages = page_extract.select_passages(page_extract.split_passages(text), question, BUDGET_TOKENS)
            pages.append((hit.url, title, "\n".join(passages)))
        material = "\n\n".join(f"PAGE {n}: {url}\nTITLE: {title}\n{text}" for n, (url, title, text) in enumerate(pages, 1)) or "(no page could be read)"
        reply = provider.answer([{"role": "user", "content": QUESTION_PROMPT.format(question=question) + "\n\nPAGES READ (answer only from these; cite the url of each page you relied on):\n" + material}],
                                model=model) or ""
        return parse_reply(reply)
    return run
