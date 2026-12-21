"""The per-source conformance arm of read-from-a-connected-source. The signature:

    retrieve(question: str, corpus: dict) -> {"ids": [doc id, ...], "texts": {doc id: text read}}

``corpus`` (``corpus.json``) is a small SYNTHETIC handbook (invented, no real data): documents with an id, a title, a one-line summary
and two sections. The SAME documents are exposed through each source type: files on a file server, an MCP server, Notion pages, Drive
files, Chat threads. A solution drives the LIVE hub adapter for its source type over that exposure (only the network edge is faked),
asks the question through the shared gather policy (``policy.py``: question terms, one adapter search per term, rarity-weighted
ranking) and returns document ids best first. ``texts`` holds what the adapter's own ``read_section`` returned for the top results, so
the scorer can check the right section is readable, not only locatable.

The sources are COMPLEMENTARY, not alternatives: nobody chooses Notion instead of Drive, a deployment mounts the sources it has. So the
arms are not ranked against each other (``invariant.txt``); each passes or fails the same bar, and its known limits are pinned as
expected failures in ``tests/test_read_connected_sources.py``. Scoring (``score.py``): recall@3 of the labelled relevant documents
(``ok`` = all of them in the top 3), and the labelled answer phrase present in the text read for each relevant document found. No model,
no network.
"""
TOP_K = 3
