# Muscle Memory and its analogy

Muscle Memory is named after the body's motor memory on purpose. The analogy is a check: if the part does what practiced movement does, it is probably doing its job, and anyone can read what to expect from it. What matters in the end is the job. Where the part does not do what the body does, the table says why.

The job: a common request is carried out by the operation the system already supports for it, with the reply that operation supports, instead of being planned or coded from scratch. It sits in Body because what moves its metric is the system's own data model and code (its operations), not the outside world, model accuracy or alignment with people.

| What practiced movement does in a living body | What this part does | Same or different, and why |
|---|---|---|
| A movement practiced many times runs without deliberation | A request close to what a declared operation serves recalls that operation, with the exact call, its parameters and the response it supports, before anything is planned | Same in kind. The practice is a declaration the system writes once, not repetition that happens to the part |
| The conscious mind picks the goal; it does not pick each muscle | The Mind or planner still decides whether to use a recalled operation. The part only offers candidates, best first, each with a score and a reason | Same. A keyword rule must never gate control flow, so the part never decides that a request is handled; it ranks and the Mind chooses |
| The body stores what it learned by doing | The operations are declared by the consumer (`name`, `when`, `examples`, `call`, `parameters`, `response`, `read_only`); the part learns nothing | Different, on purpose. What the system supports is a fact about its code and data model, so it is declared and checked, not inferred. Learning from what was done is Neural Pathways, a different part with a different sibling set |
| The movement happens in the muscles | Recalling does not run anything; the consumer, or a tool, runs the call | Different. Running changes the world and may need consent, so the part that remembers must not be the part that acts |
| A movement is smooth, and a stumble shows | A recalled operation names what its reply contains, so the consumer can check the reply against it | Same in kind. The `response` description is what makes a wrong reply visible |
| Unpracticed movements are not reflexes: nothing fires for a task never learned | A request no declared operation is close to recalls nothing; a floor on the closeness keeps unrelated requests empty | Same |
| The same hand can learn a new movement | A new operation is a new declared entry, recalled as soon as it is declared | Same, and quicker: nothing has to be repeated |
| Body parts keep their own roles (the nerves that connect, the senses that tell where things are) | Hands keeps enduring integrations accessible and used and does not say which operation serves which request; Internal Context says where data lives; Intake Sources says where requests come from; Tools calls any tool in general | Same. Each sibling answers a different question, and none of them says which operation serves a request or what reply it supports |

## What is built

One arm, `declared_operations`, ranks the declared operations by TF-IDF cosine of the request against each operation's `when` and `examples`, with a floor. It makes no model call and reads no environment. A model arm that judges meaning, so a request with none of the declared words is still matched, is the untried alternative.

## Checking that it does the job

`metric-muscle-memory` scores invented neutral cases on two made-up systems (a calendar-and-tasks app and a notes app): the share of supported requests whose correct operation is recalled first, and the share of unsupported requests that recall nothing. The cases are in `evaluation/muscle_memory/build_cases.py`. When this page and the built behaviour disagree, fix the page or the part and say which.
