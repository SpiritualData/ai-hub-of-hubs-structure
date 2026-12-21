"""Scores an arm of Write a prompt solution spec on written cases with a scripted reply (no model call): a drafted row specializes the core and carries each field,
a list field is written as ``name (phrase)`` lines, a field with no explanatory phrase or an application question that is not one question is reported as a problem
(not ok), the existing row is kept and only the missing fields are asked on a revision, and the prompt the model gets carries the knowledge of ESOI's solution
for writing specifications by its id. One number: the share of cases whose result equals what is expected."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402

FIELDS = {"spec_name": "Classify an urgency", "spec_purpose": "Say whether a request is urgent.", "spec_approach": "Read the deadline.", "spec_application_question": "How urgent is it?",
          "spec_parameters": [], "spec_inputs": [{"name": "request", "what": "the request in words"}], "spec_outputs": [{"name": "urgent", "what": "yes or no"}]}


def adapt(implementation, meter):
    def run(kind, args):
        sent = []
        reply = {"values": {k: {"value": v, "certainty": "Leaning"} for k, v in dict(FIELDS, **args.get("change", {})).items() if k in args.get("fields", FIELDS)}}
        done = implementation().draft("Classify a request as urgent or not.", lambda p: sent.append(p) or json.dumps(reply), args.get("existing"), args.get("feedback", ""))
        row = done["row"]
        return {"ok": done["ok"], "specializes": row.get("specializes"), "inputs": row.get("inputs"), "parameters": row.get("parameters"),
                "problems": len(done["problems"]), "asks_spec_standards": "k-specification-writing" in sent[0] or "Known about this solution" in sent[0]}
    return run


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == k)}/{sum(r['kind'] == k for r in rows)}" for k in sorted({r["kind"] for r in rows})}
