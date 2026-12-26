"""A stand-in for the one program a plain install needs, the Claude CLI: it answers the way the real one does, with nothing else faked.

``install(folder)`` writes an executable ``claude`` into ``folder`` and returns the folder; put it alone on the PATH of the run's environment mapping
(it holds the system's ``env`` too, which a conversation with tools is started through) and
(for a process that starts it) of the process. It speaks the two ways the hub calls the CLI. One prompt, one JSON envelope: a search gets an answer and one source,
a check gets every claim passed, anything else a short reply. A conversation with tools (``--input-format stream-json``): it calls the one tool the request needs,
then replies from the result. Each model call is a line of ``claude.calls`` beside the program. Standard library only."""
import shutil
import stat
import sys
from pathlib import Path

SCRIPT = '''#!{python}
import json, re, sys
args = sys.argv[1:]

def log(text):      # one line per model call, so a test can say what a question cost
    with open(__file__ + ".calls", "a") as out:
        out.write(text[:60].replace("\\n", " ") + "\\n")

def send(message):
    sys.stdout.write(json.dumps(message) + "\\n")
    sys.stdout.flush()

def wanted(said):
    """The tool a request needs, with its inputs."""
    if "latest stable version of Python" in said:
        return "search-the-web", {{"query": "latest stable version of Python"}}
    if "notes.txt" in said:
        return "read-files-within-a-folder", {{"paths": ["notes.txt"]}}
    if "Fix the bug in calc.py" in said:
        return "edit-files-as-asked", {{"goal": "Fix the bug in calc.py", "brief": "Make add return the sum in calc.py", "their_words": "Fix the bug in calc.py"}}
    if "What can you do" in said:
        return "define-each-parts-role", {{}}
    if "missing_report.txt" in said:
        return "read-files-within-a-folder", {{"paths": ["missing_report.txt"]}}
    return None

def reply_from(name, result):
    if name == "search-the-web":
        return "Python 3.15 is the current stable release, says [Download Python](https://www.python.org/downloads/)."
    if name == "read-files-within-a-folder":
        found = re.search(r"Budget: *([^\\n]+)", result)
        return "notes.txt gives the budget as " + found.group(1).strip().rstrip(".") + "." if found else "I could not find that file in the folder I can read."
    return result

def converse():
    """One process for one conversation: each line in is from the hub, each line out is an event of the CLI."""
    number, offered = 0, []
    def message(blocks):
        send({{"type": "stream_event", "event": {{"type": "message_start", "message": {{"usage": {{"input_tokens": 3}}}}}}}})
        send({{"type": "assistant", "message": {{"content": blocks}}}})
        send({{"type": "stream_event", "event": {{"type": "message_delta", "usage": {{"output_tokens": 2}}}}}})
        send({{"type": "stream_event", "event": {{"type": "message_stop"}}}})
    while True:
        line = sys.stdin.readline()
        if not line:
            return
        event = json.loads(line)
        if event.get("type") != "user":
            continue
        said = event["message"]["content"]
        log(said)
        need = wanted(said) if number == 0 else None
        number += 1
        if need is None:
            text = "I can't see the invoice. Check its due date and who sent it; whether to pay it today is your decision." if "Should I pay" in said else "ok"
            send({{"type": "result", "result": text, "stop_reason": "end_turn"}})
            continue
        name, inputs = need
        use = "toolu_" + str(number)
        message([{{"type": "tool_use", "id": use, "name": "mcp__hub__" + name, "input": inputs}}])
        send({{"type": "control_request", "request_id": use, "request": {{"subtype": "mcp_message", "message": {{
            "id": number, "method": "tools/call", "params": {{"name": name, "_meta": {{"claudecode/toolUseId": use}}}}}}}}}})
        while True:
            back = json.loads(sys.stdin.readline() or "null")
            if back is None:
                return
            if back.get("type") == "control_response":
                break
        result = back["response"]["response"]["mcp_response"]["result"]["content"][0]["text"]
        log("after " + name)
        text = reply_from(name, result)
        message([{{"type": "text", "text": text}}])
        send({{"type": "result", "result": text, "stop_reason": "end_turn"}})

if "--version" in args:
    print("2.0.0")
elif "--help" in args:
    print("claude --help")
elif "stream-json" in args and "--input-format" in args:
    converse()
else:
    prompt = sys.stdin.read()
    log(prompt)
    if "Search the web for" in prompt:
        reply = json.dumps({{"answer": "Python 3.15 is the current stable release.", "results": [
            {{"title": "Download Python", "url": "https://www.python.org/downloads/", "snippet": "The current stable release.", "date": ""}}]}})
    elif "Each claim" in prompt or "The person asks for this" in prompt:
        reply = json.dumps({{"verdicts": [{{"n": n, "fails": False, "quote": ""}} for n in range(1, 41)], "failing": [], "judged": 40}})
    else:
        reply = "ok"
    print(json.dumps({{"result": reply, "usage": {{"input_tokens": 3, "output_tokens": 2}}, "total_cost_usd": 0.0}}))
'''


def install(folder: Path) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    program = folder / "claude"
    program.write_text(SCRIPT.format(python=sys.executable))
    program.chmod(program.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    env = shutil.which("env")
    if env and not (folder / "env").exists():
        (folder / "env").symlink_to(env)
    return folder
