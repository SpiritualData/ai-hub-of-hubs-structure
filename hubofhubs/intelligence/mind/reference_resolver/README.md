# Resolve a reference

**Purpose:** Tie a phrase to the thing it names only when it is that thing.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Mind](../README.md) > Resolve a reference

Part of [The Mind](../README.md)

## [Resolve a reference](README.md) ([`resolve-a-reference`](SPECS.md#resolve-a-reference))

**Approach:** Offer the phrase and the candidates to an arm that returns match with the one candidate's id, or abstain; a match is always a candidate offered, and the caller does nothing on an abstain except say it did not find the thing.

**Out of scope:** Deciding whether the matched thing may be changed (the caller's own safety rule decides that) and finding the candidates (the caller supplies them).

- **Problems:**
  - **[A reference is settled by shared words](SPECS.md#hprob-reference-settled-by-shared-words):** A phrase that refers to a person, a goal or a post is matched to a candidate by the words they share, in several parts that each do it their own way, and none of them can say that no candidate is meant.
- **Ideals:**
  - **[No match without the thing itself](SPECS.md#hideal-no-reference-without-the-thing-itself):** A phrase is tied to a candidate only when it is that candidate; otherwise the system says it does not know and goes on without guessing.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("resolve-a-reference", ...)`
- **Selected implementation:** **[ID and Exact Match](SPECS.md#resolve-a-referenceexact_match):** Matches by id, by the whole name or an alias, or by every word of the phrase being a whole word of one candidate's name (a caller can ask for the whole name only); two candidates that fit, or none, is an abstain.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-resolve-a-reference):** Thirty-two invented cases (evaluation/resolve_a_reference/build_cases.py): people named by id, name, first name and email, goals named by title, posts paired with the goal that holds them, and look-alikes that must be abstained on: two unrelated goals sharing words with the request, a first name two people have, a name that is a part of another name, words of two different people. One number: the share settled correctly; beside it, the count of wrong matches. Cannot see: Invented look-alikes show the failure kinds seen, not the frequency; some correct positives are paraphrases only a model can read, which is why the exact arm scores below 100 percent.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (parent-confirmation, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[parent-confirmation](../../../self/integrity/measuring_methods/SPECS.md#parent-confirmation)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/mind/reference_resolver/__init__.py`](__init__.py), [`hubofhubs/intelligence/mind/reference_resolver/interface.py`](interface.py), [`hubofhubs/intelligence/mind/reference_resolver/resolving.py`](resolving.py), [`hubofhubs/intelligence/mind/reference_resolver/tests/test_reference_resolver.py`](tests/test_reference_resolver.py), [`hubofhubs/intelligence/mind/reference_resolver/words.py`](words.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../../critical_thinking/approach_choice/__init__.py) and 430 more

### Top implementations of Resolve a reference

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | ID and Exact Match (`exact_match`) | 88% (28 of 32 cases) | free | selected |
| 2 | Most Shared Words (`shared_words`) | 62% (20 of 32 cases) | free |  |

How sure: the lead of `exact_match` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-resolve-a-reference)**. Thirty-two invented cases (evaluation/resolve_a_reference/build_cases.py): people named by id, name, first name and email, goals named by title, posts paired with the goal that holds them, and look-alikes that must be abstained on: two unrelated goals sharing words with the request, a first name two people have, a name that is a part of another name, words of two different people.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[ID and Exact Match](SPECS.md#resolve-a-referenceexact_match)** | `resolve-a-reference:exact_match` | Matches by id, by the whole name or an alias, or by every word of the phrase being a whole word of one candidate's name (a caller can ask for the whole name only); two candidates that fit, or none, is an abstain. | [`resolving.py`](resolving.py) | selected | none |
| **[A Model Judges Sameness](SPECS.md#resolve-a-referencemodel_judged)** | `resolve-a-reference:model_judged` | One model call is shown the phrase and the candidates and says which is the very same thing, or none; an answer outside the candidates offered raises. | [`resolving.py`](resolving.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |
| **[Most Shared Words](SPECS.md#resolve-a-referenceshared_words)** | `resolve-a-reference:shared_words` | The candidate sharing the most words with the phrase wins; it abstains only when no word is shared. | [`resolving.py`](resolving.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-resolve-a-reference):** Thirty-two invented cases (evaluation/resolve_a_reference/build_cases.py): people named by id, name, first name and email, goals named by title, posts paired with the goal that holds them, and look-alikes that must be abstained on: two unrelated goals sharing words with the request, a first name two people have, a name that is a part of another name, words of two different people. One number: the share settled correctly; beside it, the count of wrong matches. Cannot see: Invented look-alikes show the failure kinds seen, not the frequency; some correct positives are paraphrases only a model can read, which is why the exact arm scores below 100 percent. (leader `exact_match`, 28 of 32 cases)

## Problems

- **[A reference is settled by shared words](SPECS.md#hprob-reference-settled-by-shared-words):** A phrase that refers to a person, a goal or a post is matched to a candidate by the words they share, in several parts that each do it their own way, and none of them can say that no candidate is meant.

## Ideals

- **[No match without the thing itself](SPECS.md#hideal-no-reference-without-the-thing-itself):** A phrase is tied to a candidate only when it is that candidate; otherwise the system says it does not know and goes on without guessing.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
