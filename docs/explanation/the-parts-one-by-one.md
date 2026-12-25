# The parts of the hub, one by one

Every part of the hub: what it does, which ESOI solutions it should apply, the closest earlier work with what differs, and its latest recorded result. The argument, the words used and the
checks are on [How each part of the hub relates to ESOI](how-each-part-relates-to-esoi.md). State: 24 December 2026.

**How to read an entry**

- **Should apply** names ESOI solutions this part is meant to use instead of having its own version. Of the hub's 288 implementations, 4 call one today (in *Signal risks before risky steps*, *Learn from feedback* and *Act as a representative*, marked **applied**), so read the other lines as the plan.
- **Contains an ESOI job** means that a job inside this part is defined by ESOI, and the hub offers ways to do it. This is so today.
- **Closest work** is the nearest earlier work we found, and what the hub does differently. It isn't necessarily where the part came from.
- **Result** is the share of cases passed by the implementation in use. The cases are the hub's own and also served to choose it. The [status page](../reference/status.md) has intervals and rivals, and calls an implementation an *arm*.
- **(planned)** marks what isn't true yet.

The hub is pictured as a living being, and its five groups are named after what a being has: a Self, a Body, an Intelligence, a World around it, and a Consciousness, which is that of the people it serves. Each section starts with what its name is intended to mean and the closest definition we found elsewhere. After the
name comes what the group does. The groups sort jobs by what makes their results better: World gets better when outside services do, Body when the connected product does ([the hub map](the-hub-map.md)).

