# AI Hub of Hubs Structure

## The best AI tool for each job, picked by measurement. Your code stays the same.

An AI that helps people needs many jobs done well. This hub keeps competing tools, code and models for each job, tests them on the same cases and switches when one wins clearly.

<!-- counts:start -->
**123 solutions** · **307 alternative implementations** · **135 metrics**. 108 solutions have an implementation selected; where rivals have been measured, the metric picks it.
<!-- counts:end -->

```mermaid
flowchart TB
  subgraph SELF["The Self: keeps the parts whole and honest"]
    CON["Consciousness<br/><i>the people it works for</i>"]
    subgraph INT["Intelligence"]
      SUB["Subconscious<br/><i>finds what is needed</i>"]; HIGHER["Higher Mind<br/><i>keeps the long view</i>"]; CRIT["Critical Thinking<br/><i>checks the result</i>"]; NERV["Nervous System<br/><i>flags risk</i>"]
      MIND["Mind<br/><i>plans and writes</i>"]; PRO["Proactivity<br/><i>starts due work</i>"]
    end
    BODY["Body<br/><i>your system and its data</i>"]; WORLD["World<br/><i>models, search, tools</i>"]
  end
  CON -- "request and authority" --> MIND
  BODY -- "your data" --> SUB
  WORLD -- "tools and models" --> MIND
  SUB -- "context" --> MIND
  HIGHER -- "objectives" --> MIND
  CRIT -- "success test" --> MIND
  NERV -- "risks" --> MIND
  PRO -- "what is due" --> CON
  MIND -- "report to decide on" --> CON
```

**The hub is organised as a being.** A request flows from Consciousness (who is asking, with what authority) to Intelligence (understand, plan, act, check), drawing data from Body and tools from World.

```bash
pip install "hubofhubs[web,gemini,bm25] @ git+https://github.com/SpiritualData/ai-hub-of-hubs-structure.git@v0.7.35"
```

