# How each part of the hub relates to ESOI

This page says how the parts of the hub should relate to ESOI, why, and how to tell whether they do. It describes the target. Where the code isn't there yet the page says so, as of 24 December 2026.

Two pages go with it: [the parts, one by one](the-parts-one-by-one.md), with the closest earlier work for each and all references, and [what the AI may do](what-the-ai-may-do.md), with who decides, what happens to data, and what happens when something fails.

## The claim

ESOI (Evolvable Structure that Optimizes Intent) is a method and a library for writing down what somebody wants, the ways to reach it, and how to tell which way works. The hub is an AI system that handles requests.

> **We claim** that an AI system is easier to change, and what it does easier to trace to a reason, when
>
> - general rules for serving an intent are held once, in ESOI;
> - rules about acting in a connected product are held once, in the hub's request flow;
> - judgement is supplied by parts, each of which can be compared with other ways of doing its job.
>
> **The alternatives** are that every part carries its own rules in its own prompt or code, and, harder to beat, that the parts share their rules in an ordinary module or text file without ESOI.
>
> **It would be wrong if**, on cases that nobody used while building,
>
> - it handled requests worse than the better alternative by more than 5 cases in 100;
> - changing a rule took edits in as many places as with the better alternative; or
> - a person given a faulty reply found the rule behind it no more often.

Each of the three counts alone, so easier editing can't make up for worse replies.

The rules about acting are the hub's and not ESOI's because they have to run at the moment of the act, on facts that only the connected product knows. ESOI says whose choice something is. The flow makes sure of it.

The reason to expect the claim to hold is old. Separating what should happen from what makes it happen gave an operating system much of its flexibility (Levin et al., 1975). Knowledge systems were later built from tasks and reusable methods that are described apart from each other and joined by adapters (Fensel et al., 1999). A recent system for language models goes further than the hub: there the model never chooses the path through the work, while here it chooses each step within rules in code (Qiu et al., 2025).

