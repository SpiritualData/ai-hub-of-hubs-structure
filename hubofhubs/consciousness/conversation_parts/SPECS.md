# Specifications of conversation_parts

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../SPECS.md#consciousness)

## Problems

### hprob-each-chat-has-its-own-rules-for-who-answers

<!-- esoi-base: name=0c0284f2 description=501155b1 who_has_it=6f6e5179 significance=06736466 impediment=a6aaade8 constraints=a614c386 workarounds=3c478dd9 solution_ids=8a705386 ideal_ids=95bd5365 parent_problem_ids=649253c0 -->

**Name:** Each chat has its own rules for who answers

**Description:** In a conversation of humans and AIs it is settled anew for each sort of chat which AI a message is for, on whose behalf it answers and who reads it, so a person alone with two AIs meets silence, a person and the AI that bears their name are taken for each other, and an answer rests on what one of its readers may not see.

**Who has it:** People who talk with one or more AIs, alone or with others, and the people those AIs act for.

**Significance:** Silence where an answer was due looks broken, an answer nobody asked for wears people out, and a private matter told to the wrong reader cannot be taken back.

**Impediment:** Products add one sort of chat at a time, each with its own code for who replies.

**Constraints:** People who talk with each other are not interrupted unless their setting allows it, and AIs never set each other off.

**Workarounds:** An @mention required for every message, and one separate rule for the one-to-one chat.

