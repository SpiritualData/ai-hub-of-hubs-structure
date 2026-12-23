# Where each part of the hub lives

The top of `hubofhubs/` shows five folders and the registry. Everything else sits beneath the solution it implements, next to the
specifications that describe it.

```
hubofhubs/
  self/            The Self: the parts working as one whole
  body/            Body: the system's form and internal context
  intelligence/    Intelligence: processing information
  world/           World: the outside and interaction with it
  consciousness/   Consciousness: adapting to the humans
  registry/            the registry data (CSV with dated sources), read by the Learning code
  __init__.py          the package entry (run, assemble, Binding)
```

## The rule

A container folder holds one folder for each of its second-level solutions. A solution's folder holds its specifications
(`solutions.csv`, `implementations.csv`, `metrics.csv`, and `problems.csv` and `ideals.csv` where it has its own), the generated
`README.md`, its `interface.py` (the Protocol the solution declares), and the code of its arms, beside the specifications that name them in
`artifacts`. A solution with parts of its own has a folder for each part, and when those parts need their own paragraph and diagram
the solution's folder is a sub-intent with an `intent.csv`.

- Four of Intelligence's solutions are sub-intents: `mind/`, `higher_mind/`, `subconscious/`, `critical_thinking/`. Two of World's
  are: `tools/` and `model_plumbing/`.
- Each container has a `flow.py` that holds the composition arm of the container (the order in which it calls its parts). A
  sub-intent has its own `flow.py` (`mind/flow.py`, `higher_mind/flow.py`, `critical_thinking/flow.py`, `tools/flow.py`).
- The cross-container flow lives in `self/respond.py`; the step plumbing every flow uses (`take`, `Step`) is
  `self/steps.py`; the assembly (resolution, needs, the one-line `run`) is `self/assembler/`.
- Helper code that belongs to no arm of its own sits in the lowest folder that all its users share, with a plain name:
  `world/tools/deep.py` (what a goal run returns, used by file editing, operations and agent sessions),
  `body/internal_context/run_store/` (run records), `intelligence/subconscious/context_retriever/assemblers/` and
  `context_cards/`, `intelligence/mind/delegation/overseer/`.

## Where things went

| Was | Is |
|---|---|
| `seats.py` | one `interface.py` per solution, beside its code |
| `flows.py`, `whole.py`, `areas.py` | `flow.py` of each container or sub-intent, `self/respond.py`, `self/assembler/zero_config.py`, `world/learning/registry_research.py`, `self/integrity/audit.py` |
| `act/` (retired word) | `world/tools/file_editing`, `connected_system_operations`, `file_reading` |
| `deep/` | `world/tools/delegated_agent_sessions` |
| `websearch/`, `science/` | `world/tools/web_search`, `world/science` |
| `models/`, `tiers.py` | `world/model_plumbing/vendor_model_caller`, `model_tier_chooser`, `via_vendor.py` |
| `recall/` | `body/internal_context/card_store` (the store and its upkeep), `intelligence/subconscious/local_file_context/cards_from_files`, `context_retriever/context_cards`, `context_retriever/assemblers` |
| `retrieval/` | `intelligence/subconscious/context_retriever` |
| `orchestrate/` | `intelligence/mind/{context_intake,planner,delegation,response_writer}`, `critical_thinking/metric_translation` |
| `critique/` | `intelligence/critical_thinking/{goal_completion,response_quality}` |
| `consciousness/`, `terminal/`, `quality.py` | `consciousness/{representatives,judgment_calls,request_intake,ai_session_experience}` (the terminal is `ai_session_experience/terminal_experience`) |
| `intake/` | `body/intake_sources` |
| `proactivity/`, `risk.py`, `consent_gate.py`, `signals.py` | `intelligence/proactivity`, `intelligence/nervous_system` (the overseer is a helper of Delegation) |
| `ports/` | beside the solution each Protocol serves (`world/tools/deep.py`, `world/model_plumbing/model.py`, `body/internal_context/context.py`, `consciousness/ai_session_experience/terminal_experience/trace.py`, ...) |
| `evidence_summary.py`, `measure.py`, `doctrine.py` and the generators | `self/integrity` |

## Why it is shaped this way

Specifications beside code (`esoi specs place --apply`) put each specification in the folder of the code its row names, so moving code moves its
specification with it. The sub-intent mechanism of `esoi.toml` (`[records] beside_code`, `arm_folders`) lists the nested folders.
A reader who opens a solution's folder finds what it is for, how it is measured and what runs it, in one place.

## Places a change can go

- **The Self** (`self/`): the parts working as one whole: assembly, the order of the flow and checking what the system says about itself.
- **Body** (`body/`): the system's form and internal context: what it stores, what it is connected to and what comes in.
- **Intelligence** (`intelligence/`): processing information: the mind (handling a request), higher mind (objectives, guidance, long-term memory), subconscious (retrieval and context), critical thinking (checking and judging the work), proactivity and the nervous system.
- **World** (`world/`): outside systems and interaction with them: tools, calling models, research and learning from outside.
- **Consciousness** (`consciousness/`): adapting to the people served: who is represented, judgment calls, request intake and what a person sees.
- **Registry** (`registry/`): dated, sourced facts about other products and libraries.
- **A solution's own folder**: its specifications, interface, arms and tests. A new behaviour is first a case, a metric stage, an arm or a flow step of an existing solution.
- **The esoi library**: general selection, assembly, measuring and checking that any adopter could use.
- **The consuming product**: its own data, prompts, settings, keys and the arms only it needs. The hub never imports a consumer.
