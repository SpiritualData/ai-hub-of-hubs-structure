# lookup_answer

Can an arm answer a factual question from the outside web and cite the page that holds the answer? This is the end-to-end case set of Search the web (`search-the-web`): `search_backend` asks only whether a top hit comes from the right source.

- **Cases** (`cases.json`, 60): the 40 questions of `search_backend` and 20 more drawn with seed 20261033 from the other usable questions (no real past lookup of the hub or Quest AI Runner has a verified gold answer, so none could be used) (SimpleQA, MIT, https://github.com/openai/simple-evals), each with its gold answer and the URLs the dataset verified it against (`build_cases.py`).
- **Pass** (written before any run): the answer contains the gold answer (lower-cased, reduced to letters and digits, a whole-word match) and at least one cited URL is from a gold source (the host and path rule of `search_backend`). The note of a failed case says whether the answer or the source part failed.
- **Arms**: `claude_web` (one headless Claude Code call allowed only WebSearch and WebFetch), `searxng_trafilatura` (SearXNG hits, the hub's page fetcher, trafilatura for the main text, the hub's passage selector, one model call), `searxng_builtin` (the same with the hub's stdlib extractor). All use the fast tier model on the subscription login with no key. `none` and `oracle` bound the check.
- **Balance**: `[balance.lookup_answer]` in `esoi.toml` (accuracy 0.70, cost 0.15 at five cents, time 0.15 at ninety seconds), fixed before any arm was scored.
- **Setup of the SearXNG arms**: `docker run -d -p 127.0.0.1:8888:8080 -v <folder with settings.yml>:/etc/searxng searxng/searxng` with `search.formats: [html, json]` and `server.limiter: false`, `pip install httpx trafilatura` (the `web` and `pages` extras), and `SEARXNG_URL=http://127.0.0.1:8888`. Run the SearXNG arms one at a time: parallel runs make the engines behind it throttle and return no results.

Limits: 20 questions, so differences of a few cases are noise; a right answer from a source the dataset does not list fails the source part; SimpleQA is public and a model may know some answers from training (the source part guards against crediting those).

## Result, 2026-12-21 (60 questions, Claude fast tier)

| Arm | Passed | Cost per case | Seconds per case | Balanced |
|---|---|---|---|---|
| `searxng_trafilatura` | 30 of 60 | $0.0006 | 6.1 | 0.638 |
| `searxng_builtin` | 26 of 60 | $0.0007 | 5.5 | 0.592 |
| `claude_web` | 37 of 60 | $0.047 | 15.0 | 0.567 |

By the balance fixed beforehand the pick is `searxng_trafilatura`: it answers 7 questions fewer than the Claude web session but costs about one eightieth as much per case and takes under half the time. By accuracy alone the pick is `claude_web`. The 20-question first version (11, 10 and 14 passes) could not separate them; the extension did, on cost and time, and trafilatura now leads the stdlib extractor by 4 cases. Many failures of every arm are a right answer with no gold source cited.
