# Quickstart: a second consumer in a few lines

A consumer with no Quest content registers a part it owns, assembles, and reads why each part was chosen. This file is run
as `tests/test_quickstart.py`: if it stops working, a test fails.

```python
import hubofhubs
from hubofhubs.api import Card


class ListCardStore:                     # a part the consumer owns; it satisfies hubofhubs.body.internal_context.card_store.interface.CardStore
    def __init__(self):
        self.cards = {}

    def add(self, card):
        self.cards[card.id] = card
        return card.id

    def get(self, card_id):
        return self.cards.get(card_id)

    def search(self, query="", limit=10, tag=""):
        words = query.lower().split()
        found = [c for c in self.cards.values() if all(w in c.text.lower() for w in words)]
        return found[:limit]

    def delete(self, card_id):
        return self.cards.pop(card_id, None) is not None

    def count(self):
        return len(self.cards)


hubofhubs.register("store-and-find-cards", "my-list-store", ListCardStore)     # a name the consumer owns
config = hubofhubs.AssemblyConfig(solutions=("store-and-find-cards",), selections={"store-and-find-cards": "my-list-store"})
system = hubofhubs.assemble(config)                                   # built once, at startup, then frozen

system["store-and-find-cards"].add(Card("a", "hello from a second consumer"))
print(system["store-and-find-cards"].search("second"))
print(system.reasons[0])

default = hubofhubs.assemble(hubofhubs.AssemblyConfig(solutions=("store-and-find-cards",)))   # no selection: the hub's own default arm
print(default.reasons[0])
```

What to know:

- A seat is a Protocol in `hubofhubs.seats`; an arm's constructor parameters typed with a seat are its needs, and
  `assemble` builds them first. A cycle or an unmet need stops startup and names the chain.
- `provided={"send-model-calls-through-one-path": my_model}` hands the hub an object you already have; it wins for that seat. `search-the-web` is external too, but the hub ships arms for it
  (`searxng`, `serper`, `brave`, `tavily`, `gemini`, `provider`; extras `web`, `gemini`); none is selected by default, so name one or provide your own.
- A name is lower-case letters, digits, `_` and `-`. A value with `:` or `.` is refused before anything is imported.
- Only the entry functions (`assemble`, `run`, `stream`, `needs`) read the process environment, and only when you give no `environ`. Settings (`options`, `selections`, `selection_environ`) are fields of `AssemblyConfig`.

## Install

By path or git: `pip install -e ../ai-hub-of-hubs-structure`, or `pip install "hubofhubs @ git+https://github.com/SpiritualData/ai-hub-of-hubs-structure.git@main"`. Register any part you own with
`hubofhubs.register`, then assemble. To score your own integration, build a `Binding` and call `evaluate`; the hub never imports the consumer.

## The one line

```python
import hubofhubs
answer = hubofhubs.run("hub-of-hubs", "what is the latest Rust release?")   # one input in, one Result out; the best-measured implementation of every part
system = hubofhubs.assemble()                                 # every seat with a selected arm; system.pending says what the rest need
system = hubofhubs.assemble(arms={"call-a-vendors-model": "anthropic"}, options={"store-and-find-cards": {"path": "cards.db"}}, lock="esoi.lock.json")   # only what differs
```

`run(id, input, **overrides)` is the single entry point (the `ahohs run` command wraps it). The id is a solution id or `hub-of-hubs` for the whole hub, which
answers from the live web and returns a `Result` whose items are its sources. `hubofhubs.run(CardStore)` (a Protocol from `hubofhubs.seats`) returns the typed ready handle.
Keywords override only what differs: `arms=`, `options=`, `provided=`, `lock=`, `environ=`. `hubofhubs.needs(id)` lists what your setup still lacks, and a call that cannot run
raises `esoi.Pending` with those lines.

 whose selected arm needs nothing more from you. Today that is `call-a-vendors-model`, `store-and-find-cards`, `choose-a-model-for-each-tier`, `model-call`,
`report-research-freshness`, and `signal-risks-before-risky-steps`; the other seats are in `system.pending`, one line each saying what to pass:
`arms={seat: <arm>}` where no arm is selected yet (several arms await the measurement of their seat), `options={seat: {argument: ...}}`,
`provided={seat: <your object>}`, or the variable to set (`set ANTHROPIC_API_KEY (option 'api_key')`).

`environ` defaults to your process environment; pass a mapping to replace it (tests, sandboxes). An arm declares as data which of its options come from
which variable (`ENVIRON = {"api_key": "ANTHROPIC_API_KEY"}` on the arm), `options` always win over it, and the reason line names
the variables used, never their values. `send-model-calls-through-one-path` has the arm `via_vendor`, selected by its metric: it asks whichever
`call-a-vendors-model` arm you choose, so `arms={"call-a-vendors-model": "anthropic"}` plus `ANTHROPIC_API_KEY` in `environ` gives both.

`call-a-vendors-model` defaults to `claude_cli`: it runs `claude -p` (Claude Code) on your subscription login, with no API key, and needs only
the `claude` executable on PATH. It also looks in `~/.local/bin/claude` and `~/.claude/local/claude` when PATH has none. When the `environment` the provider is given sets `ESOI_OFFLINE=1`, it raises `OfflineRefusal` (naming the variable) before it resolves any binary or starts any process, `claude --help` included; the provider reads no process environment, so a consumer that builds it with no `environment` relies on esoi's harness, which blocks the process itself in an offline run. Every other vendor stays selectable with one argument: `hubofhubs.assemble(arms={"call-a-vendors-model": "gemini"})`
(or `anthropic`, `openai`, `deepseek`), and `arms={"call-a-vendors-model": "multi_provider"}` with `options={"call-a-vendors-model": {"primary": ...}}` routes
among several. A consumer's own default (a `Binding` selection) sits between the hub's and a per-call `arms=`.
