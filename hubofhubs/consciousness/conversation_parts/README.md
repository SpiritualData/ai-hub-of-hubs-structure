# conversation_parts

Breadcrumb: [Top](../../../esoi/README.md) > [Consciousness](../README.md) > conversation_parts

Part of [Consciousness](../README.md)

## [Give each participant a part in a conversation](README.md) ([`give-each-participant-a-part-in-a-conversation`](SPECS.md#give-each-participant-a-part-in-a-conversation))

**Purpose:** Let any company of humans and AIs talk together with each message reaching the one it is for.

**Approach:** Derive from who takes part, what was said and one setting whom a message is for, on whose behalf each AI answers and who reads it, by the same rule in every chat.

**Application question:** When other people are in the conversation, when may an AI answer?

**Out of scope:** Who an AI is and what authority it holds, writing the answer, storing messages, how often AIs may speak unasked, and whether one entry is private.

- **Problems:**
  - **[Each chat has its own rules for who answers](SPECS.md#hprob-each-chat-has-its-own-rules-for-who-answers):** In a conversation of humans and AIs it is settled anew for each sort of chat which AI a message is for, on whose behalf it answers and who reads it, so a person alone with two AIs meets silence, a person and the AI that bears their name are taken for each other, and an answer rests on what one of its readers may not see.
- **Ideals:**
  - **[Unmistaken address](SPECS.md#hideal-everyone-knows-whom-a-message-is-for):** In any company of humans and AIs, whom a message is for follows from who is there and what was said, not from the sort of chat it is.
  - **[One continuous representative](../SPECS.md#hideal-a-representative-is-one-continuous-self):** A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.
- **Used by:** [Align with the people served](../../README.md)
- **Entry call:** `hubofhubs.run("give-each-participant-a-part-in-a-conversation", ...)`
- **Selected implementation:** **[One Rule for Every Chat](SPECS.md#give-each-participant-a-part-in-a-conversationone_rule_for_every_chat):** Five ordered steps over the facts: an addressed AI answers; a call to any AI is answered by one; among people the setting decides; a person alone is always answered by the one that fits; an AI's words wake another only by a mention or a reply. The rule yields each judgement it needs, so a caller that waits and one that does not run the same code.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-give-each-participant-a-part-in-a-conversation):** Scripted conversations over every presence: one person with one or several AIs, several people, a public room, an AI that writes, and each setting. Each states who answers and why, for whom, who reads it and what everyone is called. Cannot see: whether the judgements given to the rule are right, or whether people find the one that answered fitting.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/consciousness/conversation_parts/parting.py`](parting.py)

### Top implementations of Give each participant a part in a conversation

| Implementation | Result | In use |
|---|---|---|
| One Rule for Every Chat (`one_rule_for_every_chat`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-give-each-participant-a-part-in-a-conversation)**. Scripted conversations over every presence: one person with one or several AIs, several people, a public room, an AI that writes, and each setting.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Coordinate requests that run at the same time](README.md) ([`coordinate-requests-that-run-at-the-same-time`](SPECS.md#coordinate-requests-that-run-at-the-same-time))

**Purpose:** Let people keep talking to their AIs while earlier requests still run, without lost, repeated or crossed work.

**Approach:** Relate each new request to the work already under way by who asked, whom it is for and what it concerns, then let it run alongside, join, replace, wait or point to the answer already coming.

**Application question:** Who besides the asker may change a request that is already running?

**Out of scope:** Whom a message is for, watching or stopping work by hand, storing messages and drawing them.

- **Problems:**
  - **[Requests sent while an AI works get crossed](SPECS.md#hprob-requests-sent-while-an-ai-works-get-crossed):** People keep talking while an AI is still working, so a correction never reaches the work it corrects, the same thing is done twice, two requests change one record against each other and answers land far from what they answer.
- **Ideals:**
  - **[Unbroken conversation](SPECS.md#hideal-talking-goes-on-while-work-runs):** A person may say the next thing as soon as it occurs to them, and the work already under way stays right.
- **Used by:** [Align with the people served](../../README.md)
- **Entry call:** `hubofhubs.run("coordinate-requests-that-run-at-the-same-time", ...)`
- **Selected implementation:** **[One Relation per Request](SPECS.md#coordinate-requests-that-run-at-the-same-timeone_relation_per_request):** Rules settle what facts settle (a reply to a running request joins it, another person cannot replace it, different AIs on different things run apart), and one question to a fast model settles the rest.
- **Metric:** **[Judge response quality](SPECS.md#metric-for-coordinate-requests-that-run-at-the-same-time):** Judge a piece of work against the criteria that apply to it.
  - **Formula:** [(measurement-harness, 0.5), (judge-response-quality, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[Judge response quality](../../intelligence/critical_thinking/response_quality/README.md):** Judge a piece of work against the criteria that apply to it.
- Implemented by: [`hubofhubs/consciousness/conversation_parts/overlap.py`](overlap.py)

### Top implementations of Coordinate requests that run at the same time

| Implementation | Result | In use |
|---|---|---|
| One Relation per Request (`one_relation_per_request`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Judge response quality](SPECS.md#metric-for-coordinate-requests-that-run-at-the-same-time)**. Judge a piece of work against the criteria that apply to it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One Rule for Every Chat](SPECS.md#give-each-participant-a-part-in-a-conversationone_rule_for_every_chat)** | `give-each-participant-a-part-in-a-conversation:one_rule_for_every_chat` | Five ordered steps over the facts: an addressed AI answers; a call to any AI is answered by one; among people the setting decides; a person alone is always answered by the one that fits; an AI's words wake another only by a mention or a reply. The rule yields each judgement it needs, so a caller that waits and one that does not run the same code. | [`parting.py`](parting.py) | selected | none |
| **[One Relation per Request](SPECS.md#coordinate-requests-that-run-at-the-same-timeone_relation_per_request)** | `coordinate-requests-that-run-at-the-same-time:one_relation_per_request` | Rules settle what facts settle (a reply to a running request joins it, another person cannot replace it, different AIs on different things run apart), and one question to a fast model settles the rest. | [`overlap.py`](overlap.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-give-each-participant-a-part-in-a-conversation):** Scripted conversations over every presence: one person with one or several AIs, several people, a public room, an AI that writes, and each setting. Each states who answers and why, for whom, who reads it and what everyone is called. Cannot see: whether the judgements given to the rule are right, or whether people find the one that answered fitting.
- **[Judge response quality](SPECS.md#metric-for-coordinate-requests-that-run-at-the-same-time):** Judge a piece of work against the criteria that apply to it.

## Problems

- **[Each chat has its own rules for who answers](SPECS.md#hprob-each-chat-has-its-own-rules-for-who-answers):** In a conversation of humans and AIs it is settled anew for each sort of chat which AI a message is for, on whose behalf it answers and who reads it, so a person alone with two AIs meets silence, a person and the AI that bears their name are taken for each other, and an answer rests on what one of its readers may not see.
- **[Requests sent while an AI works get crossed](SPECS.md#hprob-requests-sent-while-an-ai-works-get-crossed):** People keep talking while an AI is still working, so a correction never reaches the work it corrects, the same thing is done twice, two requests change one record against each other and answers land far from what they answer.

## Ideals

- **[Unmistaken address](SPECS.md#hideal-everyone-knows-whom-a-message-is-for):** In any company of humans and AIs, whom a message is for follows from who is there and what was said, not from the sort of chat it is.
- **[Unbroken conversation](SPECS.md#hideal-talking-goes-on-while-work-runs):** A person may say the next thing as soon as it occurs to them, and the work already under way stays right.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Consciousness](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
