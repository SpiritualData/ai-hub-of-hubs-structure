"""ALTERNATIVE: the hand-written confirmation prompt the record replaced (its text is the ``old_prompt`` of the migration accounting). It has no place for standards."""
PAID = True
ALTERNATIVE = True


def build(meter):
    from hubofhubs.intelligence.critical_thinking.decision_check.checks import numbered, read_verdicts
    from hubofhubs.world.model_plumbing.solution_prompts.migrate import load_accounting
    from judge_real_claims.score import asking
    ask, text = asking(meter), load_accounting("judge-a-claim-against-evidence")["old_prompt"]
    return lambda kind, args: read_verdicts(ask(text.format(instruction=args["task"], statements=numbered(args["claims"]), evidence=args["evidence"])), len(args["claims"]))
