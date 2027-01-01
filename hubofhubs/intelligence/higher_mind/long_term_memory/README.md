# Remember across requests

**Purpose:** Let the AI keep and recall what happened across requests for each subject it serves, a person or a representative, showing each asker only what they may see.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Higher Mind](../README.md) > Remember across requests

Part of [The Higher Mind](../README.md)

## [Remember across requests](README.md) ([`remember-across-requests`](SPECS.md#remember-across-requests))

**Approach:** Keep dated records of what happened and recall them by relevance and recency.

**Out of scope:** Where the data is stored (Internal Context declares that) and finding information for one request (Subconscious does that).

- **Problems:**
  - **[Long view lost between requests](../SPECS.md#hprob-long-view-lost-between-requests):** In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.
  - **[A representative forgets its own past](../../../consciousness/SPECS.md#hprob-a-representative-forgets-its-own-past):** An AI representative that works for several people across many projects keeps no history of its own (what it was asked, what it produced, which sources it used, how it was corrected), so each request meets a stranger; and what it does keep can reach an asker who may not see the project it came from.
- **Ideals:**
  - **[The long view is kept](../../SPECS.md#hideal-the-long-view-is-kept):** What happened, what stays true and what the AI is working toward survive from one request to the next.
  - **[One continuous representative](../../../consciousness/SPECS.md#hideal-a-representative-is-one-continuous-self):** A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.
- **Uses:** [Store and find cards](../../../body/internal_context/card_store/README.md)
- **Used by:** [Keep working toward what matters beyond the request](../../SPECS.md#keep-working-toward-what-matters-beyond-the-request)
- **Entry call:** `hubofhubs.run("remember-across-requests", {'query': 'rust release', 'person': ''})`
- **Selected implementation:** **[File Recall](SPECS.md#remember-across-requestsfile_recall):** One JSON file per person, a retention period after which items are dropped, and recall by the share of the request's keywords an item contains, damped by age with the newer ahead on a tie; an item that shares no keyword is not recalled.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-remember-across-requests):** Twenty-five invented, neutral cases (source tag invented-neutral, evaluation/long_term_memory/build_cases.py): items are retained for people, a request is recalled at a fixed clock, and the ids recalled must equal the expected ones in order. Rules exercised: the subject match, nothing for an unrelated or content-free request, newer first on equal relevance, a clearly better match over a weaker newer one, one subject (a person or an AI representative, with or without a person behind it) never sees another's items, an item carries the scope of the work it came from, the access fence is hard (a turn sees only scopes its asker may open, none at all when it carries none) and the selected scope only ranks first, never reaching past the fence, the retention period, the limit, one item per id, a paraphrase that shares no word. One number: the share of cases that recall exactly the expected ids, balanced with cost and time by [balance.long_term_memory] (weights and budgets fixed before any arm was scored). Cannot see: Twenty-four invented cases that test words, not meaning, so a meaning-based arm would need a paraphrase set and a paid second stage; a consumer's real histories are scored by the consumer's own arm over cases built on this metric.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/higher_mind/long_term_memory/__init__.py`](__init__.py), [`hubofhubs/intelligence/higher_mind/long_term_memory/interface.py`](interface.py), [`hubofhubs/intelligence/higher_mind/long_term_memory/recall.py`](recall.py), [`hubofhubs/intelligence/higher_mind/long_term_memory/tests/test_recall.py`](tests/test_recall.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../../critical_thinking/approach_choice/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](../../critical_thinking/approach_choice/design_choice_scale.csv) and 430 more

### Top implementations of Remember across requests

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | File Recall (`file_recall`) | score 0.97 (24 of 25 cases) | free | selected |
| 2 | Card Store Recall (`card_store_recall`) | score 0.94 (23 of 25 cases) | free |  |
| 3 | Recent Window (`recent_window`) | score 0.78 (17 of 25 cases) | free |  |

How sure: not yet. The lead of `file_recall` over `card_store_recall`, `recent_window` isn't enough to expect the same on other cases, and more would settle it.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-remember-across-requests)**. Twenty-five invented, neutral cases (source tag invented-neutral, evaluation/long_term_memory/build_cases.py): items are retained for people, a request is recalled at a fixed clock, and the ids recalled must equal the expected ones in order.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[File Recall](SPECS.md#remember-across-requestsfile_recall)** | `remember-across-requests:file_recall` | One JSON file per person, a retention period after which items are dropped, and recall by the share of the request's keywords an item contains, damped by age with the newer ahead on a tie; an item that shares no keyword is not recalled. | [`recall.py`](recall.py) | selected | none |
| **[Card Store Recall](SPECS.md#remember-across-requestscard_store_recall)** | `remember-across-requests:card_store_recall` | Items kept as cards in the Card Store (the person as the tag, the time as the source) and found with the store's own search one keyword at a time, ranked and aged like File recall. | [`recall.py`](recall.py) |  | [Store and find cards](../../../body/internal_context/card_store/README.md) |
| **[Recent Window](SPECS.md#remember-across-requestsrecent_window)** | `remember-across-requests:recent_window` | The person's newest retained items whatever the request says, as a chat history window gives. | [`recall.py`](recall.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-remember-across-requests):** Twenty-five invented, neutral cases (source tag invented-neutral, evaluation/long_term_memory/build_cases.py): items are retained for people, a request is recalled at a fixed clock, and the ids recalled must equal the expected ones in order. Rules exercised: the subject match, nothing for an unrelated or content-free request, newer first on equal relevance, a clearly better match over a weaker newer one, one subject (a person or an AI representative, with or without a person behind it) never sees another's items, an item carries the scope of the work it came from, the access fence is hard (a turn sees only scopes its asker may open, none at all when it carries none) and the selected scope only ranks first, never reaching past the fence, the retention period, the limit, one item per id, a paraphrase that shares no word. One number: the share of cases that recall exactly the expected ids, balanced with cost and time by [balance.long_term_memory] (weights and budgets fixed before any arm was scored). Cannot see: Twenty-four invented cases that test words, not meaning, so a meaning-based arm would need a paraphrase set and a paid second stage; a consumer's real histories are scored by the consumer's own arm over cases built on this metric. (leader `file_recall`, 24 of 25 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Higher Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