**Solution ids:**
- [give-each-participant-a-part-in-a-conversation](#give-each-participant-a-part-in-a-conversation) (Give each participant a part in a conversation)

**Ideal ids:**
- [hideal-everyone-knows-whom-a-message-is-for](#hideal-everyone-knows-whom-a-message-is-for) (Unmistaken address)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

### hprob-requests-sent-while-an-ai-works-get-crossed

<!-- esoi-base: name=69bf66b4 description=7d0baf26 who_has_it=c448bca1 significance=e5f40ee6 impediment=11eae8c6 constraints=d8f5ccc5 workarounds=3610344f solution_ids=2403cd72 ideal_ids=e944affd -->

**Name:** Requests sent while an AI works get crossed

**Description:** People keep talking while an AI is still working, so a correction never reaches the work it corrects, the same thing is done twice, two requests change one record against each other and answers land far from what they answer.

**Who has it:** Anyone who writes a second message before the first is answered, alone or among other people.

**Significance:** A missed correction or a doubled action is work the person has to find and undo, and it teaches them to wait in silence.

**Impediment:** Each message starts its own run, and what one run knows about another is left to chance.

**Constraints:** Unrelated requests are not made to wait for each other.

**Workarounds:** Locking the send button until the reply arrives.

**Solution ids:**
- [coordinate-requests-that-run-at-the-same-time](#coordinate-requests-that-run-at-the-same-time) (Coordinate requests that run at the same time)

**Ideal ids:**
- [hideal-talking-goes-on-while-work-runs](#hideal-talking-goes-on-while-work-runs) (Unbroken conversation)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids.

## Ideals

### hideal-everyone-knows-whom-a-message-is-for

<!-- esoi-base: name=ec3534c3 principle=8f532b23 state_description=3ec59802 hints_of_measurement=215cff24 problem_ids=947bb4a1 solution_ids=8a705386 parent_ideal_ids=3ae861cb -->

**Name:** Unmistaken address

**Principle:** In any company of humans and AIs, whom a message is for follows from who is there and what was said, not from the sort of chat it is.

**State description:** I write as I would speak. Alone with my AIs, the right one answers. Among friends, the AIs listen quietly until one of them is wanted, and I always know who is speaking, for whom, and who hears it.

**Hints of measurement:** Messages answered by the AI they were for, messages left in peace that were for people, and answers that rested on something a reader could not open.

**Problem ids:**
- [hprob-each-chat-has-its-own-rules-for-who-answers](#hprob-each-chat-has-its-own-rules-for-who-answers) (Each chat has its own rules for who answers)

**Solution ids:**
- [give-each-participant-a-part-in-a-conversation](#give-each-participant-a-part-in-a-conversation) (Give each participant a part in a conversation)

**Parent ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

### hideal-talking-goes-on-while-work-runs

<!-- esoi-base: name=488ce3f0 principle=99b386b4 state_description=9103998c hints_of_measurement=3b01621f problem_ids=7e42b28f solution_ids=2403cd72 -->

**Name:** Unbroken conversation

**Principle:** A person may say the next thing as soon as it occurs to them, and the work already under way stays right.

**State description:** I write again while my AI is still busy. My correction is taken up, my new question starts at once, and every answer sits with what I asked.

**Hints of measurement:** Overlapping requests each handled once, corrections that reached the work, writes that did not collide, answers tied to their requests.

**Problem ids:**
- [hprob-requests-sent-while-an-ai-works-get-crossed](#hprob-requests-sent-while-an-ai-works-get-crossed) (Requests sent while an AI works get crossed)

**Solution ids:**
- [coordinate-requests-that-run-at-the-same-time](#coordinate-requests-that-run-at-the-same-time) (Coordinate requests that run at the same time)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### give-each-participant-a-part-in-a-conversation

<!-- esoi-base: name=2096bdc8 approach=250f0548 purpose=34788d69 description=d905af4c out_of_scope=4791cb9d measures_of_success=6084ab52 milestones=cf43f70f parameters=f9595114 inputs=6c502e2c outputs=80da6838 effects=7f80f026 usage_notes=e11c0cbb application_question=0169df3c problem_ids=947bb4a1 ideal_ids=0da07873 metric_ids=b24e6814 implementations=9fe2cb9d interface_name=99b6ef21 selected=9fe2cb9d authoritative_metric_id=b24e6814 milestones_sentence=491edb64 -->

> Chosen now: [One Rule for Every Chat](#give-each-participant-a-part-in-a-conversationone_rule_for_every_chat) (it is the one selected).

**Name:** Give each participant a part in a conversation

**Approach:** Derive from who takes part, what was said and one setting whom a message is for, on whose behalf each AI answers and who reads it, by the same rule in every chat.

**Purpose:** Let any company of humans and AIs talk together with each message reaching the one it is for.

**Description:** Holds who takes part in a conversation as plain facts, humans and AIs alike, and settles for each message which AIs answer it and why, who the asker and the intent owner are, whether an AI answers as the intent owner's delegate, who reads the answer and whose records it may rest on, and what every speaker is called. What differs between a chat with one AI, with several, a direct, group, mentor, team or public chat is a value and never a branch. A person alone with AIs always gets an answer from the one that fits; among several people an AI answers when it is addressed, when it is relevant or always, as they set it. The AIs that answer are the actors. Where words must be judged, it says which judgement it needs and the caller's judge gives it. Words from a person an AI is still answering (or has just answered, nothing said since), naming nobody, reach that AI when they want something from it and are not said to the people there, also where it otherwise answers only when asked.

**Out of scope:** Who an AI is and what authority it holds, writing the answer, storing messages, how often AIs may speak unasked, and whether one entry is private.

**Measures of success:** In every presence of humans and AIs, the share of messages answered by the AI they were for and by no other, left alone when they were for people, and answered from nothing a reader may not open.

**Milestones:**
- every-presence-settled [metric=metric-conversation-parts@tier-2]
  - **Sentence:** Every presence of humans and AIs in the scripted conversations is settled as stated (metric-conversation-parts).

**Parameters:**
- answers (when an AI answers although other people are there: when-addressed, when-relevant or always)
- open_to_others (whether people who are not listed can read it)
- takes_up_requests (whether a request that names nobody is taken up by one AI where AIs may speak unasked)
- called (the words that call any AI of the conversation)
- stand_in (the AI that answers a call when none takes part)

**Inputs:**
- participants (the humans and AIs, with whom each AI acts for and what it is for)
- intent_owner (who has the intent the conversation serves, when it is not whoever writes)
- message (who wrote what, whom it mentions and whose message it answers)
- judge (gives the judgements the rule asks for: which AIs are relevant, which one fits, whether it is a request)

**Outputs:**
- parts (for each AI that answers: why, the asker, the intent owner, whom it acts for, whether it is the intent owner's delegate, the readers and whose records it may use)
- people (the people the message names)
- unasked (the AIs that speak without being asked)
- names (what every participant is called, no two alike)

**Effects:** None: it reads and stores nothing and calls no model itself.

**Usage notes:** `hubofhubs.run("give-each-participant-a-part-in-a-conversation", {"conversation": {...}, "message": {...}})` gives plain data that a server and a screen both read. In code, `whom_it_is_for` and `whom_it_is_for_awaited` of `hubofhubs.api` take a judge that answers at once or is awaited.

**Application question:** When other people are in the conversation, when may an AI answer?

**Problem ids:**
- [hprob-each-chat-has-its-own-rules-for-who-answers](#hprob-each-chat-has-its-own-rules-for-who-answers) (Each chat has its own rules for who answers)

**Ideal ids:**
- [hideal-everyone-knows-whom-a-message-is-for](#hideal-everyone-knows-whom-a-message-is-for) (Unmistaken address)
- [hideal-a-representative-is-one-continuous-self](../SPECS.md#hideal-a-representative-is-one-continuous-self) (One continuous representative)

**Metric ids:**
- [metric-conversation-parts](#metric-for-give-each-participant-a-part-in-a-conversation)

**Implementations:**
- [one_rule_for_every_chat](#give-each-participant-a-part-in-a-conversationone_rule_for_every_chat) (One Rule for Every Chat)

**Interface name:** ConversationParting

**Selected:** [one_rule_for_every_chat](#give-each-participant-a-part-in-a-conversationone_rule_for_every_chat) (One Rule for Every Chat)

**Authoritative metric id:** [metric-conversation-parts](#metric-for-give-each-participant-a-part-in-a-conversation)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Operator, Specializes.

### coordinate-requests-that-run-at-the-same-time

<!-- esoi-base: name=4d9670bc approach=b35254e5 purpose=24ce99fc description=55179a7e out_of_scope=dedc0165 measures_of_success=e68fe219 milestones=00d69636 parameters=9483862a inputs=f86b4d64 outputs=589876b1 effects=7f80f026 usage_notes=49a872b3 application_question=bbf18ae2 problem_ids=7e42b28f ideal_ids=e944affd metric_ids=86df4270 implementations=bcc8c62e interface_name=79b47352 selected=bcc8c62e authoritative_metric_id=86df4270 milestones_sentence=161bfe08 -->

> Chosen now: [One Relation per Request](#coordinate-requests-that-run-at-the-same-timeone_relation_per_request) (it is the one selected).

**Name:** Coordinate requests that run at the same time

**Approach:** Relate each new request to the work already under way by who asked, whom it is for and what it concerns, then let it run alongside, join, replace, wait or point to the answer already coming.

**Purpose:** Let people keep talking to their AIs while earlier requests still run, without lost, repeated or crossed work.

**Description:** Settles one relation for each new request against every running one: apart (runs alongside), joins (the running work takes it in and answers once), replaces (the running work is ended and the new request answered), waits (it changes what a running request is changing, so it runs after and sees the result) or same (nothing more is run and the asker is told the answer is coming). Only who asked, or the intent owner, may join or replace a running request; what another person says about it waits or runs apart. Facts that need no judgement are settled by rule; the rest is one fast judgement, and when it fails the request runs alongside.

**Out of scope:** Whom a message is for, watching or stopping work by hand, storing messages and drawing them.

**Measures of success:** Across overlapping requests from one person and from several, to one AI and to several: each is handled exactly once, corrections reach the work they correct, no two runs change one thing at once, and unrelated requests do not wait.

**Milestones:**
- relations-settled [metric=metric-overlapping-requests@tier-2]
  - **Sentence:** On written pairs of overlapping requests with no model call, each later request is related to the running one as stated, and is handled once.
- diverse-overlaps-settled [metric=metric-overlapping-requests@tier-4]
  - **Sentence:** On a diverse set of real overlaps, from one person and from several, to one AI and to several, each request is handled once and a correction reaches the work it corrects.

**Parameters:** may_change_running (who besides the asker may join or replace a running request: the intent owner, or nobody else)

**Inputs:**
- running (each running request: who asked, which AI, what was asked and what it is changing)
- request (the new one: who asked, which AI, what was said and whose message it answers)
- intent_owner (who has the intent the conversation serves)
- judge (says how two requests relate when facts alone do not)

**Outputs:**
- relation (apart, joins, replaces, waits or same)
- with_request (the running request it relates to)
- with_requests (every running request it relates to, several only for replaces and waits)
- after (the running requests to finish before this one changes anything)
- reason (why, in words that can be shown)

**Effects:** None: it reads and stores nothing and calls no model itself.

**Usage notes:** `hubofhubs.run("coordinate-requests-that-run-at-the-same-time", {"running": [...], "request": {...}, "judge": relation_judge(ask)})` gives plain data. In code, `how_it_relates` and `how_it_relates_awaited` of `hubofhubs.api` take a judge that answers at once or is awaited.

**Application question:** Who besides the asker may change a request that is already running?

**Problem ids:**
- [hprob-requests-sent-while-an-ai-works-get-crossed](#hprob-requests-sent-while-an-ai-works-get-crossed) (Requests sent while an AI works get crossed)

**Ideal ids:**
- [hideal-talking-goes-on-while-work-runs](#hideal-talking-goes-on-while-work-runs) (Unbroken conversation)

**Metric ids:**
- [metric-overlapping-requests](#metric-for-coordinate-requests-that-run-at-the-same-time)

**Implementations:**
- [one_relation_per_request](#coordinate-requests-that-run-at-the-same-timeone_relation_per_request) (One Relation per Request)

**Interface name:** RequestCoordinating

**Selected:** [one_relation_per_request](#coordinate-requests-that-run-at-the-same-timeone_relation_per_request) (One Relation per Request)

**Authoritative metric id:** [metric-overlapping-requests](#metric-for-coordinate-requests-that-run-at-the-same-time)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Operator, Specializes.

## Implementations

### give-each-participant-a-part-in-a-conversation:one_rule_for_every_chat

<!-- esoi-base: name=bc4ead8a description=fc3c5ce9 advantages=90b1ce94 disadvantages=32956b95 artifacts=775e3936 solution_id=8a705386 -->

**Name:** One Rule for Every Chat

**Description:** Five ordered steps over the facts: an addressed AI answers; a call to any AI is answered by one; among people the setting decides; a person alone is always answered by the one that fits; an AI's words wake another only by a mention or a reply. The rule yields each judgement it needs, so a caller that waits and one that does not run the same code.

**Advantages:** Free and explainable, since every part says why it answers; a model is asked only when more than one AI could fit or speak unasked, and a judge that fails keeps AIs quiet among people.

**Disadvantages:** Whether an AI is called without a mention is read from how the message opens, in English forms, and without a judge the one that fits is the AI last spoken with, else the first.

**Artifacts:**
- [hubofhubs/consciousness/conversation_parts/parting.py](parting.py)

**Solution id:** [give-each-participant-a-part-in-a-conversation](#give-each-participant-a-part-in-a-conversation) (Give each participant a part in a conversation)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

### coordinate-requests-that-run-at-the-same-time:one_relation_per_request

<!-- esoi-base: name=bd771d95 description=a7fac54a advantages=d3188fbc disadvantages=2168358e artifacts=c2e6114d solution_id=2403cd72 -->

**Name:** One Relation per Request

**Description:** Rules settle what facts settle (a reply to a running request joins it, another person cannot replace it, different AIs on different things run apart), and one question to a fast model settles the rest.

**Advantages:** No wait for unrelated work, and every outcome says why.

**Disadvantages:** Whether two requests touch the same thing rests on a judgement made before either has finished, and work the caller does not list is not seen.

**Artifacts:**
- [hubofhubs/consciousness/conversation_parts/overlap.py](overlap.py)

**Solution id:** [coordinate-requests-that-run-at-the-same-time](#coordinate-requests-that-run-at-the-same-time) (Coordinate requests that run at the same time)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

## Metrics

### Metric for Give each participant a part in a conversation

<!-- esoi-base: purpose=64579286 limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c cascading_conditionals_pass=a2ee2c92 solution_ids=8a705386 measuring_solution_ids=ef3edf3e ideal_ids=95bd5365 command=c61a3896 parent_metric_ids=d1dab7d3 -->

**Metric id:** metric-conversation-parts · **Measures:** [give-each-participant-a-part-in-a-conversation](#give-each-participant-a-part-in-a-conversation)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Scripted conversations over every presence: one person with one or several AIs, several people, a public room, an AI that writes, and each setting. Each states who answers and why, for whom, who reads it and what everyone is called. Cannot see: whether the judgements given to the rule are right, or whether people find the one that answered fitting.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **Pass:** hubofhubs/consciousness/conversation_parts/tests/test_conversation_parts.py passes

**Solution ids:**
- [give-each-participant-a-part-in-a-conversation](#give-each-participant-a-part-in-a-conversation) (Give each participant a part in a conversation)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-everyone-knows-whom-a-message-is-for](#hideal-everyone-knows-whom-a-message-is-for) (Unmistaken address)

**Command:** python3 -m pytest hubofhubs/consciousness/conversation_parts/tests/test_conversation_parts.py

**Parent metric ids:**
- [metric-the-consciousness](../../SPECS.md#metric-for-align-with-the-people-served)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Coordinate requests that run at the same time

<!-- esoi-base: purpose=ea91bd3e limitations=12d5c2cf cascading_conditionals=666b9f55 formula=b3b14172 solution_ids=2403cd72 measuring_solution_ids=afa50aff ideal_ids=e944affd command=fab09ba7 parent_metric_ids=d1dab7d3 -->

**Metric id:** metric-overlapping-requests · **Measures:** [coordinate-requests-that-run-at-the-same-time](#coordinate-requests-that-run-at-the-same-time)

**Formula:** [(measurement-harness, 0.5), (judge-response-quality, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **Judge response quality** ([judge-response-quality](../../intelligence/critical_thinking/response_quality/SPECS.md#judge-response-quality)): Judge a piece of work against the criteria that apply to it.

**Purpose:** Each request sent while others run is handled as the person who sent it meant, within what that person may change.

**Limitations:** Cannot see whether messages are stored and shown in order, which the product that holds them measures, or running work the caller did not list.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
- rules [sample=full | real=no | gate=all-pass | tier=2]
- thirty [sample=sample:30 | real=yes | gate=all-pass | tier=4]

**Solution ids:**
- [coordinate-requests-that-run-at-the-same-time](#coordinate-requests-that-run-at-the-same-time) (Coordinate requests that run at the same time)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [judge-response-quality](../../intelligence/critical_thinking/response_quality/SPECS.md#judge-response-quality) (Judge response quality)

**Ideal ids:**
- [hideal-talking-goes-on-while-work-runs](#hideal-talking-goes-on-while-work-runs) (Unbroken conversation)

**Command:** python3 -m pytest hubofhubs/consciousness/conversation_parts/tests/test_overlap.py

**Parent metric ids:**
- [metric-the-consciousness](../../SPECS.md#metric-for-align-with-the-people-served)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
