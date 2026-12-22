"""CURRENT: the judge formed from its solution's record by the Solution Prompts path (decision_check/checks.py)."""
from hubofhubs.intelligence.critical_thinking.decision_check.checks import FormedJudge


def build(meter):
    from judge_a_claim.score import adapt
    return adapt(FormedJudge, meter)
