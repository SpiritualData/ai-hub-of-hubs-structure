# Find an applicable solution: the case set and the runs

The finders of Find an applicable solution (`hubofhubs/intelligence/subconscious/find_applicable_solution/`) compete here on the metric of the solution: Measure solution applicability over the
candidates each returns, weighted by rank.

- `cases.json`: 30 jobs from the purposes of solutions (ten each from the esoi library, this hub and quest-ai-runner) and 6 from the docstrings of functions in their code (two each). Each job
  is searched as if new, against only what existed before it (the repository at the parent of the commit that added the solution or function, plus what it builds on at that date); the pool is
  stored as repository and commit, read with `git show`, so nothing is checked out and quest-ai-runner is only read. `build_cases.py` writes it, with a fixed seed and a selection rule written in
  its docstring.
- `run.py`: runs every finder on every job, has two independent judges label every candidate any finder returned (and the deepest plain list), and scores each finder. The score of a job is the
  rank-weighted likelihood of the candidates returned over the best order of those judged, with the weights of D4 of the library's Weighing assumptions (1/2, 1/4, 1/8, 1/16, 1/16 for five ranks).
- `judgements.jsonl`: every model call, with its role (`A` and `B` the two labelling judges, `F` the judge inside the model-assisted finder), full prompt, reply, cost and model. It is also the cache,
  so a rerun asks nothing it has asked before.
- `runs.csv`: one row per finder per run. `summary.json`: the last run in full, with the agreement of the two judges (Second reading) and every label.
- `make_sample.py`: writes the ten-pair sample for a human spot check.

    PYTHONPATH=.:../evolvable-structure/implementations/python python3 evaluation/find_applicable_solution/run.py [--jobs N] [--stop-usd 10]

The 62 cases of `evaluation/relevant_solutions` measure routing a request to a solution, a different task, and are not used here.
