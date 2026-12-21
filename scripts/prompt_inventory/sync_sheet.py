#!/usr/bin/env python3
"""Sync prompts.csv to the one Google Sheet of this dataset, in place (same id and URL), with the Sheets API; never the browser.

  ~/hq/hqenv/bin/python3 -I scripts/prompt_inventory/sync_sheet.py --service-account KEY.json [--subject USER@DOMAIN] [--sheet SHEET_ID]

Credentials are passed in (a key file path), never stored here. The sheet id comes from --sheet or inventory.toml ``[sheet] id``.
With no id anywhere, the first run creates the spreadsheet (as --subject when that user delegates to the key, else owned by the key's
account) and prints its id: put it in inventory.toml and pass it from then on. A later run rewrites the "Prompts" tab and the "Summary" tab
of that same spreadsheet: values, header, filter, frozen header and widths are recreated; no new spreadsheet is ever made while an id is set.
Use a python that has the Google client libraries (the hq environment, `~/hq/hqenv/bin/python3 -I`).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory_lib as lib  # noqa: E402

SCOPES = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]
WIDTHS = {"Status": 150, "Repository": 150, "Used in production": 330, "Solution name": 260, "Purpose": 320, "Approach": 320, "Measures of success": 320, "Problems (one-liners)": 300, "Ideals (one-liners)": 300, "Data sources": 420, "Metric formula": 260, "Prompt template": 640,
          "Variables": 220, "Model tier": 110, "Average tokens": 90, "Baseline captured": 200, "Instruction accounting": 130, "File and line": 320, "Call site id": 360, "Solution id": 220,
          "Solution match": 90, "Kind": 100, "Shared prompt path": 90}
CLIPPED = {"Prompt template", "Metric formula", "Measures of success", "Problems (one-liners)", "Ideals (one-liners)", "Data sources"}   # full text stays in the cell; the row stays one line high until the cell is opened


def services(key: str, subject: str):
    from google.oauth2 import service_account
    from googleapiclient.discovery import build
    creds = service_account.Credentials.from_service_account_file(key, scopes=SCOPES)
    if subject:
        creds = creds.with_subject(subject)
    return build("sheets", "v4", credentials=creds, cache_discovery=False), build("drive", "v3", credentials=creds, cache_discovery=False)


def summary_values(rows, last_row: int, config: dict, out_rows):
    statuses = sorted({r["Status"] for r in rows})
    repos = sorted({r["Repository"] for r in rows})
    col = {name: chr(ord("A") + i) for i, name in enumerate(lib.COLUMNS)}
    head = [["Prompts per repository and status (formulas over the Prompts tab)"], [""] + statuses + ["Total"]]
    body = []
    for n, repo in enumerate(repos, start=3):
        cells = [repo] + [f'=COUNTIFS(Prompts!${col["Repository"]}$2:${col["Repository"]}${last_row},$A{n},Prompts!${col["Status"]}$2:${col["Status"]}${last_row},{chr(ord("B") + i)}$2)'
                          for i in range(len(statuses))]
        cells.append(f"=SUM(B{n}:{chr(ord('B') + len(statuses) - 1)}{n})")
        body.append(cells)
    total_row = len(repos) + 3
    body.append(["Total"] + [f"=SUM({chr(ord('B') + i)}3:{chr(ord('B') + i)}{total_row - 1})" for i in range(len(statuses) + 1)])
    scope = [[""], ["Out of scope for now (their prompts are counted here only; the Prompts tab and the counts above leave them out)"], ["Repository", "Prompts", "Reason"]]
    counts = {}
    for r in out_rows:
        counts[r["Repository"]] = counts.get(r["Repository"], 0) + 1
    for repo, reason in config.get("out_of_scope", {}).items():
        scope.append([repo, counts.get(repo, 0), reason])
    rules = [[""], ["Rule: " + "; ".join(f"{repo}: {why}" for repo, why in config.get("no_model_calls", {}).items()) + ". Rows of such a repository are 'Move to AHOHS' (the prompt and model call become an AHOHS prompt solution; ESOI keeps only the specification) or 'Stays in ESOI (specification)'."],
             ["quest-backend rows carry 'Used in production' (Yes, No or Unknown, with evidence); rows that are No show 'Unused: remove or ignore' and are not counted as needing a solution. Rows that are No are removed from the repository once their non-use is verified (Joshua, 2026-12-21)."]]
    notes = scope + rules + [[""], ["Status is computed from the ESOI state by scripts/prompt_inventory/prompt_status.py; the source of truth is prompts.csv in the private folder product/ai_driven/prompt_inventory (its own local git repository, no remote); the scripts live in the hub repository under scripts/prompt_inventory."],
             ["Refresh: run build_inventory.py --refresh, prompt_status.py, then sync_sheet.py."]]
    return head + body + notes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--service-account", required=True)
    parser.add_argument("--subject", default="")
    parser.add_argument("--sheet", default="")
    parser.add_argument("--share-with", nargs="*", default=[], help="emails to give edit access (a one-time grant after creation)")
    args = parser.parse_args()
    config = lib.load_config()
    all_rows = lib.read_rows()
    rows = [r for r in all_rows if r["Status"] != "Out of scope for now"]
    out_rows = [r for r in all_rows if r["Status"] == "Out of scope for now"]
    sheets, drive = services(args.service_account, args.subject)
    sheet_id = args.sheet or config["sheet"].get("id", "")
    tab = config["sheet"].get("tab", "Prompts")
    if not sheet_id:
        made = sheets.spreadsheets().create(body={"properties": {"title": "AI prompt inventory"}, "sheets": [{"properties": {"title": tab}}, {"properties": {"title": "Summary"}}]}).execute()
        sheet_id = made["spreadsheetId"]
        print(f"CREATED spreadsheet {sheet_id}: put it in inventory.toml [sheet] id and pass --sheet from now on")
    for email in args.share_with:
        drive.permissions().create(fileId=sheet_id, body={"type": "user", "role": "writer", "emailAddress": email}, sendNotificationEmail=False).execute()
    meta = sheets.spreadsheets().get(spreadsheetId=sheet_id).execute()
    tabs = {s["properties"]["title"]: s["properties"]["sheetId"] for s in meta["sheets"]}
    adds = [{"addSheet": {"properties": {"title": t}}} for t in (tab, "Summary") if t not in tabs]
    if adds:
        for reply in sheets.spreadsheets().batchUpdate(spreadsheetId=sheet_id, body={"requests": adds}).execute()["replies"]:
            tabs[reply["addSheet"]["properties"]["title"]] = reply["addSheet"]["properties"]["sheetId"]
    tab_id = tabs[tab]
    sheets.spreadsheets().batchUpdate(spreadsheetId=sheet_id, body={"requests": [{"updateSheetProperties": {"properties": {"sheetId": tab_id, "gridProperties": {
        "rowCount": max(len(rows) + 2, 100), "columnCount": max(len(lib.COLUMNS), 26)}}, "fields": "gridProperties.rowCount,gridProperties.columnCount"}}]}).execute()
    sheets.spreadsheets().values().clear(spreadsheetId=sheet_id, range=tab).execute()
    sheets.spreadsheets().values().clear(spreadsheetId=sheet_id, range="Summary").execute()
    values = [lib.COLUMNS] + [[r.get(c, "") for c in lib.COLUMNS] for r in rows]
    for start in range(0, len(values), 150):   # chunks keep each request small
        sheets.spreadsheets().values().update(spreadsheetId=sheet_id, range=f"{tab}!A{start + 1}", valueInputOption="RAW", body={"values": values[start:start + 150]}).execute()
    sheets.spreadsheets().values().update(spreadsheetId=sheet_id, range="Summary!A1", valueInputOption="USER_ENTERED", body={"values": summary_values(rows, len(values), config, out_rows)}).execute()
    requests = [
        {"updateSheetProperties": {"properties": {"sheetId": tab_id, "gridProperties": {"frozenRowCount": 1, "frozenColumnCount": 2}}, "fields": "gridProperties.frozenRowCount,gridProperties.frozenColumnCount"}},
        {"setBasicFilter": {"filter": {"range": {"sheetId": tab_id, "startRowIndex": 0, "endRowIndex": len(values), "startColumnIndex": 0, "endColumnIndex": len(lib.COLUMNS)}}}},
        {"repeatCell": {"range": {"sheetId": tab_id, "startRowIndex": 0, "endRowIndex": 1}, "cell": {"userEnteredFormat": {"textFormat": {"bold": True}, "backgroundColor": {"red": 0.9, "green": 0.9, "blue": 0.9}}}, "fields": "userEnteredFormat(textFormat,backgroundColor)"}},
        {"repeatCell": {"range": {"sheetId": tab_id, "startRowIndex": 1, "endRowIndex": len(values)}, "cell": {"userEnteredFormat": {"wrapStrategy": "WRAP", "verticalAlignment": "TOP"}}, "fields": "userEnteredFormat(wrapStrategy,verticalAlignment)"}},
    ]
    for i, name in enumerate(lib.COLUMNS):
        requests.append({"updateDimensionProperties": {"range": {"sheetId": tab_id, "dimension": "COLUMNS", "startIndex": i, "endIndex": i + 1}, "properties": {"pixelSize": WIDTHS.get(name, 150)}, "fields": "pixelSize"}})
        if name in CLIPPED:
            requests.append({"repeatCell": {"range": {"sheetId": tab_id, "startRowIndex": 1, "endRowIndex": len(values), "startColumnIndex": i, "endColumnIndex": i + 1}, "cell": {"userEnteredFormat": {"wrapStrategy": "CLIP", "verticalAlignment": "TOP"}}, "fields": "userEnteredFormat(wrapStrategy,verticalAlignment)"}})
    sheets.spreadsheets().batchUpdate(spreadsheetId=sheet_id, body={"requests": requests}).execute()
    print(f"synced {len(rows)} rows to https://docs.google.com/spreadsheets/d/{sheet_id}/edit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