Vision: **AI builders have consistent interfaces for whatever the current best AI solutions are, to adapt only what is unique to their project.** Built for and used by [Quest AI Runner](https://github.com/SpiritualData/quest-ai-runner).

## Alternatives compared

The areas people ask about most, best first. These are the hub's own runs, not public leaderboards, and close rows on few cases are not proven different. ✓ marks the one in use, chosen at each area's deciding stage, which can lag the newest runs. All other areas: [leaderboard](docs/reference/leaderboard.md) and [what is measured today](docs/reference/status.md).

<!-- compared:start -->
### AI harnesses

The loop that carries out a long task: Claude Code, opencode, the hub's own loops. Score: Hard tasks finished, with their cost and time in the score.

| # | Alternative | Model | Result | Cost per case | In use |
|---|---|---|---|---|---|
| 1 | Claude Code, Steerable Session | claude-haiku-5-5 | score 1.00, 9 of 9 cases | $0.0086 |  |
| 2 | Opencode in the Hub's Wrapper | claude-haiku-5-5 | score 0.89, 8 of 9 cases | $0.0072 |  |
| 3 | Opencode, One Shot | claude-haiku-5-5 | score 0.89, 8 of 9 cases | $0.0081 |  |
| 4 | Hub's Frame on the Model's Own Tool Loop | claude-haiku-5-5 | score 0.89, 8 of 9 cases | $0.0075 | ✓ |

7 compared on the same 9 cases; latest run 2026-11-11.

**In use: Hub's Frame on the Model's Own Tool Loop.** A rival leads on the runs that decide (0.928 against 0.893), but the gap could be chance and this one costs less per case, so it stays until a rival wins clearly.

### Terminal UIs

The screen a person works in: how a session is drawn and steered. Score: Scripted terminal sessions drawn and steered right, then how readable the screen is.

| # | Alternative | Result | Cost per case | In use |
|---|---|---|---|---|
| 1 | Opencode Client Session (the stock opencode terminal draws the hub over its own HTTP API) | score 0.96, 5 of 6 cases | free | ✓ |
| 2 | ACP Client Session (an existing agent terminal draws the hub) | score 0.92, 5 of 6 cases | free |  |
| 3 | Live Session (reference terminal) | score 0.89, 5 of 6 cases | free |  |

6 compared on the same 6 cases; latest run 2026-11-12.

### Context management: Finding the right files

The Subconscious picks what a request needs from the files, cards and memory. Score: The needed text is among what is shown within a token budget, with little noise.

| # | Alternative | Result | Cost per case | In use |
|---|---|---|---|---|
| 1 | Rare Named File Floor Search with a Mean Units per File Cap Where No Cap Can Be Learned | score 0.72, 235 of 395 cases | free | ✓ |
| 2 | Fallback Outline Search with a Floor per File Kind | score 0.71, 235 of 395 cases | free |  |
| 3 | Fallback Outline Search with a Floor and Rare Named Files | score 0.71, 235 of 395 cases | free |  |

47 compared on the same 395 cases; latest run 2026-12-01.

### Context management: Cards built from files

The cards that let the Subconscious recall a folder. Score: The file a task needs is among the first three a builder's cards show.

| # | Alternative | Result | Cost per case | In use |
|---|---|---|---|---|
| 1 | Import Graph Topic Cards | score 0.61, 115 of 252 cases | free | ✓ |
| 2 | Cochange Topic Cards | score 0.58, 102 of 252 cases | free |  |
| 3 | Topic Cards Replay | score 0.42, 42 of 252 cases | free |  |

9 compared on the same 252 cases; latest run 2026-12-29.

### Models for the tiers: The fast tier

Which model does the fast roles (classification, choosing files) as well as the tier above. Score: The pooled cases of the fast roles, with cost in the score.

| # | Model | Result | Cost per case | In use |
|---|---|---|---|---|
| 1 | gpt-6-luna | 96%, 108 of 112 cases | $0.0001 |  |
| 2 | gpt-6.1-terra | 95%, 106 of 112 cases | $0.0010 |  |
| 3 | gpt-6.1-sol | 95%, 106 of 112 cases | $0.0014 |  |

3 compared on the same 112 cases; latest run 2026-11-10.

None of these rows is selected directly: *Choose a model for each tier* picks among them by its own metric.

### Models for the tiers: Hard reasoning

How current models do exact-answer competition maths, one prompt for all. Score: Problems with the right final answer.

| # | Model | Result | Cost per case | In use |
|---|---|---|---|---|
| 1 | claude-haiku-5-5 | 100%, 30 of 30 cases | - |  |
| 2 | claude-opus-5-5 | 97%, 29 of 30 cases | - |  |
| 3 | deepseek-flash | 93%, 28 of 30 cases | $0.0072 |  |

8 compared on the same 30 cases; latest run 2026-10-31.

None of these rows is selected directly: *Choose a model for each tier* picks among them by its own metric.
<!-- compared:end -->

## Try it

This runs the whole flow offline, with no key:

```pycon
>>> import hubofhubs, pathlib
>>> records = pathlib.Path(hubofhubs.__file__).parent        # the hub's own records: the files Body declares as the system's data
>>> system = hubofhubs.assemble(options={"give-the-ai-a-systems-internal-context": {"root": str(records)}}, environ={})   # no key, no network
>>> result = system["run-the-parts-as-one-whole"].respond("Explain what Judgment Calls decides for a person")
>>> print("[file consciousness/judgment_calls/" in result.answer)   # the answer is built from the files the retriever picked
True
```

What just happened:

1. **Consciousness** represented the person and **Body** declared its source.
2. **The Subconscious** read it and picked the files that bear on the request.
3. **The Mind** planned and wrote from them.
4. **Critical Thinking** checked the result. The run was kept in Body's run store.

`result.steps` lists what each part did. Recorded evals choose the defaults and a lockfile pins them.

Next:

- **Call any id the same way:** `hubofhubs.run("store-and-find-cards", "rust release")`.
- **See what your setup lacks:** `hubofhubs.needs("hub-of-hubs")`.
- **Override only what differs:** `arms={"search-the-web": "serper"}`, `options={...}` or `provided={"store-and-find-cards": obj}`.
- **Pin the defaults:** `lock="esoi.lock.json"`, made by `esoi lock`.
- **Compare with other frameworks:** [compared](docs/explanation/compared.md).

A live web question (`what is the latest Rust version?`) needs a free Gemini key (`GEMINI_API_KEY`, from https://aistudio.google.com/apikey). A call that cannot run yet raises `esoi.Pending` naming the exact key, install or network access.

## Why use it

- **No rewiring:** Ask for a job by its id and get whichever alternative its metric currently picks.
- **No choosing by reputation:** Every table row is a recorded run.
- **No lock-in:** A better tool that wins clearly takes over, while a near tie keeps the cheaper one.

## The parts

| Part | What it does | Inside it |
|---|---|---|
| **The Self** | Keeps all the parts working as one honest whole | Integrity, Role Understanding, Assembler |
| **Body** | The particular system the AI lives in | Internal Context, Intake Sources, Hands, Card Store |
| **Intelligence** | Works out what success means, plans, writes and checks | Mind, Higher Mind, Subconscious, Critical Thinking, Nervous System, Proactivity |
| **World** | Everything outside the system | Tools, Model Plumbing, Science, Learning |
| **Consciousness** | The people the AI works for | Representatives, Judgment Calls, Feedback Learning, Prioritization, Request Intake |

Each is named for the kind of change that moves its scores. What every part does: [the parts one by one](docs/explanation/the-parts-one-by-one.md) and [the hub map](docs/explanation/the-hub-map.md). To have the hub start due work unasked, [build an autopilot](docs/how-to/build-an-autopilot-on-the-hub.md).

## Every id the same way

```pycon
>>> import hubofhubs
>>> from hubofhubs.api import CardStore, Card
>>> store = hubofhubs.run(CardStore)          # the typed, ready handle
>>> store.add(Card("rust-1-91", "Rust 1.91 was released on 2025-10-30."))
'rust-1-91'
>>> hubofhubs.run("store-and-find-cards", "rust", provided={"store-and-find-cards": store})
[Card(id='rust-1-91', text='Rust 1.91 was released on 2025-10-30.', source='', tags=())]
```

Each id is reached through a declared interface. The call builds the implementation its metric selected and passes your input to it. Ids are listed in [esoi/README.md](esoi/README.md); [tutorial](docs/tutorials/assemble-and-run-your-first-seat.md).

## The front door

Import from one place, `hubofhubs.api`:

- **Call a part** with `hubofhubs.run("<id>", ...)` or its typed handle `hubofhubs.run(Interface)`.
- **Import names** such as `from hubofhubs.api import CardStore, Card, DeepRunner`. `hubofhubs.api.__all__` lists every public name.
- **Never import a path inside the hub**, such as `hubofhubs.world.tools.deep`. Parts move as the hub improves, while a name in `hubofhubs.api` keeps working.

## In a terminal

```
ahohs                                    # a prompt: type a goal, watch it work, type a follow-up to continue the session
ahohs work "add a changelog entry"       # run a goal in this folder
ahohs work --resume SESSION --harness stream          # continue a session an earlier run named
ahohs work --harness native --tier balanced "..."     # choose the harness (native, stream, loop) and the tier
ahohs work --max-spend 5 --max-time 30m "..."         # ceilings (or unlimited); a soft limit wraps the run up, a hard limit stops it resumably
ahohs chat                               # talk to the whole hub line by line
```

- **It remembers what you settle:** A rule, a decision and its reason or a step reached is kept in your project's `esoi/` folder. The next session follows it and the reply lists what was kept. Where the repository has a remote, your own words are left out.
- **Turn that off:** `--keep off` (one run), `git config ahohs.keep off` (one repository) or `AHOHS_KEEP=off` (everywhere).
- **Keys while it works:** Esc stops and keeps the session, a typed line steers, Tab shows the structure tree (arrows move through it and open a solution), `?` lists the keys.
- **Bring your own harnesses:** Bind `hubofhubs.api.WorkTerminal` to them ([how to](docs/how-to/talk-to-the-hub-in-a-terminal.md)).

## What is measured

Each implementation is scored on the cases of its own solution. The winner on those cases is selected, while a lead that is not significant leaves the cheaper one in place. Numbers, gaps and the full leaderboard: [what is measured today](docs/reference/status.md) and [how we measure](docs/explanation/how-we-measure.md).

## For a consumer

Install, register a part you own and score your integration: [register a second consumer](docs/how-to/register-a-second-consumer.md).
To use the hub's solutions as your application's own jobs, adopt them by reference, specialize the ones that need your data and add your own arms: [adopt the hub](docs/how-to/adopt-the-hub.md). To add an implementation, see [CONTRIBUTING.md](CONTRIBUTING.md). All documentation: [docs/README.md](docs/README.md). Apache-2.0 (`LICENSE`).
