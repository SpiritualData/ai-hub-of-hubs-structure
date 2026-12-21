# lookup_answer

Can an arm answer a factual question from the outside web and cite the page that holds the answer? This is the end-to-end case set of Search the web (`search-the-web`): `search_backend` asks only whether a top hit comes from the right source.

- **Cases** (`cases.json`, 20): the first 20 questions of `search_backend` (SimpleQA, MIT, https://github.com/openai/simple-evals), each with its gold answer and the URLs the dataset verified it against (`build_cases.py`).
- **Pass** (written before any run): the answer contains the gold answer (lower-cased, reduced to letters and digits, a whole-word match) and at least one cited URL is from a gold source (the host and path rule of `search_backend`). The note of a failed case says whether the answer or the source part failed.
- **Arms**: `claude_web` (one headless Claude Code call allowed only WebSearch and WebFetch), `searxng_trafilatura` (SearXNG hits, the hub's page fetcher, trafilatura for the main text, the hub's passage selector, one model call), `searxng_builtin` (the same with the hub's stdlib extractor). All use the fast tier model on the subscription login with no key. `none` and `oracle` bound the check.
- **Balance**: `[balance.lookup_answer]` in `esoi.toml` (accuracy 0.70, cost 0.15 at five cents, time 0.15 at ninety seconds), fixed before any arm was scored.
- **Setup of the SearXNG arms**: `docker run -d -p 127.0.0.1:8888:8080 -v <folder with settings.yml>:/etc/searxng searxng/searxng` with `search.formats: [html, json]` and `server.limiter: false`, `pip install httpx trafilatura` (the `web` and `pages` extras), and `SEARXNG_URL=http://127.0.0.1:8888`. Run the SearXNG arms one at a time: parallel runs make the engines behind it throttle and return no results.

Limits: 20 questions, so differences of a few cases are noise; a right answer from a source the dataset does not list fails the source part; SimpleQA is public and a model may know some answers from training (the source part guards against crediting those).

## Result, 2026-12-21 (Claude fast tier)

| Arm | Passed | Tokens in / out | Cost at list price | Seconds | Balanced |
|---|---|---|---|---|---|
| `searxng_builtin` | 11 of 20 | 88,516 / 2,822 | $0.019 | 87 | 0.675 |
| `searxng_trafilatura` | 10 of 20 | 77,813 / 3,484 | $0.017 | 107 | 0.639 |
| `claude_web` | 14 of 20 | 7,544,078 / 17,437 | $0.941 | 295 | 0.624 |

By the balance fixed beforehand the pick is `searxng_builtin`; by accuracy alone it is `claude_web` (3 questions more), and 20 cases cannot separate either order. Trafilatura did not beat the stdlib extractor here. Of the nine failures of `searxng_builtin`, five are a right answer with no gold source cited and four are wrong answers.
