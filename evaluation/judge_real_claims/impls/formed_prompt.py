"""CURRENT: the judge formed from its solution's record in its recorded form (decision_check/checks.py), one real call per case."""
PAID = True


def build(meter, form=""):
    from hubofhubs.intelligence.critical_thinking.decision_check.checks import FormedJudge
    from judge_real_claims.score import asking
    ask, arm = asking(meter), FormedJudge(form=form)
    return lambda kind, args: arm.judge(args["task"], args["claims"], args["evidence"], ask, args["standards"])
