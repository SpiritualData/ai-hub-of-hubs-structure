# Neural Pathways and its analogy

Neural Pathways is named after the paths of the nervous system that a use strengthens. The analogy is a check: if the part does what a used path does, it is probably doing its job, and anyone can read what to expect from it. What matters in the end is the job. Where the part does not do what the nervous system does, the table says why.

The job: improve the efficiency and reliability of common context gathering and tool calls by learning what is commonly done. For a request it offers the steps (context reads and tool calls) that similar earlier requests took and that served an answer that met its goal, so the consumer can run the reads before the Mind plans, saving a planning round, and show the usual tool calls as a hint. It sits in the Subconscious because it prepares a request before the Mind asks.

| What a living nervous system does | What this part does | Same or different, and why |
|---|---|---|
| A path used often conducts faster (myelination) | A step gains `similarity * 0.5 ** (age_days / half_life)` for each similar earlier request that took it and met its goal, so a step used often ranks higher | Same in kind. The gain is a plain sum a reader can recompute, not a biological process |
| Cells that fire together wire together (Hebbian learning) | Steps taken together in a request that met its goal are each strengthened for requests worded like it; a step is not tied to the others, so it can be offered alone | Different. Only the step and the request wording are linked, so the offered list stays small and each step can be checked on its own |
| A path laid down by repetition, not by one firing | A step is offered only when at least two distinct similar requests that met their goal took it (`MIN_SUPPORT`), so one exploratory read is never replayed | Same. A habit needs repeats; one trial is not evidence of a habit |
| A path that no longer serves weakens | A step taken in a run that did not meet its goal loses a share of what the same run would have added, and a step below a floor is dropped | Same in kind. Failure is recorded by the consumer as `met: false`, because only the consumer knows whether the goal was met |
| Unused paths are pruned | A step whose last uses are old fades with a 14-day half-life until it falls below the floor and is never offered | Same. The half-life is set by reading, not fitted, and the metric has a fading case |
| A path learned in one setting is not fired in another | An entry whose `scope_tags` share nothing with the turn's tags (when both have tags) is ignored, so a step learned in one project's conversation is never served in another's | Different, and needed. A body has one skin; a hub serves many people and projects, so scope is part of the path |
| The signal runs the muscle | The part runs nothing. The consumer runs the `read` steps through its own read executor and shows the `tool` steps as a hint; a mutating tool call is never run by this part | Different. A read can be run ahead safely; a call that changes something needs the Mind's decision and a person's consent where one is due |
| The nervous system keeps its own record in its own tissue | The part stores nothing; the consumer passes its log in as `history`, as Intuition's co-taken arm does | Different. Where the log lives and who may read it is the consumer's decision |
| A reflex is the same path every time | The part offers candidates; the Mind may take or ignore them, and the answer never depends on the part (it is a supporting step that cannot fail the answer) | Different. A learned path can be wrong, so the answer must stand without it |
| Reflexes do not guess the next stimulus | The part maps a request to its steps; it does not predict the next request in time, and a consumer anticipation engine that does is a different job | Different on purpose. The question here is what steps this request needs, not what will be asked next |

## What is built

Two arms. `strengthened_paths` does the learning above with no model call and no environment read. `no_pathway` offers nothing, so the metric compares learning against not learning. A model arm that judges which steps mattered is the untried alternative.

## Checking that it does the job

`metric-neural-pathways` scores invented neutral cases built from a synthetic history of a made-up calendar-and-tasks app and a made-up notes app: precision and recall of the offered steps against the steps a held-out request needed, with cases for repetition, a single exploration, fading, failed runs, dissimilar requests and another scope. The cases are in `evaluation/neural_pathways/build_cases.py`. When this page and the built behaviour disagree, fix the page or the part and say which.