**The claim hasn't been tested. The nearest result is about ESOI without the hub, and it was poor.** In ESOI's [study of 24 December 2026](https://github.com/JoshuaMathias/evolvable-structure/blob/main/research/open-ended-progress/report.md), AI agents told to use ESOI beat agents with a good one-page instruction file on 38% of the test cases of programming contest problems (interval 28% to 49%). 50% is equal, and the bar set beforehand was 55%. It also cost about 20% more, and the authors took their claim back for such work. The agents had mostly read ESOI and hardly applied it.

That is the gap the hub is for: it carries ESOI out, so that an agent doesn't have to read, remember and apply it while doing the work. Whether the hub closes the gap is open. The direct test is the same study with a third group, agents that work through the hub, against the same one-page instruction file. It hasn't been run.

## The words used

| Word | What it means here |
|---|---|
| **Intent** | What somebody wants to be so, from a stated point of view: one person's, several people's together, an organization's, or something abstract but specific |
| **Solution** | A job worth doing for an intent, such as *Decide when to ask a person*. It says what is to be achieved, not how |
| **Implementation** | One way to do a solution's job. Several can exist and be compared |
| **Specification** | What is written about a solution: its purpose, what it leaves to others, the problems it addresses, its ideals and how it is measured |
| **Metric** | How implementations of one solution are compared, on the same cases |
| **Part** | One of the hub's solutions on this page |
| **Product** | The application people use, connected to the hub |
| **Rule** | Something that comes out the same for anyone who applies it to the same input |
| **Judgement** | Something two competent people could decide differently from the same input. Understanding what a sentence asks for is judgement |
| **Receipt** | What the product answered when the hub asked it to do something: what is now so, or why it didn't happen |

More terms are in the hub's [glossary](glossary.md).

## One request, from start to finish

Somebody writes: *"Move my dentist appointment to Thursday afternoon. Is my week too full?"* The example is made up, to show who does what.

| What happens | ESOI supplies | The hub does |
|---|---|---|
| The message arrives | That exact words are kept, apart from what was worked out from them | Records it once, so that a repeat of the same message isn't acted on twice |
| It is understood | What has to be known before a solution can be applied | Decides what is asked for: one change and one question |
| Facts are read | Where this person's intents and choices are held | Reads the calendar through the product, and what this person has said a full week is |
| The change is made | Whose choice it is. They made this one | Judges whether their words ask for this change, and only then sends it. The calendar's answer, *moved*, is kept as a receipt |
| The question is answered | That a judgement names what it rests on | Compares the week with what the person said, and says which facts led to the answer |
| The reply is checked | How to tell that it went well | Code checks links, figures and dates. A model reads each sentence against the receipts, which is an opinion and can be wrong |
| Later | Where a correction belongs | "That isn't a full week for me" is remembered with that choice |

If the calendar hadn't answered, the receipt would say *unknown*. The hub would tell the person that it doesn't know whether the appointment moved, and would not send another move by itself.

## How a part relates to ESOI

Every part on this page is the hub's **own** solution, in [ESOI's sense](https://github.com/JoshuaMathias/evolvable-structure/blob/main/docs/explanation/adopting-solutions-from-a-library.md): ESOI doesn't define these jobs, because they are about AI or about a connected product. A part can relate to ESOI in two ways, and each can be looked up.

| Relation | What it means | Where to see it |
|---|---|---|
| **It applies an ESOI solution** | It uses ESOI's solution for a step of its own job, instead of having its own version | The ESOI solution is among the implementation's `uses_solution_ids`, and the code calls it |
| **It contains an ESOI job** | A job inside it is defined by ESOI, and the hub offers ways to do it | `adopts` in that solution's specification |

ESOI isn't only a description. Its library also runs what needs no judgement, such as checking a structure or choosing an implementation from recorded results. It calls no model unless the caller supplies one. The hub runs the order of a request, in [one function](../../hubofhubs/intelligence/mind/request_flow.py), which no product uses yet. A product runs neither: it offers its operations, data and permissions.

ESOI publishes [seven steps](https://github.com/JoshuaMathias/evolvable-structure/blob/main/docs/explanation/how-a-solution-is-applied-from-start-to-finish.md) from what somebody says to somebody doing it: gather what could be done, show the best few, compare them, choose, apply the chosen one, run it, and look back. ESOI defines what each step takes and gives and keeps the result, and calls no model. The hub supplies the judgement: it finds and thinks of options, compares them and recommends one with its reason. The person chooses, unless they handed that over. The steps are the usual path and not a fixed line. Studies of real decisions found repeated returns to earlier phases (Mintzberg et al., 1976), and in ESOI too a choice that turns out wrong brings the other options back. The comparing was added on 24 December, and the hub's version of it is being moved onto ESOI's. Whether choices are better for it hasn't been shown: the hub's own first try recommended well in 10 of 18 cases.

A small program needs none of this. It gains from ESOI's [coding practices](https://github.com/JoshuaMathias/evolvable-structure/blob/main/docs/how-to/write-code-that-can-keep-improving.md) alone. The structure is meant for a system whose parts have several competing implementations.

## What ESOI leaves to an AI, and whether the hub does it

ESOI says what a step takes and gives, and calls no model by itself. These are the places where that leaves a gap, as of 26 December 2026.

| Left open by ESOI | What the hub does about it | Filled? |
|---|---|---|
| Noticing, in ordinary work, that something was settled that should be specified | [Specify what work settles](../../hubofhubs/intelligence/critical_thinking/what_work_settles/SPECS.md) reads every request and its result, and writes what should hold from then on | Yes, in a folder and on a subject that has a place for it. A conversation on no project keeps nothing |
| Having a later session know what is specified | The same solution shows it before the work: all of it while it is short, else what the request concerns | Yes |
| Finding what a request concerns. ESOI's search compares words, so it misses the same thing said in other words | In a large project the hub uses that search too, adds the newest rules, and names every other solution so that the model can see it exists | **Partly.** A rule in other words, in a large project, can be missed. The hub's own search by meaning isn't used here yet |
| Recommending what to do next | The next open milestone of each solution is shown, and the answer takes the first one of what matters most | Partly. The order between solutions is the model's reading. Milestones of several projects aren't weighed against each other |
| Choosing between ways of doing something by what success is | The model gets each way with what speaks for and against it, and what success is | Partly. It is a judgement in the reply and isn't kept as a rating |
| Writing a specification that is whole: a problem, an ideal and a solution that belong together | What code finds missing is given back to the model, at most twice | Yes, for a plan somebody describes |
| Turning what success is into a metric that can be run | The sentence becomes the metric's purpose | **No.** Nobody is asked for cases, and none are made |
| Rating an idea before it is built (tier 1) | [Structure fit](../../hubofhubs/intelligence/critical_thinking/esoi_application/structure_fit.py) is rated for changes to ways of doing something, and for near ties by a script | Partly. No other tier 1 question is answered by itself |
| Deciding who answers an open question, and carrying it there | [Choose who answers a pending input](the-parts-one-by-one.md#choose-who-answers-a-pending-input) and the asks that go with it | Yes |
| Grouping the calls of a metric by perspective, and choosing the model for each | Nothing yet | **No.** ESOI's own side of this is proposed and not built |

## Applying a solution and operating it

These are two different things, and most requests need only the second.

| | Applying | Operating |
|---|---|---|
| **What it is** | Deciding that a solution serves an intent here, and answering what it asks | Carrying out a solution that was applied, with the inputs of this occasion |
| **What it leaves** | Structure: one more line under the intent, which stays | A result |
| **How often** | Once, and again only when something it rests on changes | Every time its occasion comes |
| **ESOI's steps** | Gather, show, compare, choose, apply | Run, then look back |
| **Example** | "I want to walk before dinner on workdays" | Today's walk |

**When a solution is operated** isn't decided anew each time. A solution inside an intent is operated when the solution that contains the intent is. For a line of a person's own, its answers say when: every workday, when a message arrives, when they ask.

So the hub does one of three things with a request:

1. **Something applied already covers it:** it operates that, with the details of the request. Moving an appointment is this. No structure changes.
2. **They want something once, and nothing applied covers it:** it operates a fitting solution for this request and saves no new line. If the same wish keeps coming back, it can offer to keep it.
3. **They say what they want to be so from now on:** it applies a solution, with the steps above. It operates it at once only if they asked for the result now, or its time is now.

**Applying is itself a solution that is operated**, ESOI's *Apply a solution to an intent*, and its result is structure. This doesn't go round in circles, because that solution is applied once, in the hub's own specifications. For a request it is only ever operated, like any other operation. That is why one flow is enough for both, and why neither the hub nor a product may have its own way of applying. Today the older flow still has one.

## What should hold for every part

1. **Its specification says what it is for.** When code and specification disagree, one of them is wrong, and the difference is recorded as work to do. Known differences are useful when they are managed (Nuseibeh et al., 2000).
2. **A metric chooses between implementations, and people choose the metric.** Preference belongs in the metric, where it can be seen and argued with, and is fixed before anything is scored. Choosing by a score on a limited set of cases can fit the cases and not the job (Cawley & Talbot, 2010), so a lead should count only on cases that weren't used to choose. [Present results don't meet this yet](how-we-measure.md).
3. **What a prompt says comes from the specification.** How it says it competes on the metric, which is established practice (Khattab et al., 2023). Only what bears on the step is sent: context files for coding agents didn't generally raise success, and raised cost by over 20% (Gloaguen et al., 2026).
4. **Each part hides one decision that is likely to change**, so that a change stays inside it (Parnas, 1972).
5. **A lesson is kept with the solution it is about**, says when it applies and where it came from, and can be removed. Lessons kept apart from the work are often never used (Weber et al., 2001).
6. **A person is asked only for what they really choose.** That depends on how sure the system is, what a mistake would cost and what the interruption costs (Horvitz, 1999).

**An example of the third.** The judgement "do their words ask for this change?" has its rules as lines in a record. One line reads: *"Only the person's own words can ask for a change: what the assistant or anybody else said only shows what they answer, as when they say yes to an offer."* The prompt is formed from those lines, so no code holds them. When a trial with 16 cases, three times each, went wrong once (47 of 48), one line was reworded in that record. The case that had failed and three related ones then passed 24 of 24 tries, and later all cases with three new ones, 57 of 57. The cases were ours, and this shows how a change is made, not that the way is better than another.

## The parts

Each name links to its entry, with the ESOI solutions it should apply and what differs from the earlier work. Results are shares of the hub's own cases, which also served to choose the implementation, so a perfect score mostly shows that a part does what its author expected. *Own tests* means that there was nothing to compare with.

| Part | What it does | Closest work | Result |
|---|---|---|---|
| **[Self: Run the parts as one whole](the-parts-one-by-one.md#the-self-run-the-parts-as-one-whole)** | Carries one request through all the parts | Kephart & Chess, 2003 | **0 of 6** whole tasks, on a run without keys |
| [Assemble the whole hub](the-parts-one-by-one.md#assemble-the-whole-hub) | Builds the hub and reports what is missing | Kramer & Magee, 2007 | 68 of 68, own tests |
| [Verify system integrity](the-parts-one-by-one.md#verify-system-integrity) | Checks what the hub says about itself | Yao et al., 2024 | Not measured |
| [Define each part's role](the-parts-one-by-one.md#define-each-parts-role) | Finds where code contradicts a part's role | Parnas, 1972 | 13 of 13, no clear lead |
| **[Body: Fit the hub to a system](the-parts-one-by-one.md#body-fit-the-hub-to-a-system)** | Connects a product by its answers to set questions | Parnas, 1976 | Not measured |
| [Make integrations accessible to the AI](the-parts-one-by-one.md#make-integrations-accessible-to-the-ai) | Knows a product's operations and carries them out | Hutchins et al., 1985 | 8 of 8 for reaching them. Carrying out: not measured |
| [Declare and read request sources](the-parts-one-by-one.md#declare-and-read-request-sources) | Reads requests from where they arrive | Hohpe & Woolf, 2003 | Not measured |
| [Give the AI a system's internal context](the-parts-one-by-one.md#give-the-ai-a-systems-internal-context) | Reads a product's own information | Sumers et al., 2023 | Not measured |
| [Answer requests with practiced operations](the-parts-one-by-one.md#answer-requests-with-practiced-operations) | Answers common requests without planning again | Laird et al., 1986 | 20 of 20, own tests |
| **[Intelligence: Turn a request into a response](the-parts-one-by-one.md#intelligence-turn-a-request-into-a-response)** | Understands, decides, acts through the Body and answers | Aamodt & Plaza, 1994 | Not measured |
| [Think critically about a request](the-parts-one-by-one.md#think-critically-about-a-request) | Says what success means, and checks for it | Kamoi et al., 2024 | 18 of 18, own tests |
| [Prepare information for the Mind](the-parts-one-by-one.md#prepare-information-for-the-mind) | Finds what bears on a request | Pirolli, 2005 | One piece of it: 235 of 395 |
| [Plan and respond to a request](the-parts-one-by-one.md#plan-and-respond-to-a-request) | Decides each next step and writes the reply | Nau et al., 2003 | Not measured. New version not in use yet |
| [Keep working toward what matters beyond the request](the-parts-one-by-one.md#keep-working-toward-what-matters-beyond-the-request) | Finds what the AI can do for a person's longer aims | Aha, 2018 | Not measured |
| [Signal risks before risky steps](the-parts-one-by-one.md#signal-risks-before-risky-steps) | Warns of known risks | Ruan et al., 2023 | 60 of 60 with a fast model, 38 without |
| [Start standing work when due](the-parts-one-by-one.md#start-standing-work-when-due) | Says which repeating work is due | Kinny & Georgeff, 1991 | 43 of 43, clear lead |
| **[World: Bring in the outside world](the-parts-one-by-one.md#world-bring-in-the-outside-world)** | Brings in outside material with its source | Wiederhold, 1992 | Not measured |
| [Send model calls through one path](the-parts-one-by-one.md#send-model-calls-through-one-path) | Chooses and calls models, and records the cost | Chen et al., 2023 | 30 of 30 for taking over when a vendor fails, own tests |
| [Bring in public science](the-parts-one-by-one.md#bring-in-public-science) | Finds research and says how certain it is | Guyatt et al., 2008 | **Weak:** finds the right paper in 12 of 40 |
| [Use the best tool of each category](the-parts-one-by-one.md#use-the-best-tool-of-each-category) | Offers one tool for each kind of outside work | Kerschke et al., 2019 | 33 of 33 for connecting tools, own tests |
| [Keep recommendations current](the-parts-one-by-one.md#keep-recommendations-current) | Looks for better implementations | Elliott et al., 2017 | 30 of 30, clear lead |
| **[Consciousness: Align with the people served](the-parts-one-by-one.md#consciousness-align-with-the-people-served)** | Brings in what people want and allow | Gabriel, 2020 | Not measured |
| [Work with the AI during a session](the-parts-one-by-one.md#work-with-the-ai-during-a-session) | Shows the work, and lets people steer and stop it | Amershi et al., 2019 | Not measured |
| [Choose who answers a pending input](the-parts-one-by-one.md#choose-who-answers-a-pending-input) | Decides whether a person or the AI answers | Parasuraman et al., 2000 | 40 of 40, clear lead |
| [Carry an ask to a person and the answer back](the-parts-one-by-one.md#carry-an-ask-to-a-person-and-the-answer-back) | Asks, and saves what the reply says | Clark & Brennan, 1991 | 26 of 26 for buttons, clear lead |
| [Learn from feedback](the-parts-one-by-one.md#learn-from-feedback) | Finds the rule behind a mistake and proposes a change | Mays et al., 1990 | 19 of 19, clear lead. Later behaviour: not measured |
| [Decide when to ask a person](the-parts-one-by-one.md#decide-when-to-ask-a-person) | Weighs a question against the interruption | Howard, 1966 | 72 of 72. Always asking does nearly as well, so the cases can't show judgement |
| [Prioritize what competes for attention](the-parts-one-by-one.md#prioritize-what-competes-for-attention) | Orders waiting work by what the person said matters | Horvitz et al., 1999 | 34 of 34, clear lead |
| [Act as a representative](the-parts-one-by-one.md#act-as-a-representative) | Knows for whom the AI acts, and with what authority | Shalowitz et al., 2006 | Not measured |
| [Take in requests once](the-parts-one-by-one.md#take-in-requests-once) | Records who asked, in their exact words | Helland, 2012 | Not measured |
| [Simulate people for measurement](the-parts-one-by-one.md#simulate-people-for-measurement) | Plays people for tests, marked as simulated | Argyle et al., 2023 | 20 of 20 for variety, own tests |

## How to tell that it is true

Comparing a stated design with the code, and reporting where they differ, is an established technique (Murphy et al., 2001). Each line below can fail.

| Statement | The check | On 24 December 2026 |
|---|---|---|
| Parts apply the ESOI solutions named | Each is in `uses_solution_ids`, and a run shows the call | **Fails.** Of 288 implementations, 4 call an ESOI solution, in three parts |
| What a prompt says comes from specifications | No instruction to a model is written in the code | **Fails.** At least 78 prompt texts in 43 files |
| Every change in a connected product passes the same rules | Nothing else changes anything there | **Fails.** An older path for common requests and two tools for outside systems still act by themselves |
| ESOI's rules have one version | Somebody compares each part with the ESOI solutions it applies. This is a review, not an automatic check | Not done |
| One function shows the order of a request | Every step of a recorded request comes from it | Built and tested. No product uses it yet |
| A change that the person's words don't ask for is refused | Cases that forbid it, only ask about it, take it back or go further than they asked | Built today, after this page's reviewers showed that any quoted word was enough. All 36 tries of 12 such cases were refused, three of them with planted text. Not in use yet |
| A lost answer never leads to a second change | A case in which the answer to a change is lost | Holds in the new flow within one request: after a lost answer no change of any kind is made. The older path for common requests also stops there |
| A person's answers come from their words | Every saved answer points to words in their reply | Holds in code, for replies in words |
| A lesson changes what happens | A similar request later goes better | Not measured |
| **The claim** | See below | **Not run** |

**The test of the claim.** The same model, cases and budget in four versions: a part uses ESOI's rule, the parts share the rule in a plain text file, the rule is written into each part's prompt, and there is no rule. Then the rule is changed, and the places that need an edit are counted. Last, people who don't know the versions get faulty replies and look for the rule behind each. The cases are written by somebody who didn't build the parts and stay unread until the test. How many are needed for a difference of 5 in 100 is computed from a small first run and written down, with the analysis, before the real one.

## What is new here, and what isn't

Almost every part has a well-known relative, and we claim none of them as new. [Compared with other projects](compared.md) covers current AI frameworks, though not yet how each of them keeps its rules. What we haven't found elsewhere, in a search that wasn't exhaustive, is this combination:

- one form of specification for a person's intent, for the AI's own parts and for how both are measured;
- parts of an AI system chosen by recorded comparison, each knowing the solution it serves;
- answers saved only from words the person said, with those words kept.

Whether the combination is worth its cost is the open question of [the claim](#the-claim).

## Limits

- **Results are the hub's own.** Many sets of cases are small. In 19 of 45 compared solutions, the implementation in use is significantly ahead of every rival. In the other 26 it is a best guess, and in 2 of those a rival has the higher result.
- **The whole is hardly measured.** Of the five groups only the Self has a recorded result, 0 of 6.
- **How this page was reviewed.** An AI played four committee members and six skeptical readers, in several rounds, and the page was rewritten from their objections. They are one model's roles. Their agreement isn't evidence, and no human expert has reviewed the page. Their objections could be checked, and several of them were faults in the program.
- **How the earlier work was read.** Mostly as abstracts, marked in the [references](the-parts-one-by-one.md#references). "Closest" is a judgement after a limited search, and a specialist may know something closer. Several sources from 2025 and 2026 are preprints that nobody has reviewed yet.
