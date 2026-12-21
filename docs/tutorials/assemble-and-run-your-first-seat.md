# Assemble the hub and run your first seat in five minutes

By the end you will have assembled the hub, seen which seats it built and which it asks you to finish, and used the first seat
(`store-and-find-cards`) to keep and find a card. This page is run by `tests/test_tutorial.py`: if it stops working, a test fails.

You need Python 3.11 or later and the `esoi` library on your path (the hub's only dependency).

## 1. Install the package

From a checkout of this repository:

```bash
pip install -e .
```

The core needs nothing else. An arm that uses a third-party library has an extra named in `pyproject.toml` (`web`, `gemini`,
`anthropic`, `openai`, `qdrant`, `bm25` and others); [requirements by arm](../reference/requirements-by-arm.md) lists which arm
needs which.

## 2. Assemble

```python
import hubofhubs
from hubofhubs.api import Card

system = hubofhubs.assemble()
print(sorted(system.pending))
```

`assemble()` builds every seat whose selected arm needs nothing more from you and leaves the others in `system.pending`, one
line each saying what to pass. `assemble()` takes no required argument and reads your process environment for keys; pass
`environ={...}` to replace it (tests and sandboxes). The seats printed are the ones still waiting for you, for example `search-the-web` (a key such as `GEMINI_API_KEY`) and `edit-files-as-asked` (a folder it may write in, `HUBOFHUBS_WRITE_ROOT`). `call-a-vendors-model` waits for the providers you pass (its selected arm is the failover router, `multi_provider`); a keyless alternative, `arms={"call-a-vendors-model": "claude_cli"}`, runs `claude -p` on your Claude Code subscription.

## 3. Use the first seat

```python
store = system["store-and-find-cards"]
store.add(Card(id="first", text="The hub keeps one arm per seat", tags=("note",)))
print(store.search("one arm"))
print(store.count())
```

`store-and-find-cards` is built on the standard library (SQLite in memory by default). `search` matches every word of the query as a
case-insensitive substring of a card's text, and adding the same id again replaces the card. Pass
`options={"store-and-find-cards": {"path": "cards.db"}}` to `assemble` to keep the cards in a file.

## 4. See why each part was chosen

```python
print(system.reasons[0])
```

Each line names the seat, the arm, the layer that chose it and the package version. Nothing is chosen by preference: the
selected arm of a seat is set from its measured results (see [how we measure](../explanation/how-we-measure.md)).

## 5. Finish a pending seat

Read the line for the seat you want in `system.pending[seat]`. A missing key is named with the official signup link; a seat with
no selected arm lists the arms to choose from. For a key, set the variable in your environment (or pass it in `environ`). For a choice, pass
`arms={seat: <arm>}`. To see every variable the default assembly can use, open `.env.example`, which is generated from the arms'
declarations.

## 6. Run any id in one line

```python
print(hubofhubs.run("store-and-find-cards", "one arm", provided={"store-and-find-cards": store}))
print(hubofhubs.needs("search-the-web", environ={}))
```

`hubofhubs.run(id, input)` is the one function for a script, a terminal and a recorded replay. The id is a solution id such as
`store-and-find-cards`, `search-the-web` or `prepare-information-for-the-mind`, or `hub-of-hubs` for the whole hub, which answers from the live web through the
selected `search-the-web` arm and returns a `Result` (`str(result)` is the answer; it also carries items with sources, a trace, the
arms used, a note and `events`). A call that cannot run yet raises `esoi.Pending` whose message names the key or install. A live
run on 2026-11-01 of `hubofhubs.run("hub-of-hubs", "what is the latest Rust release?")` answered "The latest stable release of Rust is
version 1.99.1", citing https://blog.rust-lang.org/releases/latest/ and https://releases.rs/. The first line above prints the card found;
the second prints what `search-the-web` still needs: the line names `GEMINI_API_KEY` with the signup link.



- Register an arm of your own: [register a second consumer](../how-to/register-a-second-consumer.md).
- Install only what a seat needs: [install what your seats need](../how-to/install-what-your-seats-need.md).
- Why an arm holds its seat: [how we measure](../explanation/how-we-measure.md) and the [evidence by arm](../reference/evidence-by-arm.md).
