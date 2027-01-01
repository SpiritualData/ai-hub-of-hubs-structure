# Verify system integrity

**Purpose:** Keep the whole honest and usable by any consumer: what the system says about itself and what it did matches the record.

Breadcrumb: [Top](../../../esoi/README.md) > [The Self](../README.md) > Verify system integrity

Part of [The Self](../README.md)

## [Verify system integrity](README.md) ([`verify-system-integrity`](SPECS.md#verify-system-integrity))

**Approach:** Audit what the hub says about itself against what it holds and did: consumer wording found by scan, the steps of a run record that do not say why they did not run, and answers given with no Response Writer step.

**Application question:** What names or terms belong only to your system?

**Out of scope:** Judging whether an answer to a person is good (Response Quality does that), fixing what it finds, and choosing which arm is best.

**Normally carried out by:** integrity check (automation)

- **Problems:**
  - **[Parts re-glued by every team](../../SPECS.md#hp1):** Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
  - **[One product leaks into shared code](SPECS.md#hp6):** One product's prompts and settings creep into shared code, so others have to find and strip them out before they can reuse it.
  - **[Parts forget their role](../SPECS.md#hprob-parts-forget-their-role):** Parts assembled together drift: one does another part's work, hides its own failure or claims more than its evidence shows, and no part is responsible for the coherence of the whole.
- **Ideals:**
  - **[Generic and thin](../../SPECS.md#hi6):** Any team can use the hub as it is, and can change any default without forking it.
- **Uses:** [Keep recommendations current](../../world/learning/README.md), [Judge response quality](../../intelligence/critical_thinking/response_quality/README.md), [Check a decision with independent views](../../intelligence/critical_thinking/decision_check/README.md), [measurement-harness](measuring_methods/SPECS.md#measurement-harness), [scripted-check](measuring_methods/SPECS.md#scripted-check), [labelled-answer-check](measuring_methods/SPECS.md#labelled-answer-check), [reference-set-check](measuring_methods/SPECS.md#reference-set-check), [resource-metering](measuring_methods/SPECS.md#resource-metering), [real-use-replay](measuring_methods/SPECS.md#real-use-replay), [outcome-observation](measuring_methods/SPECS.md#outcome-observation), [second-reading](measuring_methods/SPECS.md#second-reading), [public-evidence](measuring_methods/SPECS.md#public-evidence), [parent-confirmation](measuring_methods/SPECS.md#parent-confirmation), [when-metrics-are-run](measuring_methods/SPECS.md#when-metrics-are-run), [measure-measurement-quality](measuring_methods/SPECS.md#measure-measurement-quality), [Build a world for a request to act on](measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on), [Measure likelihood calibration](measuring_methods/SPECS.md#measure-likelihood-calibration)
- **Used by:** [Run the parts as one whole](../../README.md)
- **Entry call:** `hubofhubs.run("verify-system-integrity", ['examplevendor'])`
- **Selected implementation:** **[Audit of Vendor Wording, Staleness and Configuration](SPECS.md#verify-system-integrityprompts_as_data):** Scans the hub for vendor-name branches and reports how stale its research is and how much of it connects by configuration.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-verify-system-integrity-system-integrity):** Consumer-specific strings found by scan (target 0). Draft: no cases or runs exist yet. Cannot see: A scan finds consumer-specific strings, not consumer-specific behaviour written without those words.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Judge response quality](SPECS.md#metric-for-verify-system-integrity-solution-coherence):** Judge a piece of work against the criteria that apply to it.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (judge-response-quality, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](measuring_methods/SPECS.md#scripted-check)**
    - **[Judge response quality](../../intelligence/critical_thinking/response_quality/README.md):** Judge a piece of work against the criteria that apply to it.
- **Metric:** **[Measure measurement quality](SPECS.md#metric-for-verify-system-integrity-specification-quality):** The weighted average of the three ratings (half precision, half efficiency and clarity). Cannot see: It judges words against the owner's stated meaning, so an intent that is mistaken but clearly stated passes. Requires a blind rater to be objective, which may be costly. A rating is a judgement, so two raters can differ.
  - **Formula:** [(measure-measurement-quality, 1)]
  - **Measured by:**
    - **[measure-measurement-quality](measuring_methods/SPECS.md#measure-measurement-quality)**
- Implemented by: [`hubofhubs/self/integrity/__init__.py`](__init__.py), [`hubofhubs/self/integrity/audit.py`](audit.py), [`hubofhubs/self/integrity/base_dependencies.py`](base_dependencies.py), [`hubofhubs/self/integrity/binding.py`](binding.py), [`hubofhubs/self/integrity/cases.py`](cases.py), [`hubofhubs/self/integrity/evidence_summary.py`](evidence_summary.py), [`hubofhubs/self/integrity/interface.py`](interface.py), [`hubofhubs/self/integrity/measure.py`](measure.py) and 37 more

### Top implementations of Verify system integrity

| Implementation | Result | In use |
|---|---|---|
| Audit of Vendor Wording, Staleness and Configuration (`prompts_as_data`) | not measured | selected |
| Measuring Methods (`measuring_methods`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-verify-system-integrity-system-integrity)**. Consumer-specific strings found by scan (target 0).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Measuring Methods](measuring_methods/README.md)** (sub-intent): Every metric of the hub applies a measuring solution with its own parameters, and no measure is written twice.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Audit of Vendor Wording, Staleness and Configuration](SPECS.md#verify-system-integrityprompts_as_data)** | `verify-system-integrity:prompts_as_data` | Scans the hub for vendor-name branches and reports how stale its research is and how much of it connects by configuration. | [`audit.py`](audit.py) | selected | [Keep recommendations current](../../world/learning/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-verify-system-integrity-system-integrity):** Consumer-specific strings found by scan (target 0). Draft: no cases or runs exist yet. Cannot see: A scan finds consumer-specific strings, not consumer-specific behaviour written without those words.
- **[Judge response quality](SPECS.md#metric-for-verify-system-integrity-solution-coherence):** Judge a piece of work against the criteria that apply to it.
- **[Measure measurement quality](SPECS.md#metric-for-verify-system-integrity-specification-quality):** The weighted average of the three ratings (half precision, half efficiency and clarity). Cannot see: It judges words against the owner's stated meaning, so an intent that is mistaken but clearly stated passes. Requires a blind rater to be objective, which may be costly. A rating is a judgement, so two raters can differ.

## Problems

- **[One product leaks into shared code](SPECS.md#hp6):** One product's prompts and settings creep into shared code, so others have to find and strip them out before they can reuse it.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The Self](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
