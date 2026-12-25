# How each part of the hub relates to ESOI

This page says how each part **should** relate to ESOI. It is the target the hub is being changed toward, so a line that the code doesn't
meet yet is work to do, not a mistake on this page. [How to tell that it is true](#how-to-tell-that-it-is-true) says what to look at.

It covers the five top solutions and every solution one level below them. Deeper solutions follow the one they sit in.

## In short

**ESOI is the instruction manual. The hub is who carries it out with AI.**

- ESOI says what a step is for, what it takes and gives, in which order steps come, what may not be skipped, and how anyone can tell
  that it went well. It calls no model and never interprets a person's words.
- The hub reads, judges, compares, writes and acts. It decides which model, prompt or tool does the work.
- A product connects its own data, operations and permissions. It handles no request itself.

So the test for each part is: *if ESOI already says how this is done, the hub follows it and writes no second version. If it takes
judgement, the hub does it and ESOI holds what it must achieve.*

## Four ways a part can relate to ESOI

| Relation | What it means | Who holds the rules | Who does the work |
|---|---|---|---|
| **Carries out** | ESOI has a step that needs judgement, and this part does that step | ESOI | The hub |
| **Adopts** | ESOI defines the solution and its metric, and the hub offers implementations of it that compete | ESOI | The hub |
| **Applies** | The part uses an ESOI solution with values of its own | ESOI | ESOI's code, or the hub's where judgement is needed |
| **Adds** | ESOI has nothing for this job, because it is about AI or a connected system | The hub's own specification | The hub |

ESOI's steps, named in the tables below, are: *Say what is on your mind*, *Gather*, *Show*, *Compare*, *Choose*, *Apply*, *Run* and
*Look back*. Other names in italics are ESOI's solutions.

A part can have more than one relation. A part that only **adds** still has everything in the next section.

## What holds for every part

1. **Its specification is where it is defined.** Purpose, problems, ideals and metric are written once, beside the code. Documents and
   prompts are made from it or point to it.
2. **Its implementations compete on its metric**, and the metric's result selects one. Nobody's preference does.
3. **Its prompts are formed from its specification.** To change what a model is told, change the specification.
4. **Its code follows [ESOI's practices](https://github.com/JoshuaMathias/evolvable-structure/blob/main/docs/how-to/write-code-that-can-keep-improving.md)**: one
   function shows the order, functions are small, objects are typed, and each promise has a case. Its implementations name the practice
   they follow (`evolve-python-code`).
5. **What it learns is kept as knowledge on the solution it is about**, and is there the next time that solution is used.
6. **A person is asked only for values they really choose.** A limit has a default. What differs at each use is an input, and the
   operator finds it out.

## The Self: Run the parts as one whole

`run-the-parts-as-one-whole` **applies** ESOI's *Run a solution flow*: what the flow shows, what it does and what it records are one
and the same. Handling a request is one function that reads as its steps, and every step is a solution. A request is itself served by
applying solutions, never by a path outside them.

| Solution | Relation | What ESOI gives | What the hub does |
|---|---|---|---|
| Assemble the whole hub | Applies *Assemble systems by interface*, *Select implementations by context*, *Promote the best implementation* | How parts are found by name, chosen by result and put together, and why a start fails | Names its parts and their options. It has no assembly or selection logic of its own |
| Verify system integrity | Applies *Check the structure rules*, *Measure implementations on real cases*, *Verify dependent systems* and the measuring solutions | The rules, the way to measure, and which results still describe the code | Adds what only an AI system needs: a world for a request to act on, and a comparison of what the system said it did with what it did |
| Define each part's role | Applies *Write specifications*, *Map parts to purposes*, *Assess how a structure divides work* | Purpose and what is out of scope, and how well the division works | Nothing beside it. A part's role is its specification, and the hub reads it from there |

## Body: Fit the hub to a system

`fit-the-hub-to-a-system` **applies** ESOI's *Apply a solution to an intent*. Connecting a system means applying the hub's solutions to
it: each thing the system declares is the answer to an application question, kept as an applied solution. It needs no other kind of
configuration for what a person decides, and a second system changes answers, not code.

| Solution | Relation | What ESOI gives | What the hub does |
|---|---|---|---|
| Match requests to labeled examples | Applies *Label cases*, *Check answers against labels* | What a case and its label are, who may set a label, and how answers are checked on unseen cases | Finds the examples most like a request. The examples are the same kind of case a metric uses, kept apart from the ones that measure |
| Make integrations accessible to the AI | Carries out ESOI's step *Run* | A line with its values, its operator and what to know | Does the operation when the operator is AI or an automation, finds out the inputs, and reports what the connected system said happened |
| Declare and read request sources | Adds. Applied like any solution | The questions a system answers once, when it is connected | Listens to each source and hands every request on in the person's exact words |
| Give the AI a system's internal context | Applies *Hold intent specifications*, *Hold knowledge in context* | One place that holds what a person or system wants, does and has learned | Reads those specifications first, as the main context. Cards and search cover what no specification holds |
| Answer requests with practiced operations | Carries out *Run*, again and again, for one choice | A choice that stands until something it rests on changes | Repeats what was already chosen and answered, without planning or asking again, and stops when the reason for it is gone |

## Intelligence: Turn a request into a response

`turn-a-request-into-a-response` **carries out** ESOI's steps for a request: gather the options, show, compare, choose, apply, run, look
back. Few requests need all seven. When there is one option, or the person has said what they want done, it goes straight to applying.
A question that needs no solution gets an answer and nothing more.

| Solution | Relation | What ESOI gives | What the hub does |
|---|---|---|---|
| Think critically about a request | Carries out *Compare* and *Look back*. Adopts *Choose approaches by likelihood*. Applies *Ground problems in context*, *Judge context sufficiency* | The question "is this better than the best other thing you could do now?", what counts as enough evidence, and what success is measured by | Judges each option against the strongest others, says what success means before the work and checks it after, resting each verdict on quoted evidence |
| Prepare information for the Mind | Carries out *Gather*. Adopts *Find an applicable solution*, *Measure solution applicability*. Applies *Identify relevant solutions*, *Consider existing solutions*, *Search specifications* | What counts as an option, and what must be considered before anything new is made | Finds the solutions, knowledge and records that bear on a request by meaning, thinks of options nobody wrote down, and shows how much was left out |
| Plan and respond to a request | Carries out *Apply* and *Run*. Applies *Reuse unchanged outputs* | What a line of work holds: the solution, its values, its operator, what to know and how to tell that it worked | Makes a plan whose pieces are applied solutions, gives each to its operator, does what is AI's, and writes the reply. It redoes only what changed |
| Keep working toward what matters beyond the request | Applies *Work toward the next milestone*, *Plan toward a milestone in periods* | The intent, its milestones, how far its metric is, and what comes next | Reads objectives from the intent, keeps no second list of goals, and moves the next milestone with work AI can do now |
| Signal risks before risky steps | Applies *Find the risk tags*, *Apply the risk tags*, *Check the structure rules* | The known risks of a solution or a change, and what is known about each | Recognizes in a live request which risks are present, and says the most important ones before a step that can't be undone |
| Start standing work when due | Carries out *Run* for choices that repeat | Which choices stand, how often they run, and what reopens them | Notices that something is due and starts it. It chooses nothing new. When a choice no longer holds, it says why and has it chosen again |

## World: Bring in the outside world

`bring-in-the-outside-world` **applies** ESOI's *Import existing material*: what comes from outside is material with a source. It becomes
a specification, knowledge or a value only through the same steps as anything else.

| Solution | Relation | What ESOI gives | What the hub does |
|---|---|---|---|
| Send model calls through one path | Adds. Applies *Compare implementations by metric*, *Reuse unchanged outputs* | The specification every prompt is made from, and results to choose a model by | Forms the prompt, picks the model for its tier, makes the call and records its cost. This is the only place where a model is called. ESOI has none |
| Bring in public science | Applies *Grade public evidence*, *Settle what counts as evidence*, *Evolve research* | How strong a source is, and how a finding is found again when what it rests on changes | Searches, reads and cites, and says what is known, unknown and disputed |
| Use the best tool of each category | Applies *Select implementations by context*, and *Distribute guidance* when work goes to an agent | How the best tool for a context is chosen, and the guidance a worker needs | Runs tools within the authority given. A worker gets the specifications that bear on its task, not an instruction to go and read ESOI |
| Keep recommendations current | Applies *Explore alternatives*, *Check result freshness* | When a result no longer describes what it measured, and whether exploring paid off | Looks outside for better implementations and adds them to be compared. It never replaces a selection by itself |

## Consciousness: Align with the people served

`align-with-the-people-served` **carries out** ESOI's *Communicate intent* and *Start where the owner is*. ESOI says whose perspective an
intent holds (one person, several together, an organization, or something abstract but specific), and that what a person said, what was
worked out from it and what was only suggested stay apart. The hub does the listening.

| Solution | Relation | What ESOI gives | What the hub does |
|---|---|---|---|
| Work with the AI during a session | Applies *Display specifications readably*, *Follow application steps* | What each solution is called, what it is for, and which step comes next | Shows which solution is being worked on and why, and lets the person stop or change it at any point |
| Carry an ask to a person and the answer back | Carries out *Show*, *Choose* and the confirming part of *Apply* | The items to show with their exact field, who may answer, and what an answer may change | Shows one screen, takes one reply in the person's own words, and saves only what those words say. Never answers in their place |
| Learn from feedback | Carries out *Look back*. Applies *Correct specifications in place*, *Refine metrics toward owner value*, *Hold knowledge in context* | Where a lesson belongs: a value, knowledge on a solution, a metric or a specification | Recognizes feedback in ordinary words, finds which of those it is about, and proposes or makes the change there. It keeps no separate memory of lessons |
| Decide when to ask a person | Adopts *Understand next focus*. Applies *Judge context sufficiency* | What is still open, whose choice each thing is, and that nothing is recommended without its reason and the strongest other option | Judges which question is worth the interruption, goes ahead on the rest and says so, and offers the next focus with its reason |
| Prioritize what competes for attention | Applies the same comparison as *Understand next focus*, to many things at once | Milestones, and how options are compared | Puts waiting work, asks and goals in the order the person would. *Understand next focus* recommends one step, and this orders what is already waiting |
| Act as a representative | Applies *Interpret philosophy*, *Instruct as the author* | Whose perspective it is, how to judge as that person would, and what they said that nothing may override | Speaks and decides from that perspective, within the authority given. An operator carries out. It never becomes the person whose intent it is |
| Take in requests once | Carries out ESOI's first step, *Say what is on your mind*. Applies *Interpret a request*, *Record the latest interaction* | A place for the exact words, and what was last offered and what became of it | Takes words of any length from any surface, once, and works out which solutions, answers or acts they mean |
| Simulate people for measurement | Applies *Measure from a perspective*, *Measure by an agent trial*, *Measure perspective coverage*, *Ask skeptics to try it* | Which perspectives a measurement needs, what each is asked, and the form of the result | Plays each perspective, and marks every result as simulated. It is never counted as a real person's answer |

## What the hub never does

- **Repeat an ESOI rule in its own words or code.** If the rule is missing or wrong, it is changed in ESOI, for everyone.
- **Keep a second home** for goals, preferences, lessons or roles that a specification already holds.
- **Decide what is a person's to decide.** AI, a deadline or a program never answers for them unless they handed that choice over.
- **Recommend without comparing.** A recommendation carries its reason, the strongest other option and how many it was compared with.

ESOI in turn never calls a model, and never names an AI hub or a connected product. See
[what belongs where](https://github.com/JoshuaMathias/evolvable-structure/blob/main/docs/explanation/what-belongs-where.md).

## How to tell that it is true

| Statement | What to look at |
|---|---|
| A part applies, adopts or carries out an ESOI solution | The implementation names it in `uses_solution_ids`, and its code calls it. A name without a call isn't enough |
| ESOI's rule has one version | No function in the part would read the same with the words about AI taken out |
| Every request goes through solutions | The record of any request names the solution of each step, and there is one function where the order can be read |
| Prompts come from specifications | No prompt text stands in the code |
| A lesson reaches the next use | Give feedback once, make a similar request, and see the knowledge in what the model was given |
| Only the person's words settle their answers | Every kept answer points to the words it came from |
| The parts are better this way | Their metrics, on the same cases as before. This page proves nothing by itself |

When a solution at these two levels is added, renamed or removed, its row changes here in the same commit.