[Self](#the-self-run-the-parts-as-one-whole) · [Body](#body-fit-the-hub-to-a-system) · [Intelligence](#intelligence-turn-a-request-into-a-response) · [World](#world-bring-in-the-outside-world) · [Consciousness](#consciousness-align-with-the-people-served) · [References](#references)

## The Self: Run the parts as one whole

The intended meaning of **Self** is all the parts of an AI system working together as one whole. The closest outside definition is psychology's: the totality of an individual, with everything that characterizes it, conscious or not, mental or physical (American Psychological Association [APA], n.d.-e).
Both mean the whole, and not one more part beside the others.

This group puts the hub together, gives each part its role and checks that what the parts say and do agrees. It also holds the one flow that takes a request through the other four groups, which should apply ESOI's *Run a solution flow*.

**Closest work:** autonomic computing, in which systems manage themselves by goals that people set (Kephart & Chess, 2003). The hub manages less by itself: it doesn't change its own goals or rebuild itself while it runs.

**Result of the whole: 0 of 6** whole tasks completed, on an offline run without keys. Its reports of what it had done matched the record in all 6. No run with a model is recorded yet, so this says little about its ability and shows that nothing good has been shown.

### Assemble the whole hub
- **Does:** builds the hub from the implementation in use of every solution, and reports what is missing.
- **Should apply:** *Assemble systems by interface*, *Select implementations by context*, *Promote the best implementation*.
- **Closest work:** self-managed systems whose components are configured to fit an architectural specification (Kramer & Magee, 2007). Theirs also reconfigure while running. The hub is put together at the start.
- **Result:** 68 of 68 tests, written by the author, with no rival. They show that it does what was intended.

### Verify system integrity
- **Does:** checks that what the hub says about itself matches the record. What it says it did is checked too, when a request is answered: code tells whether each change that was made is told in the reply, and a model compares each sentence with the receipts.
- **Should apply:** *Check the structure rules*, *Check result freshness*, *Verify dependent systems*. **Contains an ESOI job:** ESOI's measuring solutions, such as *Check answers against labels*.
- **Closest work:** scoring an agent by the state it leaves behind and not by what it says (Yao et al., 2024). Language models are poor judges of whether an agent's report of success is true (Advani, 2026), so
  code compares wherever it can, and the model only what is left: whether a sentence claims a change that has no receipt.
- **Result:** not measured. The audit runs as a test and no result is recorded.

### Define each part's role
- **Does:** gives every part a role that people and the hub can read, and finds where the code contradicts it.
- **Should apply:** *Write specifications*, *Map parts to purposes*, *Assess how a structure divides work*.
- **Closest work:** dividing a system by the decisions each part hides (Parnas, 1972). The hub also writes down what a part leaves to others.
- **Result:** 13 of 13 cases, no clear lead over its rival.

## Body: Fit the hub to a system

The intended meaning of **Body** is the form of the particular system the AI lives in: where its data is, where its requests come from, and what the AI can do in it. The closest outside definition is the entire physical structure of an organism (APA, n.d.-a). The hub's Body is made of software and data instead,
and like a living body it differs from one system to the next.

This group asks every system the same questions. The product answers them, and the hub works from the answers. That should be ESOI's *Apply a solution to an intent*.

Two names inside it continue the picture:

- **Hands** means the connections through which the AI acts in the system ([Make integrations accessible to the AI](#make-integrations-accessible-to-the-ai)).
- **Muscle Memory** means carrying out a familiar request without planning it again ([Answer requests with practiced operations](#answer-requests-with-practiced-operations)). The closest outside definition is that of a habit: well-learned behavior that runs with little or no conscious intent (APA, n.d.-c). The hub's operations are written down beforehand and not
  learned by repetition ([full comparison](muscle-memory-and-its-analogy.md)).

**Closest work:** program families, where what programs share is studied before what sets them apart (Parnas, 1976).

**Not shown yet:** that a second product needs new answers and no new code. Reuse often fails because of assumptions nobody wrote down (Garlan et al., 1995), so a difference that no question asks about is a gap in the hub's specifications. Connecting a second, unlike product is the test. It hasn't been run.

### Make integrations accessible to the AI
- **Does:** knows what each operation of a connected product takes and does, and whether it can be reached. Inside it, *Carry out a system's operations* is to become **the only way a request changes something in a connected product**. Today others act too: an older path for common requests, and the tools *Operate connected systems* and *Write through MCP*.
- **Should apply:** *Hold knowledge in context*, for what is known about each operation.
- **Closest work:** the two gaps every user of a system has to bridge, from a goal to an action and from what the system shows back to the goal (Hutchins et al., 1985). Here the AI bridges both, and the second is where agents fail most quietly.
  So every call ends in a stated way: done, already so, waiting for a yes, handed on, refused, failed or *unknown*, when no answer came. In simulated services with long delays, letting every write carry a key that identifies it lowered duplicated actions from 28% to 4%, and looking whether the first one had arrived wasn't enough while it was still on its way (J. Li, 2026).
  After an unknown change the hub therefore makes no other change in that request, and the person decides. Keys on writes are planned.
- **Result:** 8 of 8 cases for reaching integrations. Acting has tests and no measured result.

### Declare and read request sources
- **Does:** lets a product say where its requests come from, and reads them.
- **Should apply:** nothing we found. A list of sources isn't a specification of an intent.
- **Closest work:** the channel adapter and the idempotent receiver (Hohpe & Woolf, 2003). Messages may arrive more than once, so each has an id and a repeat is ignored (Helland, 2012).
- **Result:** not measured.

### Give the AI a system's internal context
- **Does:** declares where a product's own information is and to whom it belongs, and reads it through the product's own tool.
- **Should apply:** *Hold intent specifications*, *Hold knowledge in context*.
- **Closest work:** the memory of a language agent, described as separate stores that are read into its working context (Sumers et al., 2023). The hub reads what bears on the request from a person's specifications first. That this is
  better than plain search is untested, and a study in which context files raised cost and not success is a warning (Gloaguen et al., 2026). What a person decided is kept apart from general description, and everything says where it came from.
- **Result:** not measured.

### Answer requests with practiced operations
- **Does:** recognizes a common request, fills in what the operation for it needs, and hands it to the part that acts. Nothing is planned again.
- **Should apply:** *Apply a solution to an intent*. The operation is a solution already chosen, and the details of the request are the answers it needs.
- **Closest work:** chunking, in which a problem once solved becomes a rule (Laird et al., 1986). Learned rules can also slow a system down, because checking whether they apply has a cost (Minton, 1988), so the cost of recognizing is counted for the requests that match nothing too. A choice that stands keeps the reason for it, so that it can be reopened when the reason goes (Doyle, 1979).
- **Inside it:** *Match requests to labeled examples* proposes the nearest known requests. This is nearest-neighbor intent detection (Zhang et al., 2020). Nearness can't tell that a request matches nothing, the known weak point of such systems (Larson et al., 2019), so another part decides that.
- **Result:** 20 of 20 cases, with no rival measured. The matching inside it: 94 of 96.

## Intelligence: Turn a request into a response

The intended meaning of **Intelligence** is how the AI system processes information to turn a request into the best response it can, given everything relevant. The closest outside definition says that intelligence "measures an agent's ability to achieve goals in a wide range of environments" (Legg & Hutter, 2007, p. 402). Theirs is an amount
that an agent has. Here it is the processing itself, and each part's metric says how well it is done.

This group understands a request, finds what bears on it, decides, acts through the Body and answers. Five names inside it say which kind of processing is meant:

| Name | Intended meaning | Closest outside definition |
|---|---|---|
| **The Mind** ([Plan and respond to a request](#plan-and-respond-to-a-request)) | What the AI sees, decides and writes for one request | All the mental activity of an organism, or more narrowly its thinking (APA, n.d.-d). The hub means the narrow sense. |
| **The Higher Mind** ([Keep working toward what matters beyond the request](#keep-working-toward-what-matters-beyond-the-request)) | The long view across requests: what is remembered and what is being worked toward, seen together | Sri Aurobindo's Higher Mind: a level of mind above ordinary reasoning that sees many truths and how they relate at once, as one whole, without working from one to the next (Sri Aurobindo, 1940/2005, Book Two, Chapter 26). For him that knowledge is already whole and comes from the Spirit. The hub's part has to put its view together from what people said and what was recorded. |
| **The Subconscious** ([Prepare information for the Mind](#prepare-information-for-the-mind)) | Finding and preparing information before the Mind asks for it | The preconscious: what isn't in awareness now and can readily be called into it (APA, n.d.-f). The hub's part also does the calling. |
| **Critical Thinking** ([Think critically about a request](#think-critically-about-a-request)) | Holding the work on a request to a stated measure, by reasoned judgement | Careful thinking directed to a goal (Hitchcock, 2022). |
| **The Nervous System** ([Signal risks before risky steps](#signal-risks-before-risky-steps)) | Signals that warn of the risks of a step before it is taken | Cells specialized to carry signals from the senses to where the body responds (Lentz, n.d.). The hub means only the warning signals ([full comparison](the-nervous-system-and-its-analogy.md)). |

**Closest work:** case-based reasoning, which finds similar cases, reuses them, checks the solution and keeps what was learned (Aamodt & Plaza, 1994). The hub keeps specified and measured solutions instead of past cases, and the person takes part in the choice.

### Think critically about a request
- **Does:** says what success means before the work, and checks it afterwards.
- **Should apply:** *Ground problems in context*, *Settle what counts as evidence*. **Contains an ESOI job:** *Choose approaches by likelihood*.
- **Closest work:** research on when language models can correct themselves. A survey found no convincing success from a model's own feedback, apart from unusually suitable tasks (Kamoi et al., 2024). So a check counts as a check only if it has something the author of the work didn't: a test, a receipt or the person's
  words. Where only a model can judge, the result is called a model's opinion. Language models judged poorly whether an agent's report of success was true (Advani, 2026), and this hub's own check of a reply is mostly such a judgement. Weighing rival explanations isn't a guarantee either: with trained analysts, a method for it gave mixed results and may even add inconsistency (Dhami et al., 2019).
- **Result:** 18 of 18 cases, with no rival measured.

### Prepare information for the Mind
- **Does:** finds the solutions, knowledge and records that bear on a request, by meaning. (*The Mind* is the hub's name for whatever plans and answers.)
- **Should apply:** *Identify relevant solutions*, *Consider existing solutions*, *Search specifications*. **Contains an ESOI job:** *Find an applicable solution*, *Measure solution applicability*.
- **Closest work:** information foraging, which explains when it pays to keep looking and when to stop (Pirolli, 2005). People hardly notice what a list leaves out (Fischhoff et al., 1978), so the hub says how many things it found and didn't show. It can't say what it never found.
- **Result:** not measured as a whole. One piece inside it, retrieval within a limit: 235 of 395.

### Plan and respond to a request
- **Does:** decides what to do next, has it done, looks at the result, decides again, and writes the reply. By default one AI worker does this.
- **Should apply:** *Run a solution flow*, *Reuse unchanged outputs*, *Apply a solution to an intent*.
- **Closest work:** hierarchical planning, in which known methods break a task into smaller ones until each can be done (Nau et al., 2003). There the planner checks formal methods. Here a model interprets written solutions, which is more flexible and less certain. Curated procedures raised the success of AI agents
  from 34% to 51% in one benchmark, and short focused ones did better than exhaustive ones (X. Li et al., 2026). We don't claim that a plan made of solutions beats a free plan. A free plan remains a rival on the same metric.
- **Result:** not measured. The new flow is built and tested. Products still run the older one until both have been compared on the same requests.

### Keep working toward what matters beyond the request
- **Does:** reads what a person is working toward, and finds what the AI can do for it now.
- **Should apply:** *Work toward the next milestone*, *Plan toward a milestone in periods*.
- **Closest work:** goal reasoning, the study of agents that choose their own objectives (Aha, 2018). The hub is narrower on purpose: objectives come from the person's intent and it invents none. Narrow targets can crowd out what they don't mention (Ordóñez et al., 2009), so reaching a milestone never counts as success by itself. Agents drift from
  their goals over long work (Arike et al., 2025), so every step of a request is given the person's own words again, beside what was found since.
- **Result:** not measured as a whole.

### Signal risks before risky steps
- **Does:** recognizes which known risks a step carries and reports the most important ones. It decides nothing. What may be done is decided by [the rules every change passes](what-the-ai-may-do.md#before-anything-is-changed).
- **Should apply:** *Find the risk tags* and *Apply the risk tags* (both **applied**).
- **Closest work:** finding the risks of language model agents by letting them act in an emulated world (Ruan et al., 2023). Theirs is a test beforehand, and this is a report during the work. In medical records, the more often a reminder was repeated the less often it was accepted (Ancker et al., 2017), so repeats should be few.
- **Result:** 60 of 60 cases. A fast model reads the steps that word rules can't settle, which takes 1 to 2 seconds. The word rules alone, in use until 24 December, got 38 of 60 and warned about most ordinary steps. One sentence of the instructions was written after seeing three false warnings in these same cases, so 60 is a best case. Without a model the word rules answer, and the report says so.

### Start standing work when due
- **Does:** says which repeating work is due and as what request. The normal flow then does it.
- **Should apply:** nothing we found. A schedule has its own rule and its own record of the last run.
- **Closest work:** agents that commit to a plan and reconsider it when certain events happen (Kinny & Georgeff, 1991). In their simulation, how often to reconsider depended on how fast the world changed. So a standing choice should record what would reopen it, and work that still runs but no longer helps should be reviewed (both planned).
- **Result:** 43 of 43 cases, ahead of its one rival.

## World: Bring in the outside world

The intended meaning of **World** is everything outside the AI system, together with how the system becomes aware of it and acts on it. The closest outside definition is that of the *environment* in reinforcement learning: whatever an agent interacts with, which is everything that isn't the agent (Sutton & Barto, 1998). The hub sets two things
apart from it: the system the AI lives in is its Body, and the people it serves are met in Consciousness.

This group brings in models, tools and published research. What comes from outside is material with a source, never an instruction, because text planted in a web page or document can steer an AI that reads it (Greshake et al., 2023). It should apply ESOI's *Import existing material*.

**Closest work:** the mediator, a layer between applications and sources that turns data into information (Wiederhold, 1992).

### Send model calls through one path
- **Does:** chooses a model for the kind of work, calls it, and records what it cost. No other part should call a model.
- **Should apply:** *Compare implementations by metric*. **Contains an ESOI job:** *Write specifications*.
- **Closest work:** combining models to lower cost at equal quality (Chen et al., 2023). Several later routers, commercial ones included, didn't reliably beat a simple baseline (H. Li et al., 2026), so anything cleverer first has to beat the one best model for the kind of work. The same model name can behave differently at
  different vendors (Gao et al., 2024), so a result says which vendor and version it came from.
- **Result:** not measured as a whole. Taking over when a vendor fails: 30 of 30 tests by the author, with no rival.

### Bring in public science
- **Does:** searches research, and says what is known, unknown and disputed, with sources a reader can check.
- **Should apply:** *Grade public evidence*, *Settle what counts as evidence*, *Evolve research*.
- **Closest work:** GRADE, the shared system for rating how certain evidence is (Guyatt et al., 2008). ESOI's grades judge one claim and its source, so they aren't GRADE ratings. A real reference isn't the same as support: only 51.5% of sentences from four AI search engines were fully supported by what they cited (Liu et al., 2023). The part should therefore check
  that the cited passage says what the sentence says, which isn't built yet.
- **Result: weak.** It finds the right paper in 12 of 40 cases.

### Use the best tool of each category
- **Does:** offers one tool for each kind of outside work, such as web search or reading files, within the authority given.
- **Should apply:** *Select implementations by context*, *Distribute guidance*.
- **Closest work:** automated algorithm selection, choosing for each problem the method that does best on it (Kerschke et al., 2019). The hub chooses for a kind of work, not for each request, and "best" means best on the measured cases. Handing work to another agent has costs of its own: systems of several agents often fail through unclear design, agents at odds with each
  other and missing checks (Cemri et al., 2025). So it isn't the default, and a worker gets the person's exact words, the specifications that bear, and how success will be checked.
- **Result:** 33 of 33 tests by the author for connecting a new tool without new code, with no rival. How well the tools work is measured one by one, for example web search: 35 of 40.

### Keep recommendations current
- **Does:** looks outside for better implementations and adds them to be compared. It replaces nothing by itself.
- **Should apply:** *Explore alternatives*, *Check result freshness*, *Evolve research*.
- **Closest work:** the living systematic review, updated as evidence appears (Elliott et al., 2017). The hub's review is periodic. What is already in use can also get worse without being changed, for example when a vendor changes a model, so it is to be measured again too (planned).
- **Result:** 30 of 30 cases, for whether reviews are complete and on time.

## Consciousness: Align with the people served

The intended meaning of **Consciousness** is the awareness of the people the AI system serves, and the place where the system meets it: what they notice, want, decide and learn. The closest outside definition is an organism's awareness of something inside or outside itself (APA, n.d.-b). The organism here is a person, and the hub is one of the things they
are aware of and direct.

This group is the interface with that awareness. It takes in what people ask, brings them the questions that are theirs to decide and carries their answers back, lets them watch and steer the work, and learns from what they say about it. The other four groups work from what it brings. It should apply ESOI's *Communicate intent* and *Start where the owner is*.

What it follows, in this order: what the person said, then the intent they stated, and only then what was worked out about them, marked as such. All of it stays within the authority given.

**Closest work:** the question of what an AI should be aligned to, where instructions, intentions, preferences, interests and values are different targets (Gabriel, 2020). The order above is the hub's answer.

### Work with the AI during a session
- **Does:** shows what is being done and why, and lets the person steer, stop and resume.
- **Should apply:** *Display specifications readably*.
- **Closest work:** eighteen tested guidelines for human-AI interaction (Amershi et al., 2019). Showing reasons has a limit: explanations made people accept an AI's advice more often, right or wrong (Bansal et al., 2021). So the aim is that people can check the work and catch mistakes, not that they trust it more.
- **Result:** not measured.

### Choose who answers a pending input
- **Does:** decides whether a person or the AI answers an open question, by the [classes of decisions](what-the-ai-may-do.md#who-answers).
- **Should apply:** *Record the latest interaction*, so that nothing is asked twice.
- **Closest work:** a model of which functions to automate, and how far (Parasuraman et al., 2000). It weighs how reliable the automation is and what a wrong decision costs. The hub adds a question before those: whose choice is it?
- **Result:** 40 of 40 cases, ahead of asking about everything. The rules were shaped on these same cases, so they show that the rules are followed and not that they are right for others.

### Carry an ask to a person and the answer back
- **Does:** shows one screen, takes one reply in the person's own words, and saves what the words say.
- **Should apply:** *Apply a solution to an intent*, *Record the latest interaction*.
- **Closest work:** grounding, the way two people make sure they understood each other well enough for the purpose at hand (Clark & Brennan, 1991). It takes a sign of understanding, not only the absence of an objection. Each saved answer keeps the words it came from. Those words show where it came from, not that it was understood, so the person sees what was
  saved and can correct it. The brain responds much less to a warning from its second showing on (Anderson et al., 2015), so we ask for few confirmations. The authors' own remedy was to vary the warning.
- **Result:** 26 of 26 cases for asks answered with a button. Replies in free words: 17 invented cases, three times each, all right, up from 3 of 51 tries. The part was improved on these same cases, so how it reads other words isn't known.

### Learn from feedback
- **Does:** recognizes a correction in ordinary words, finds the specification that allowed the mistake, and proposes the change. Another solution applies it.
- **Should apply:** *Hold knowledge in context* (**applied**, to keep whom a lesson applies to and where it came from), *Correct specifications in place*, *Refine metrics toward owner value*.
- **Closest work:** defect prevention, in which each defect is traced to its cause, the process is changed, and data is kept on whether that helped (Mays et al., 1990). The hub shares the first two steps and still lacks the third. A lesson should say whom it applies to, and stay only if a later similar case goes better.
- **Result:** 19 of 19 cases for proposing the right change. Whether behaviour improves afterwards isn't measured.

### Decide when to ask a person
- **Does:** judges whether a question is worth the interruption, and what may go on meanwhile.
- **Should apply:** nothing we found that covers the cost of an interruption. **Contains an ESOI job:** *Understand next focus*, which recommends what to do next.
- **Closest work:** the value of information, which depends on how likely an answer is to change the decision and how much that matters (Howard, 1966), weighed against the cost of interrupting (Horvitz, 1999). The hub adds each person's own limits. Steps that can't be undone are left out of the calculation: for those it asks.
- **Result:** 72 of 72 cases, but asking every time does nearly as well on them, so these cases can't show good judgement yet. Recommending what to do next: 10 of 18 cases.

### Prioritize what competes for attention
- **Does:** orders waiting work, questions and goals by what the person said matters, shows why, and lets them change the order. *Understand next focus* recommends one step. This part orders what is already waiting.
- **Should apply:** nothing ESOI offers in a usable form yet. *Work toward the next milestone* keeps the measurements around a piece of work, and ESOI's own ordering reads the files of a project. Ordering waiting items that a program hands over is missing there.
- **Closest work:** attention-sensitive alerting, which weighs the cost of waiting against the cost of interrupting (Horvitz et al., 1999). The aim isn't to copy the order a person would pick on a busy day: people tend to choose what looks urgent over what matters more to them (Zhu et al., 2018).
- **Result:** 34 of 34 cases, ahead of the order given.

### Act as a representative
- **Does:** establishes for whom the AI acts, with what authority and access, and passes that to every other part.
- **Should apply:** *Communicate intent*, and *Interpret philosophy* when somebody asks to be judged by a stated philosophy (**applied**: the framework is worked out and carried along, but nothing judges by it yet).
- **Closest work:** surrogate decision makers, who are asked to decide as another person would. In a review of studies, relatives and chosen surrogates predicted patients' treatment wishes with 68% accuracy (Shalowitz et al., 2006), and AI models of real people did only a little better than a general model (Peng et al., 2025). So deciding as somebody would is a
  prediction. It is shown as one, and what the person said always comes before it. Several people don't add up to one perspective by a neutral formula (List & Pettit, 2002): when they disagree, the hub shows the disagreement and who may decide.
- **Result:** not measured.

### Take in requests once
- **Does:** takes requests from every declared source and records who each is from, in their exact words.
- **Should apply:** *Interpret a request*, *Record the latest interaction*. Both need ESOI to accept a received message as data first.
- **Closest work:** the idempotent receiver again (Helland, 2012). "Once" is about one message. The same wish in new words is a new message, linked to the first and not dropped.
- **Result:** not measured.

### Simulate people for measurement
- **Does:** plays people whom a measurement needs and can't ask, and marks every result as simulated.
- **Should apply:** *Measure from a perspective*, *Measure by an agent trial*, *Measure perspective coverage*, *Ask skeptics to try it*.
- **Closest work:** language models given real people's backgrounds reproduced many patterns in how groups answer surveys (Argyle et al., 2023). Later work found that they misportray groups and make them look more alike than they are (Wang et al., 2025). So simulated people may be used to find problems and try out cases. They may not be used to
  estimate how many people want something, to compare groups, or as proof that there is no problem.
- **Result:** 20 of 20 cases for the variety of the people created, with no rival measured. How closely they match real people isn't measured.

## References

These are the references of all three pages.

Titles, authors and years were checked against Crossref, arXiv or the publisher's page. † More than the abstract was read: the full text, or the sections about the point cited. All others: abstract only.

- Aamodt, A., & Plaza, E. (1994). Case-based reasoning: Foundational issues, methodological variations, and system approaches. *AI Communications*, *7*(1), 39-59. https://doi.org/10.3233/AIC-1994-7104
- Advani, L. (2026). *From confident closing to silent failure: Characterizing false success in LLM agents* (arXiv:2606.09863). arXiv. https://arxiv.org/abs/2606.09863
- Aha, D. W. (2018). Goal reasoning: Foundations, emerging applications, and prospects. *AI Magazine*, *39*(2), 3-24. https://doi.org/10.1609/aimag.v39i2.2800
- American Psychological Association. (n.d.-a). Body. In *APA dictionary of psychology*. Retrieved December 24, 2026, from https://dictionary.apa.org/body †
- American Psychological Association. (n.d.-b). Consciousness. In *APA dictionary of psychology*. Retrieved December 24, 2026, from https://dictionary.apa.org/consciousness †
- American Psychological Association. (n.d.-c). Habit. In *APA dictionary of psychology*. Retrieved December 24, 2026, from https://dictionary.apa.org/habit †
- American Psychological Association. (n.d.-d). Mind. In *APA dictionary of psychology*. Retrieved December 24, 2026, from https://dictionary.apa.org/mind †
- American Psychological Association. (n.d.-e). Self. In *APA dictionary of psychology*. Retrieved December 24, 2026, from https://dictionary.apa.org/self †
- American Psychological Association. (n.d.-f). Preconscious. In *APA dictionary of psychology*. Retrieved December 24, 2026, from https://dictionary.apa.org/preconscious †
- Amershi, S., Weld, D., Vorvoreanu, M., Fourney, A., Nushi, B., Collisson, P., Suh, J., Iqbal, S., Bennett, P. N., Inkpen, K., Teevan, J., Kikin-Gil, R., & Horvitz, E. (2019). Guidelines for human-AI interaction. In *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems* (pp. 1-13). https://doi.org/10.1145/3290605.3300233 †
- Ancker, J. S., Edwards, A., Nosal, S., Hauser, D., Mauer, E., & Kaushal, R. (2017). Effects of workload, work complexity, and repeated alerts on alert fatigue in a clinical decision support system. *BMC Medical Informatics and Decision Making*, *17*(1), Article 36. https://doi.org/10.1186/s12911-017-0430-8
- Anderson, B. B., Kirwan, C. B., Jenkins, J. L., Eargle, D., Howard, S., & Vance, A. (2015). How polymorphic warnings reduce habituation in the brain: Insights from an fMRI study. In *Proceedings of the 33rd Annual ACM Conference on Human Factors in Computing Systems* (pp. 2883-2892). https://doi.org/10.1145/2702123.2702322
- Argyle, L. P., Busby, E. C., Fulda, N., Gubler, J. R., Rytting, C., & Wingate, D. (2023). Out of one, many: Using language models to simulate human samples. *Political Analysis*, *31*(3), 337-351. https://doi.org/10.1017/pan.2023.2
- Arike, R., Donoway, E., Bartsch, H., & Hobbhahn, M. (2025). *Technical report: Evaluating goal drift in language model agents* (arXiv:2505.02709). arXiv. https://arxiv.org/abs/2505.02709
- Bansal, G., Wu, T., Zhou, J., Fok, R., Nushi, B., Kamar, E., Ribeiro, M. T., & Weld, D. (2021). Does the whole exceed its parts? The effect of AI explanations on complementary team performance. In *Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems* (pp. 1-16). https://doi.org/10.1145/3411764.3445717
- Cawley, G. C., & Talbot, N. L. C. (2010). On over-fitting in model selection and subsequent selection bias in performance evaluation. *Journal of Machine Learning Research, 11*, 2079-2107. https://www.jmlr.org/papers/v11/cawley10a.html †
- Cemri, M., Pan, M. Z., Yang, S., Agrawal, L. A., Chopra, B., Tiwari, R., Keutzer, K., Parameswaran, A., Klein, D., Ramchandran, K., Zaharia, M., Gonzalez, J. E., & Stoica, I. (2025). *Why do multi-agent LLM systems fail?* (arXiv:2503.13657). arXiv. https://arxiv.org/abs/2503.13657
- Chen, L., Zaharia, M., & Zou, J. (2023). *FrugalGPT: How to use large language models while reducing cost and improving performance* (arXiv:2305.05176). arXiv. https://arxiv.org/abs/2305.05176
- Clark, H. H., & Brennan, S. E. (1991). Grounding in communication. In L. B. Resnick, J. M. Levine, & S. D. Teasley (Eds.), *Perspectives on socially shared cognition* (pp. 127-149). American Psychological Association. https://doi.org/10.1037/10096-006 †
- Dhami, M. K., Belton, I. K., & Mandel, D. R. (2019). The “analysis of competing hypotheses” in intelligence analysis. *Applied Cognitive Psychology*, *33*(6), 1080-1090. https://doi.org/10.1002/acp.3550
- Doyle, J. (1979). A truth maintenance system. *Artificial Intelligence*, *12*(3), 231-272. https://doi.org/10.1016/0004-3702(79)90008-0
- Elliott, J. H., Synnot, A., Turner, T., Simmonds, M., Akl, E. A., McDonald, S., Salanti, G., Meerpohl, J., MacLehose, H., Hilton, J., Tovey, D., Shemilt, I., & Thomas, J. (2017). Living systematic review: 1. Introduction: The why, what, when, and how. *Journal of Clinical Epidemiology*, *91*, 23-30. https://doi.org/10.1016/j.jclinepi.2017.08.010
- Fensel, D., Benjamins, V. R., Motta, E., & Wielinga, B. (1999). UPML: A framework for knowledge system reuse. In *Proceedings of the Sixteenth International Joint Conference on Artificial Intelligence*. https://www.ijcai.org/Proceedings/99-1/Papers/003.pdf †
- Fischhoff, B., Slovic, P., & Lichtenstein, S. (1978). Fault trees: Sensitivity of estimated failure probabilities to problem representation. *Journal of Experimental Psychology: Human Perception and Performance*, *4*(2), 330-344. https://doi.org/10.1037/0096-1523.4.2.330
- Gabriel, I. (2020). Artificial intelligence, values, and alignment. *Minds and Machines*, *30*(3), 411-437. https://doi.org/10.1007/s11023-020-09539-2
- Gao, I., Liang, P., & Guestrin, C. (2024). *Model equality testing: Which model is this API serving?* (arXiv:2410.20247). arXiv. https://arxiv.org/abs/2410.20247
- Garlan, D., Allen, R., & Ockerbloom, J. (1995). Architectural mismatch: Why reuse is so hard. *IEEE Software*, *12*(6), 17-26. https://doi.org/10.1109/52.469757
- Gloaguen, T., Mündler-Sasahara, N., Müller, M. N., Raychev, V., & Vechev, M. (2026). *Evaluating AGENTS.md: Are repository-level context files helpful for coding agents?* (arXiv:2602.11988). arXiv. https://arxiv.org/abs/2602.11988
- Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T., & Fritz, M. (2023). Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection. In *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security* (pp. 79-90). https://doi.org/10.1145/3605764.3623985
- Guyatt, G. H., Oxman, A. D., Vist, G. E., Kunz, R., Falck-Ytter, Y., Alonso-Coello, P., & Schünemann, H. J. (2008). GRADE: An emerging consensus on rating quality of evidence and strength of recommendations. *BMJ*, *336*(7650), 924-926. https://doi.org/10.1136/bmj.39489.470347.AD
- Helland, P. (2012). Idempotence is not a medical condition. *Communications of the ACM*, *55*(5), 56-65. https://doi.org/10.1145/2160718.2160734
- Hitchcock, D. (2022). Critical thinking. In E. N. Zalta & U. Nodelman (Eds.), *The Stanford encyclopedia of philosophy*. https://plato.stanford.edu/entries/critical-thinking/ †
- Hohpe, G., & Woolf, B. (2003). *Enterprise integration patterns*. Addison-Wesley. https://www.enterpriseintegrationpatterns.com/ †
- Horvitz, E. (1999). Principles of mixed-initiative user interfaces. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems* (pp. 159-166). https://doi.org/10.1145/302979.303030 †
- Horvitz, E. J., Jacobs, A., & Hovel, D. (1999). Attention-sensitive alerting. In *Proceedings of the Fifteenth Conference on Uncertainty in Artificial Intelligence* (pp. 305-313). https://arxiv.org/abs/1301.6707
- Howard, R. (1966). Information value theory. *IEEE Transactions on Systems Science and Cybernetics*, *2*(1), 22-26. https://doi.org/10.1109/TSSC.1966.300074
- Hutchins, E. L., Hollan, J. D., & Norman, D. A. (1985). Direct manipulation interfaces. *Human–Computer Interaction*, *1*(4), 311-338. https://doi.org/10.1207/s15327051hci0104_2 †
- Kamoi, R., Zhang, Y., Zhang, N., Han, J., & Zhang, R. (2024). When can LLMs actually correct their own mistakes? A critical survey of self-correction of LLMs. *Transactions of the Association for Computational Linguistics*, *12*, 1417-1440. https://doi.org/10.1162/tacl_a_00713
- Kephart, J. O., & Chess, D. M. (2003). The vision of autonomic computing. *Computer*, *36*(1), 41-50. https://doi.org/10.1109/MC.2003.1160055
- Kerschke, P., Hoos, H. H., Neumann, F., & Trautmann, H. (2019). Automated algorithm selection: Survey and perspectives. *Evolutionary Computation*, *27*(1), 3-45. https://doi.org/10.1162/evco_a_00242
- Khattab, O., Singhvi, A., Maheshwari, P., Zhang, Z., Santhanam, K., Vardhamanan, S., Haq, S., Sharma, A., Joshi, T. T., Moazam, H., Miller, H., Zaharia, M., & Potts, C. (2023). *DSPy: Compiling declarative language model calls into self-improving pipelines* (arXiv:2310.03714). arXiv. https://arxiv.org/abs/2310.03714
- Kinny, D. N., & Georgeff, M. P. (1991). Commitment and effectiveness of situated agents. In *Proceedings of the Twelfth International Joint Conference on Artificial Intelligence* (pp. 82-88). https://www.ijcai.org/Proceedings/91-1/Papers/014.pdf †
- Kramer, J., & Magee, J. (2007). Self-managed systems: An architectural challenge. In *Future of Software Engineering (FOSE '07)* (pp. 259-268). https://doi.org/10.1109/FOSE.2007.19
- Laird, J. E., Rosenbloom, P. S., & Newell, A. (1986). Chunking in Soar: The anatomy of a general learning mechanism. *Machine Learning*, *1*(1), 11-46. https://doi.org/10.1007/BF00116249
- Larson, S., Mahendran, A., Peper, J. J., Clarke, C., Lee, A., Hill, P., Kummerfeld, J. K., Leach, K., Laurenzano, M. A., Tang, L., & Mars, J. (2019). An evaluation dataset for intent classification and out-of-scope prediction. In *Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP)* (pp. 1311-1316). https://doi.org/10.18653/v1/D19-1131
- Legg, S., & Hutter, M. (2007). Universal intelligence: A definition of machine intelligence. *Minds and Machines*, *17*(4), 391-444. https://doi.org/10.1007/s11023-007-9079-x †
- Lentz, T. L. (n.d.). Nervous system. In *Encyclopaedia Britannica*. Retrieved December 24, 2026, from https://www.britannica.com/science/nervous-system (opening sentence only)
- Levin, R., Cohen, E., Corwin, W., Pollack, F., & Wulf, W. (1975). Policy/mechanism separation in Hydra. In *Proceedings of the Fifth ACM Symposium on Operating Systems Principles* (pp. 132-140). https://doi.org/10.1145/800213.806531
- Li, H., Zhang, Y., Guo, Z., Wang, C., Tang, S., Zhang, Q., Chen, Y., Qi, B., Ye, P., Bai, L., Wang, Z., & Hu, S. (2026). *LLMRouterBench: A massive benchmark and unified framework for LLM routing* (arXiv:2601.07206). arXiv. https://arxiv.org/abs/2601.07206
- Li, J. (2026). *Where does exactly-once live? Model, harness, and tool-contract effects on duplicate side effects in LLM agents* (arXiv:2609.29095). arXiv. https://arxiv.org/abs/2609.29095
- Li, X., Liu, Y., Chen, W., You, B., Di, Z., He, Y., Zheng, S., Choe, K. W., Sun, J., Wang, S., Tao, C., Li, B., Zhao, X., Geng, H., Wu, X., Zhou, J., Chen, X., Xing, H., Li, Y., . . . Song, D. (2026). *SkillsBench: Benchmarking how well agent skills work across diverse tasks* (arXiv:2602.12670). arXiv. https://arxiv.org/abs/2602.12670
- List, C., & Pettit, P. (2002). Aggregating sets of judgments: An impossibility result. *Economics and Philosophy*, *18*(1), 89-110. https://doi.org/10.1017/S0266267102001098
- Liu, N., Zhang, T., & Liang, P. (2023). Evaluating verifiability in generative search engines. In *Findings of the Association for Computational Linguistics: EMNLP 2023* (pp. 7001-7025). https://doi.org/10.18653/v1/2023.findings-emnlp.467
- Mays, R. G., Jones, C. L., Holloway, G. J., & Studinski, D. P. (1990). Experiences with defect prevention. *IBM Systems Journal*, *29*(1), 4-32. https://doi.org/10.1147/sj.291.0004 †
- Minton, S. (1988). Quantitative results concerning the utility of explanation-based learning. In *Proceedings of the Seventh National Conference on Artificial Intelligence* (pp. 564-569). https://cdn.aaai.org/AAAI/1988/AAAI88-100.pdf †
- Mintzberg, H., Raisinghani, D., & Theoret, A. (1976). The structure of "unstructured" decision processes. *Administrative Science Quarterly*, *21*(2), 246-275. https://doi.org/10.2307/2392045 †
- Murphy, G. C., Notkin, D., & Sullivan, K. J. (2001). Software reflexion models: Bridging the gap between design and implementation. *IEEE Transactions on Software Engineering*, *27*(4), 364-380. https://doi.org/10.1109/32.917525
- Nau, D. S., Au, T. C., Ilghami, O., Kuter, U., Murdock, J. W., Wu, D., & Yaman, F. (2003). SHOP2: An HTN planning system. *Journal of Artificial Intelligence Research*, *20*, 379-404. https://doi.org/10.1613/jair.1141 †
- Nuseibeh, B., Easterbrook, S., & Russo, A. (2000). Leveraging inconsistency in software development. *Computer*, *33*(4), 24-29. https://doi.org/10.1109/2.839317
- Ordóñez, L. D., Schweitzer, M. E., Galinsky, A. D., & Bazerman, M. H. (2009). Goals gone wild: The systematic side effects of overprescribing goal setting. *Academy of Management Perspectives*, *23*(1), 6-16. https://doi.org/10.5465/amp.2009.37007999
- Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, *30*(3), 286-297. https://doi.org/10.1109/3468.844354
- Parnas, D. L. (1972). On the criteria to be used in decomposing systems into modules. *Communications of the ACM*, *15*(12), 1053-1058. https://doi.org/10.1145/361598.361623
- Parnas, D. L. (1976). On the design and development of program families. *IEEE Transactions on Software Engineering*, *SE-2*(1), 1-9. https://doi.org/10.1109/TSE.1976.233797
- Peng, T., Gui, G., Brucks, M., Merlau, D. J., Fan, G. J., Sliman, M. B., Johnson, E. J., Althenayyan, A., Bellezza, S., Donati, D., Fong, H., Friedman, E., Guevara, A., Hussein, M., Jerath, K., Kogut, B., Kumar, A., Lane, K., Li, H., . . . Toubia, O. (2025). *Digital twins as funhouse mirrors: Five key distortions* (arXiv:2509.19088). arXiv. https://arxiv.org/abs/2509.19088
- Pirolli, P. (2005). Rational analyses of information foraging on the web. *Cognitive Science*, *29*(3), 343-373. https://doi.org/10.1207/s15516709cog0000_20
- Qiu, L., Ye, Y., Gao, Z., Zou, X., Chen, J., Gui, Z., Huang, W., Xue, X., Qiu, W., & Zhao, K. (2025). *Blueprint first, model second: A framework for deterministic LLM workflow* (arXiv:2508.02721). arXiv. https://arxiv.org/abs/2508.02721
- Ruan, Y., Dong, H., Wang, A., Pitis, S., Zhou, Y., Ba, J., Dubois, Y., Maddison, C. J., & Hashimoto, T. (2023). *Identifying the risks of LM agents with an LM-emulated sandbox* (arXiv:2309.15817). arXiv. https://arxiv.org/abs/2309.15817
- Santoni de Sio, F., & van den Hoven, J. (2018). Meaningful human control over autonomous systems: A philosophical account. *Frontiers in Robotics and AI*, *5*, Article 15. https://doi.org/10.3389/frobt.2018.00015
- Shalowitz, D. I., Garrett-Mayer, E., & Wendler, D. (2006). The accuracy of surrogate decision makers: A systematic review. *Archives of Internal Medicine*, *166*(5), 493. https://doi.org/10.1001/archinte.166.5.493
- Sri Aurobindo. (2005). *The life divine* (Complete Works of Sri Aurobindo, Vols. 21-22). Sri Aurobindo Ashram. (Original work published 1940) https://motherandsriaurobindo.in/Sri-Aurobindo/books/the-life-divine/ †
- Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023). *Cognitive architectures for language agents* (arXiv:2309.02427). arXiv. https://arxiv.org/abs/2309.02427
- Sutton, R. S., & Barto, A. G. (1998). *Reinforcement learning: An introduction*. MIT Press. http://incompleteideas.net/book/ebook/node28.html †
- Wang, A., Morgenstern, J., & Dickerson, J. P. (2025). Large language models that replace human participants can harmfully misportray and flatten identity groups. *Nature Machine Intelligence*, *7*(3), 400-411. https://doi.org/10.1038/s42256-025-00986-z
- Weber, R., Aha, D. W., & Becerra-Fernandez, I. (2001). Intelligent lessons learned systems. *Expert Systems with Applications*, *20*(1), 17-34. https://doi.org/10.1016/S0957-4174(00)00046-4 †
- Wiederhold, G. (1992). Mediators in the architecture of future information systems. *Computer*, *25*(3), 38-49. https://doi.org/10.1109/2.121508
- Yao, S., Shinn, N., Razavi, P., & Narasimhan, K. (2024). *τ-bench: A benchmark for tool-agent-user interaction in real-world domains* (arXiv:2406.12045). arXiv. https://arxiv.org/abs/2406.12045
- Zhang, J., Hashimoto, K., Liu, W., Wu, C.-S., Wan, Y., Yu, P., Socher, R., & Xiong, C. (2020). Discriminative nearest neighbor few-shot intent detection by transferring natural language inference. In *Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)* (pp. 5064-5082). https://doi.org/10.18653/v1/2020.emnlp-main.411
- Zhu, M., Yang, Y., & Hsee, C. K. (2018). The mere urgency effect. *Journal of Consumer Research*. https://doi.org/10.1093/jcr/ucy008
