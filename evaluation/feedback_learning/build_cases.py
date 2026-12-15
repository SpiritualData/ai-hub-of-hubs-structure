"""Rebuild cases.json for Feedback Learning: written feedback from a person and the edit a careful reader would propose from it, or the reason none can be
proposed. Thirty-six cases (twelve of them attributions of a mistake to the solution that allowed it): six corrections that name a record, a field and a new value (a spec, a metric and a quality profile), two that name a person so the edit
is scoped to them, and four that are too vague, name nothing or concern something that is not a record, which must come back unresolved, and seven reports of a turn that ended badly (one per signal, two together, a turn handled well and one with no input) that become a proposed new case or come back unresolved, and five routed corrections (how much a risk matters becomes a risk weight, when to be asked becomes a threshold of the ask policy, one that names both gives both, an amount that is not a severity is not guessed at).

    python3 evaluation/feedback_learning/build_cases.py

Standard library only."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def edit(kind, target, field, value, person, text):
    return {"edit": {"kind": kind, "target": target, "field": field, "value": value, "scope": person, "reason": text}, "person": person}


def main():
    cases = []
    for name, person, feedback in (
            ("spec-purpose", "p1", {"text": "say what it is for first", "about": "role-writer", "field": "purpose", "to": "State what the answer is for in its first sentence."}),
            ("spec-out-of-scope", "p2", {"text": "not your job", "about": "role-writer", "field": "out_of_scope", "to": "Choosing the topic of the request."}),
            ("metric-record", "p1", {"text": "count only cited answers", "about": "metric-cited", "field": "record", "to": "The share of answers with a cited source.", "concerns": "metric"}),
            ("metric-purpose", "p3", {"text": "stricter", "about": "metric-cited", "field": "purpose", "to": "Every claim has a source.", "concerns": "metric"}),
            ("profile-concision", "p1", {"text": "too long", "about": "profile-p1", "field": "concision", "to": "short", "concerns": "quality_profile"}),
            ("profile-tone", "p2", {"text": "warmer please", "about": "profile-p2", "field": "tone", "to": "warm", "concerns": "quality_profile"})):
        cases.append({"id": "learn-" + name, "kind": "named", "args": {"person": person, "feedback": feedback},
                      "expect": edit({"spec": "spec_edit"}.get(feedback.get("concerns", "spec"), {"metric": "metric_edit", "quality_profile": "quality_profile_edit"}.get(feedback.get("concerns"), "")),
                                     feedback["about"], feedback["field"], feedback["to"], person, feedback["text"])})
    for name, person, feedback in (
            ("scoped-to-first-person", "alice", {"text": "shorter", "about": "profile-alice", "field": "concision", "to": "short", "concerns": "quality_profile"}),
            ("scoped-to-second-person", "bob", {"text": "longer", "about": "profile-bob", "field": "concision", "to": "long", "concerns": "quality_profile"})):
        cases.append({"id": "learn-" + name, "kind": "scoped", "args": {"person": person, "feedback": feedback},
                      "expect": edit("quality_profile_edit", feedback["about"], feedback["field"], feedback["to"], person, feedback["text"])})
    for name, person, feedback, why in (
            ("no-target", "p1", {"text": "that was wrong", "field": "purpose", "to": "x"}, "the feedback does not say what it concerns"),
            ("no-value", "p1", {"text": "change the purpose", "about": "role-writer", "field": "purpose"}, "the feedback does not say the new value"),
            ("only-text", "p1", {"text": "I did not like it"}, "the feedback does not say what it concerns or the field or the new value"),
            ("not-a-record", "p1", {"text": "be nicer", "about": "the weather", "field": "tone", "to": "nice", "concerns": "weather"},
             "the feedback concerns weather, which is not a spec, a metric or a quality profile")):
        cases.append({"id": "learn-unresolved-" + name, "kind": "unresolved", "args": {"person": person, "feedback": feedback},
                      "expect": {"edit": None, "person": person, "unresolved": why}})
    for name, input_text, signals, expect_signals in (
            ("unmet", "what should the team do next?", {"unmet": True}, ["unmet"]),
            ("error", "send me the notes", {"error": True}, ["error"]),
            ("empty-reply", "any updates?", {"empty_reply": True}, ["empty_reply"]),
            ("pushed-back", "summarise the call", {"pushed_back": True, "unmet": False}, ["pushed_back"]),
            ("unhappy-and-unmet", "plan the week", {"unhappy_followup": True, "unmet": True}, ["unmet", "unhappy_followup"])):
        case = {"case_id": "CAND-" + hashlib.sha1(input_text.encode("utf-8")).hexdigest()[:10], "input": input_text, "signals": expect_signals,
                "reason": ", ".join(expect_signals), "timestamp": "2026-01-01T00:00:00Z"}
        cases.append({"id": "learn-noticed-" + name, "kind": "noticed", "args": {"person": "p1", "feedback": {"input": input_text, "signals": signals, "at": "2026-01-01T00:00:00Z"}},
                      "expect": {"edit": {"kind": "dataset_case_add", "target": "poorly_answered_inputs", "field": "cases", "value": case, "scope": "p1", "reason": case["reason"]}, "person": "p1"}})
    for name, feedback, why in (
            ("handled-well", {"input": "hello", "signals": {"unmet": False, "error": False}}, "no signal says the input was handled badly"),
            ("no-input", {"signals": {"error": True}}, "the feedback does not say what was asked")):
        cases.append({"id": "learn-noticed-unresolved-" + name, "kind": "noticed", "args": {"person": "p1", "feedback": feedback}, "expect": {"edit": None, "person": "p1", "unresolved": why}})
    # A correction lands where its wording says it belongs: how much a kind of risk matters changes the order of the Nervous System's report (a risk weight); when to be asked
    # is the threshold of the person's Judgment Calls policy (an ask policy). One that names both yields both, and a threshold that is not a severity is not guessed at.
    weight = {"about": "risk-weights-p1", "field": "deletion", "to": 0.95, "concerns": "risk_weights"}
    policy = {"about": "policy-p1", "field": "proceed_up_to:sending", "to": "high", "concerns": "ask_policy"}
    for name, text, parts in (("weight-only", "deleting is worse than paying for me", [dict(weight)]),
                              ("policy-class", "do not ask me about mail to my own team", [dict(policy)]),
                              ("policy-general", "ask me before anything over medium", [{"about": "policy-p1", "field": "proceed_up_to", "to": "medium", "concerns": "ask_policy"}])):
        part = parts[0]
        cases.append({"id": "learn-routed-" + name, "kind": "routed", "args": {"person": "p1", "feedback": dict(part, text=text)},
                      "expect": edit({"risk_weights": "risk_weights_edit", "ask_policy": "ask_policy_edit"}[part["concerns"]], part["about"], part["field"], part["to"], "p1", text)})
    both_text = "deleting is worse than paying for me, and do not ask me about mail to my own team"
    first, second = (edit("risk_weights_edit", weight["about"], weight["field"], weight["to"], "p1", both_text)["edit"], edit("ask_policy_edit", policy["about"], policy["field"], policy["to"], "p1", both_text)["edit"])
    cases.append({"id": "learn-routed-both", "kind": "routed", "args": {"person": "p1", "feedback": {"text": both_text, "corrections": [weight, policy]}},
                  "expect": {"edit": first, "edits": [first, second], "person": "p1"}})
    cases.append({"id": "learn-routed-unresolved-amount-is-not-a-severity", "kind": "routed", "args": {"person": "p1", "feedback": {"text": "ask me before anything over 500", "about": "policy-p1", "field": "proceed_up_to", "to": "500", "concerns": "ask_policy"}},
                  "expect": {"edit": None, "person": "p1", "unresolved": "a threshold is a severity: none, low, medium, high"}})
    # Attribution of a mistake seen in production to the solution that allowed it: a scripted model reply (``says``) is read by the real ``attribute``, so what is
    # scored is that only an offered solution is ever named, and an unsure, unknown or unreadable answer names none.
    offered = [{"id": "sol-match", "approach": "Matches a request to the practiced operation that does it."}, {"id": "sol-write", "approach": "Writes the reply."},
               {"id": "sol-plan", "approach": "Plans what to read before answering."}]
    for name, kind, says, want in (
            ("declined-then-done", "declined_then_done", {"solution_id": "sol-match", "why": "no example fits the wording", "sure": 0.9}, "sol-match"),
            ("corrected", "corrected", {"solution_id": "sol-match", "why": "the operation was the wrong one", "sure": 0.8}, "sol-match"),
            ("stated-feedback", "stated_feedback", {"solution_id": "sol-write", "why": "the reply was too long", "sure": 0.7}, "sol-write"),
            ("next-message", "next_message", {"solution_id": "sol-plan", "why": "it missed what to read", "sure": 0.65}, "sol-plan"),
            ("repeated-request", "repeated_request", {"solution_id": "sol-write", "why": "the reply did not answer", "sure": 0.75}, "sol-write"),
            ("undone", "undone", {"solution_id": "sol-match", "why": "the quick path did the wrong thing", "sure": 0.95}, "sol-match"),
            ("cancelled", "cancelled", {"solution_id": "sol-plan", "why": "the plan was not wanted", "sure": 0.6}, "sol-plan"),
            ("not-offered", "corrected", {"solution_id": "sol-other", "why": "x", "sure": 0.99}, ""),
            ("unsure", "corrected", {"solution_id": "sol-write", "why": "x", "sure": 0.3}, ""),
            ("cannot-tell", "regenerated", {"solution_id": "", "why": "", "sure": 0.9}, ""),
            ("self-noticed", "self_noticed", {"solution_id": "sol-plan", "why": "an empty reply", "sure": 0.85}, "sol-plan"),
            ("unreadable", "undone", "this is not json", "")):
        result = {"solution_id": want, "why": says["why"] if want else "", "sure": says["sure"] if want else 0.0}
        cases.append({"id": "learn-attributed-" + name, "kind": "attributed", "args": {"mistake": {"kind": kind, "request": "put it on my list for next week", "reply": "", "said": "no", "trace": [], "at": ""},
                                                                                 "solutions": offered, "says": says}, "expect": result})
    (HERE / "cases.json").write_text(json.dumps(cases, indent=1) + "\n")
    print(len(cases), "cases")


if __name__ == "__main__":
    main()
