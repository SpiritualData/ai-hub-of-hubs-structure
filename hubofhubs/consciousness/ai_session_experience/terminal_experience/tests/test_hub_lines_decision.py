"""The decision line names Critical Thinking and says a check finding as a sentence."""
from hubofhubs.consciousness.ai_session_experience.terminal_experience import hub_lines


def test_a_coded_reason_keeps_its_plain_words_and_a_finding_reads_as_a_sentence():
    assert hub_lines.decision_line("continue", "code_finding") == "Critical Thinking: going round again, the check found something to fix"
    line = hub_lines.decision_line("continue", "the answer did not say whether anything still needs the user")
    assert line.startswith("Critical Thinking: the answer did not say") and line.endswith("Going round again to fix it")
