# Specifications of higher_mind

**The Higher Mind**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Intelligence](../SPECS.md#intelligence)

## Intent

### higher_mind

<!-- esoi-base: name=1027b494 vision_statement=8e4bda02 opportunities=f2d5dbdc solution_coherence=30dea233 implements=17d2302d uses_solution_ids=42d140ba artifacts=8352035a description=620bcea2 advantages=80bac3b1 disadvantages=7071d025 -->

**Name:** The Higher Mind

**Vision statement:** The AI keeps a long view that spans requests: what it remembers, the objectives it is serving, and an infrequent longer-term nudge for the Planner.

**Opportunities:** Retention and recall over what the system stores, the live hierarchy of intents and goals, and the nudge each improve on their own measure, so a request is planned in the light of what came before.

**Solution coherence:** Higher Mind is the long view across requests. Objectives keeps the live hierarchy of intents and goals and their state, as the solution milestones of the person's intents. Which of those matter most to the person is read from Prioritization, so the order of the goals is known to the rest of the system. Long-Term Memory keeps what is remembered and says what bears on a request. Guidance gives an infrequent, longer-term nudge to the planning of a request, and the quality criteria that belong to the context.

**Implements:** [keep-working-toward-what-matters-beyond-the-request](../SPECS.md#keep-working-toward-what-matters-beyond-the-request) (Keep working toward what matters beyond the request)

**Uses solution ids:**
- [prioritize-what-competes-for-attention](../../consciousness/prioritization/SPECS.md#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

**Artifacts:**
- [hubofhubs/intelligence/higher_mind/flow.py](flow.py)

**Description:** The long view across requests. Reads the objectives, the memory and the guidance for a request and reports every step.

**Advantages:** One view of the long view.

**Disadvantages:** No part has an arm yet.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-long-view-lost-between-requests

<!-- esoi-base: name=47578d2e description=1e883659 who_has_it=7d17d2e5 significance=809f6692 impediment=b7f4dea9 workarounds=881d04d1 solution_ids=c4aa1c73 ideal_ids=870cd1cc parent_problem_ids=65c534e6 -->

**Name:** Long view lost between requests

**Description:** In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.

**Who has it:** People who work with an AI over weeks and months.

**Significance:** The person repeats themselves and the AI cannot carry a goal across requests.

**Impediment:** Memory, standing facts and objectives age differently and need different upkeep.

**Workarounds:** Long chat histories, saved memories and manual notes.

**Solution ids:**
- [keep-working-toward-what-matters-beyond-the-request](../SPECS.md#keep-working-toward-what-matters-beyond-the-request) (Keep working toward what matters beyond the request)
- [remember-across-requests](long_term_memory/SPECS.md#remember-across-requests) (Remember across requests)
- [track-live-objectives](objectives/SPECS.md#track-live-objectives) (Track live objectives)
- [guide-toward-longer-term-outcomes](guidance/SPECS.md#guide-toward-longer-term-outcomes) (Guide toward longer-term outcomes)

**Ideal ids:**
- [hideal-the-long-view-is-kept](../SPECS.md#hideal-the-long-view-is-kept) (The long view is kept)

**Parent problem ids:**
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.
