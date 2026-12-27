"""Native tool calls through the CLI: the calls of one message come back, their results go to the same process, and it ends with the conversation.

A stand-in ``claude`` speaks the control protocol, so no model is reached."""
import gc
import sys

from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ToolSpec, tool_message, user_message

STAND_IN = f"""#!{sys.executable}
import json, sys

def out(event):
    print(json.dumps(event), flush=True)

def heard():
    return json.loads(sys.stdin.readline())

def ask(number, method, params):
    out({{"type": "control_request", "request_id": str(number), "request": {{"subtype": "mcp_message", "message": {{"id": number, "method": method, "params": params}}}}}})
    return heard()["response"]["response"]["mcp_response"]["result"]

def message(*blocks):
    out({{"type": "stream_event", "event": {{"type": "message_start", "message": {{"usage": {{"input_tokens": 3}}}}}}}})
    out({{"type": "assistant", "message": {{"content": list(blocks)}}}})
    out({{"type": "stream_event", "event": {{"type": "message_stop"}}}})

if "--help" in sys.argv:
    print("--tools --setting-sources --strict-mcp-config --exclude-dynamic-system-prompt-sections")
    sys.exit()
heard()
words = heard()["message"]["content"]
tools = [t["name"] for t in ask(1, "tools/list", {{}})["tools"]]
message({{"type": "tool_use", "id": "a", "name": "mcp__hub__read", "input": {{"q": words}}}},
        {{"type": "tool_use", "id": "b", "name": "mcp__hub__read", "input": {{}}}},
        {{"type": "tool_use", "id": "x", "name": "mcp__hub__made_up", "input": {{}}}})
got = [ask(n, "tools/call", {{"name": "read", "_meta": {{"claudecode/toolUseId": i}}}})["content"][0]["text"] for n, i in ((2, "a"), (3, "b"))]
text = " ".join(tools + got)
message({{"type": "text", "text": text}})
out({{"type": "result", "result": text}})
message({{"type": "text", "text": heard()["message"]["content"]}})
out({{"type": "result", "result": "again"}})
sys.stdin.read()
"""


def test_calls_come_back_results_go_in_and_the_process_ends_with_the_conversation(tmp_path):
    binary = tmp_path / "claude"
    binary.write_text(STAND_IN, encoding="utf-8")
    binary.chmod(0o700)
    provider = ClaudeCliProvider(claude_path=str(binary), timeout_seconds=20)
    tools = [ToolSpec("read", "Reads.")]
    transcript = [user_message("when?")]
    first = provider.tool_turn(transcript, model="claude-haiku", system="Be short.", tools=tools)
    assert [(c.id, c.name, c.args) for c in first.calls] == [("a", "read", {"q": "when?"}), ("b", "read", {})]
    process = first.raw.process
    transcript += [first.as_message(), tool_message([{"id": "a", "name": "read", "text": "May"}, {"id": "b", "name": "read", "text": "June"}])]
    second = provider.tool_turn(transcript, model="claude-haiku", system="Be short.", tools=tools)
    assert second.text == "read May June" and second.raw.process is process
    transcript += [second.as_message(), user_message("again")]
    assert provider.tool_turn(transcript, model="claude-haiku", system="Be short.", tools=tools).text == "again"
    assert provider.tokens_in == 9 and process.poll() is None
    del first, second, transcript
    gc.collect()
    assert process.wait(timeout=5) is not None


def test_words_after_the_results_are_read_with_them_in_a_new_process(tmp_path):
    binary = tmp_path / "claude"
    binary.write_text(STAND_IN, encoding="utf-8")
    binary.chmod(0o700)
    provider = ClaudeCliProvider(claude_path=str(binary), timeout_seconds=20)
    tools = [ToolSpec("read", "Reads.")]
    transcript = [user_message("when?")]
    first = provider.tool_turn(transcript, model="claude-haiku", system="s", tools=[ToolSpec("read", "Reads.", {"type": "object", "properties": {}})])
    transcript += [first.as_message(), tool_message([{"id": "a", "name": "read", "text": "May"}, {"id": "b", "name": "read", "text": "June"}]), user_message("Begin at once.")]
    second = provider.tool_turn(transcript, model="claude-haiku", system="s", tools=[ToolSpec("read", "Reads.", {"type": "object", "properties": {}})])
    read = second.calls[0].args["q"]
    assert first.raw.process.poll() is not None and "June" in read and read.endswith("Begin at once.")


def test_no_process_starts_while_offline():
    provider = ClaudeCliProvider(environment={"ESOI_OFFLINE": "1"})
    try:
        provider.tool_turn([user_message("hi")], model="claude-haiku")
    except RuntimeError as error:
        assert "ESOI_OFFLINE" in str(error)
    else:
        raise AssertionError("it started")
