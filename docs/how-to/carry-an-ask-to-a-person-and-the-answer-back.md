# Carry an ask to a person and the answer back

Use this when a system built on ESOI should put what a person must decide next (`esoi next`) in front of that person, in your own surface (an app, a chat, a mail), and carry the pressed button back to ESOI exactly once. The solution is Asks and Answers (`carry-an-ask-to-a-person-and-the-answer-back`, Consciousness). It orders nothing (Prioritization does that), decides nothing about whether to ask (Judgment Calls does that) and draws nothing (your surface does that).

```python
from hubofhubs.api import EsoiQueue, FileAnswers

queue = EsoiQueue(command=("python3", "-m", "esoi"), folder="path/to/project", pythonpath="", timeout=60,
                  answers=FileAnswers("state/answers.json"), classifier=my_fast_model_call)
shown = queue.offer("person-key")          # {"ok": True, "asks": [{"id", "kind", "text", "buttons": [{"choice_id", "label"}]}]}
done = queue.answer("person-key", ask_id, choice_id)   # applied once; a repeat returns the first result and runs nothing
where = queue.route("the second one", open_asks=shown["asks"])
```

`hubofhubs.run(AskCarrying)` returns the same arm with default settings.

## What you give it

Everything a deployment varies is a parameter, and the hub reads no environment: `command` (how to start ESOI), `pythonpath` (an ESOI checkout, when not installed), `folder` (the project with `esoi.toml`), `timeout`, `runner` (how one program is run), `base_env`, `answers` (an `AnswersStore`: `FileAnswers(path)`, `MemoryAnswers()` or your own `read` and `write`) and `classifier` (`text, candidates -> candidate id or None`; the hub makes no model call). Read your own environment variables into these in your consumer.

## What it guarantees

- The person key is the one you pass (the authenticated person), never text from an act or a message.
- A button carries only a choice id. `answer` reads the open act again with `esoi pending --json`, finds the choice, rebuilds the command from ESOI's record (only `esoi` and an allowlisted subcommand, one plain command, no placeholder, `--apply` once) and runs it.
- A stale ask, an unknown choice, an owner-only choice for another person, or a command outside the allowlist is refused in plain words and nothing runs.
- ESOI's JSON is checked against a pinned contract (`CONTRACT_VERSION`); a different shape is a plain refusal, never a guess.
- Reply routing is in order: an explicit button, an explicit focus, a classification of free text, else one question with two buttons. "Different topic" is always offered.

Map an ask to your own request type in your consumer. The cases and scorer are in `evaluation/asks_and_answers`; the tests run a stand-in source and a real esoi.
