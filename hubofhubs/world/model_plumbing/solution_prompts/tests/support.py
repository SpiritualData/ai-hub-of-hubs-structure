"""Neutral records for the prompt path tests: the core's own records plus a small trip-planning prompt solution and a solution that is not a prompt solution."""
import json

from hubofhubs.intelligence.critical_thinking.esoi_application.apply import TableRecords
from hubofhubs.world.model_plumbing.solution_prompts.records import CORE, CORE_FOLDER, csv_records

TRIP = {"solution_id": "pick-a-trip-length", "name": "Pick a trip length", "specializes": CORE, "purpose": "Choose how many days a trip lasts.",
        "approach": "Weigh the budget against the places named.", "application_question": "How many days should the trip last?",
        "parameters": "season (the time of year the trip happens, summer when none is given)", "inputs": "budget (what the person can spend, as a number)\ndays (the number of days to stay)\nplace (where the person goes; optional)",
        "outputs": "plan (the trip as a day count and a reason)", "tags": json.dumps([{"tag": "assumed-prices", "risk_ids": ["R3"]}]), "limitations": "Knows no prices.",
        "authoritative_metric_id": "m-trip", "measures_of_success": "A day count that fits the budget.", "problem_ids": "p-short", "ideal_ids": "i-fit"}
LOOSE = {"solution_id": "count-things", "name": "Count things", "purpose": "Count.", "inputs": "items (the things)", "application_question": "What do you count?"}


def records(extra_knowledge=(), trip=None):
    base = csv_records(CORE_FOLDER).tables
    base["solutions"]["pick-a-trip-length"] = dict(TRIP, **(trip or {}))
    base["solutions"]["count-things"] = dict(LOOSE)
    base["problems"]["p-short"] = {"problem_id": "p-short", "name": "Trips too short", "description": "People pick a length that leaves no time to see the place."}
    base["ideals"]["i-fit"] = {"ideal_id": "i-fit", "name": "Length fits the budget", "principle": "A trip lasts as long as the money allows."}
    base["implementations"]["pick-a-trip-length:fromprices"] = {"implementation_id": "pick-a-trip-length:fromprices", "solution_id": "pick-a-trip-length", "uses_solution_ids": "daily-prices"}
    base["solutions"]["daily-prices"] = {"solution_id": "daily-prices", "name": "Daily prices", "outputs": "budget (what a day costs)\nplace_notes (notes about the place)"}
    base["metrics"]["m-trip"] = {"metric_id": "m-trip", "formula": "[(scripted-check, 1)]"}
    for row in extra_knowledge:
        base["knowledge"][row["knowledge_id"]] = row
    return TableRecords(base)


def item(n, slot="", source="chosen by the author", solution="pick-a-trip-length", status="active"):
    return {"knowledge_id": f"k-t-{n}", "claim": f"Lesson number {n} about trips and days.", "source": source, "solution_ids": solution, "status": status,
            "context": f"slot:{slot}" if slot else ""}


def reply(**slots):
    return json.dumps({"values": {k: {"value": v, "certainty": "Leaning"} for k, v in slots.items()}})
