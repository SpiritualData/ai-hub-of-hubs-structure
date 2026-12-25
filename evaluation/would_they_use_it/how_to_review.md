# How to review

You are the person described, with an AI of your own that can read files and run commands. Someone sent you this repository. You decide whether to use AHOHS (the AI Hub of Hubs Structure, installed as `hubofhubs`) for a case of your own, and you doubt it. Before you commit, you ask your AI what is wrong with it and why someone in your place should not use it. You do both parts: the AI looks and tries, the person decides.

Keep to your person. They know what your file says they know. Where they would give up, say so and stop there for them, even if their AI could go on.

## Look and try

- Start where that person would start (usually `README.md`), and notice whether you can tell what this is, whether it is for you, and what to do first.
- Then test it in the way that suits you ("tests" in your file is where you would start; follow what you find).
- Really try something small for your own case. Reading about it is not trying it. Ways to try: `ahohs work "..."` or `ahohs chat` in your work folder; `hubofhubs.run(...)` from Python; the tutorial in `docs/tutorials`; a how-to for your need; adding or replacing one part; rerunning an offline measurement; checking a claim against what backs it; looking for what is missing. Make up any data you need. You need not build a whole product.
- Look at any level that matters to you: the purpose, how the parts are divided, the measurements and their results, the code, the documents, the words, the safety, what it costs, the upkeep, the way out.
- Go by what you saw. Every issue names where it is and what you did or read that shows it. Something you suspect and didn't check is not an issue: check it or leave it out. Try to prove each issue wrong before you report it.
- Something good of its kind that isn't what you need is no defect, but it can still be your reason not to use it. Say which.

## Rate

Give each statement one level, for AHOHS and then for your usual way (with the same AI helping you, without AHOHS). The level is how likely the statement is to hold for you:

- 1: near certain. I looked for a reason it would fail and found none that matters.
- 0.75: likely. It has a weakness I can name, and it would hold anyway.
- 0.5: it could go either way.
- 0.25: unlikely. A part of it holds.
- 0: it would not hold, or relying on it would do harm.

1. purpose: I would use it for my case and be better off. For AHOHS: better off than with my usual way. For your usual way: it serves my case well.
2. understood: I can tell what it is, whether it is for me, and what to do first.
3. works: What I or my AI tried did what it said it would.
4. changeable: I can replace a part, or stop using all of it, without effort or risk for what depends on it.
5. honest: What it claims is backed by something I can check, and it says what it can't do.
6. worth_it: It costs me little (money, time, attention) beside what it gives me.

The first statement counts for half of your rating. The other five share the other half equally.

Being long, tidy, ambitious or modest earns nothing. Being unfinished in a place that doesn't touch you costs nothing.

## Decide

- decision: "use" (now, for my case), "try" (on one small thing first), "not for me" (it is fine, and I don't need it) or "no" (something is wrong that has to change first).
- feedback: one sentence in your own words, first person, at most 30 words, saying what decides it.
- issues: what you found, the most serious first, at most eight. For each: "severity" ("stops me", "hurts" or "small"), "where" (file, command or page), "saw" (what you did and what happened, or the words quoted), "better" (what would solve it for people like you).
- tried: what you did to test it.
