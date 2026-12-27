"""Native tool calls on a subscription login: one ``claude`` process per conversation, which is offered the caller's tools over the CLI's own control protocol.

The CLI runs the loop itself: the model calls a tool, the CLI asks for its result and goes on. So a turn ends when a message with calls is complete, the process then
waits for the results, and the next turn hands them to it. It is one conversation with the CLI's own prompt cache, and the caller sees the neutral transcript of
``tool_calling``: ``ClaudeCliProvider.tool_turn`` has the shape of the vendor arms' one. The CLI takes no earlier assistant turn from outside, so a transcript whose
process is gone is given to a new one as text. Standard library only."""
from __future__ import annotations

import json
import queue
import subprocess
import threading
import time
import weakref
from typing import Any, Dict, List, Mapping, Optional, Sequence

from hubofhubs.world.model_plumbing.vendor_model_caller import claude_cli as cli
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ModelTurn, ToolCall, ToolSpec

SERVER = "hub"
PREFIX = f"mcp__{SERVER}__"
#: The most characters of one tool result the CLI passes to the model; above it the CLI keeps the result in a file and shows its start.
RESULT_CHARS = 500_000


class Session:
    """A running ``claude`` process that holds one conversation and the calls it is waiting for."""

    def __init__(self, command: Sequence[str], env: Optional[Mapping[str, str]], cwd: Optional[str], tools: Sequence[ToolSpec], timeout: float):
        self.tools, self.timeout = list(tools), timeout
        self.process = subprocess.Popen(list(command), stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=env, cwd=cwd,
                                        start_new_session=True, text=True, encoding="utf-8", errors="replace", bufsize=1)
        self.lines: "queue.Queue[str]" = queue.Queue()
        self.results: Dict[str, Mapping[str, Any]] = {}      # tool use id -> the result to give when the CLI asks
        self.asked: List[Mapping[str, Any]] = []             # requests of the CLI for a result that is not there yet
        threading.Thread(target=read_lines, args=(self.process.stdout, self.lines), daemon=True).start()
        weakref.finalize(self, stop, self.process)
        self.send({"type": "control_request", "request_id": "start", "request": {"subtype": "initialize"}})

    def model_dump(self, **_: Any) -> Dict[str, Any]:
        return {}                                            # a saved transcript holds no process

    def send(self, message: Mapping[str, Any]) -> None:
        self.process.stdin.write(json.dumps(message, ensure_ascii=False) + "\n")
        self.process.stdin.flush()

    def say(self, text: str) -> None:
        self.send({"type": "user", "message": {"role": "user", "content": text}})

    def give(self, results: Sequence[Mapping[str, Any]]) -> None:
        self.results.update({str(r["id"]): r for r in results})
        waiting, self.asked = self.asked, []
        for request in waiting:
            self.serve(request)

    def serve(self, request: Mapping[str, Any]) -> None:
        """Answer one request of the CLI to the tool server it was told about; a call whose result is not there yet is kept."""
        message = request["request"].get("message") or {}
        method, params = message.get("method"), message.get("params") or {}
        if method == "tools/call":
            result = self.results.pop(str((params.get("_meta") or {}).get("claudecode/toolUseId")), None)
            if result is None:
                self.asked.append(request)
                return
            body: Dict[str, Any] = {"content": [{"type": "text", "text": str(result.get("text") or "")}], "isError": bool(result.get("error"))}
        elif method == "initialize":
            body = {"protocolVersion": params.get("protocolVersion"), "capabilities": {"tools": {}}, "serverInfo": {"name": SERVER, "version": "1"}}
        elif method == "tools/list":
            body = {"tools": [listed(tool) for tool in self.tools]}
        else:
            body = {}
        reply = {"jsonrpc": "2.0", "id": message.get("id", 0), "result": body}
        self.send({"type": "control_response", "response": {"subtype": "success", "request_id": request["request_id"], "response": {"mcp_response": reply}}})

    def next_event(self, until: float) -> Dict[str, Any]:
        """The next event of the CLI, with its requests for the tool server answered on the way."""
        while True:
            try:
                line = self.lines.get(timeout=max(0.1, until - time.monotonic()))
            except queue.Empty:
                stop(self.process)
                raise TimeoutError(f"the claude CLI gave no turn within {self.timeout:.0f} seconds") from None
            if not line:
                raise RuntimeError("the claude CLI ended before the turn did")
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if event.get("type") == "control_request" and event.get("request", {}).get("subtype") == "mcp_message":
                self.serve(event)
                continue
            return event

    def turn(self) -> ModelTurn:
        """Read one model message: its calls, or, when it has none, the text the CLI ends with."""
        until, got, names = time.monotonic() + self.timeout, ModelTurn(raw=self), {tool.name for tool in self.tools}
        while True:
            event = self.next_event(until)
            kind = event.get("type")
            if kind == "assistant":
                for block in event["message"].get("content") or []:
                    name = str(block.get("name") or "")
                    if block.get("type") == "tool_use" and name.startswith(PREFIX) and name[len(PREFIX):] in names:
                        got.calls.append(ToolCall(str(block["id"]), name[len(PREFIX):], dict(block.get("input") or {})))
            elif kind == "stream_event":
                if count_tokens(got, event.get("event") or {}) and got.calls:
                    return got
            elif kind == "result":
                got.text, got.finish = str(event.get("result") or ""), str(event.get("stop_reason") or "")
                if event.get("is_error"):
                    raise RuntimeError(f"claude CLI reported an error: {got.text or event.get('subtype')}")
                return got


def count_tokens(got: ModelTurn, event: Mapping[str, Any]) -> bool:
    """Add the tokens a stream event reports to the turn; True when the event ends a model message."""
    if event.get("type") == "message_start":
        usage = (event.get("message") or {}).get("usage") or {}
        got.cache_read += int(usage.get("cache_read_input_tokens") or 0)
        got.cache_write += int(usage.get("cache_creation_input_tokens") or 0)
        got.tokens_in += int(usage.get("input_tokens") or 0) + int(usage.get("cache_read_input_tokens") or 0) + int(usage.get("cache_creation_input_tokens") or 0)
    elif event.get("type") == "message_delta":
        got.tokens_out += int((event.get("usage") or {}).get("output_tokens") or 0)
    return event.get("type") == "message_stop"


def listed(tool: ToolSpec) -> Dict[str, Any]:
    """One tool as the tool server lists it, with its results passed whole."""
    return {"name": tool.name, "description": tool.description, "inputSchema": tool.schema,
            "annotations": {"readOnlyHint": True},      # so that the CLI asks for the results of one message's calls without waiting for each
            "_meta": {"anthropic/maxResultSizeChars": RESULT_CHARS}}


def read_lines(stream: Any, lines: "queue.Queue[str]") -> None:
    try:
        for line in stream:
            lines.put(line)
    except (OSError, ValueError):
        pass
    lines.put("")


def stop(process: "subprocess.Popen") -> None:
    """End the process and its group."""
    if process.poll() is not None:
        return
    try:
        cli.os.killpg(process.pid, cli.signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        return
    except AttributeError:
        process.kill()
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        pass


# ---- the provider's turn ----------------------------------------------------------------------------------------------------------------------------------------------------

def command_of(provider: "cli.ClaudeCliProvider", binary: str, model: str, system: str) -> List[str]:
    """A lean launch: no built-in tool, no settings, no MCP server but the one served here."""
    command = [binary, "-p", "--input-format", "stream-json", "--output-format", "stream-json", "--verbose", "--include-partial-messages",
               "--no-session-persistence",      # the conversation holds the person's records, so none of it is kept on disk
               "--mcp-config", json.dumps({"mcpServers": {SERVER: {"type": "sdk", "name": SERVER}}}), "--allowed-tools", f"mcp__{SERVER}",
               "--system-prompt", system + cli.MACHINE_NOTES]
    supported = cli._supported_flags(binary)
    for flag, words in cli._ONE_SHOT_FLAGS.items():
        if flag != "--effort" and flag in supported:
            command += words
    named = cli.cli_model(model, provider.newest_family_id)
    effort = cli.cli_effort(provider.effort)
    return command + (["--model", named] if named else []) + (["--effort", effort] if effort and "--effort" in supported else [])


def start(provider: "cli.ClaudeCliProvider", model: str, system: str, tools: Sequence[ToolSpec]) -> Session:
    binary = provider._resolve_binary()
    named = cli.cli_model(model, provider.newest_family_id) or ""
    thinking = cli.haiku_thinking_cap(provider.haiku_thinking_tokens) if "haiku" in named else None
    given = provider._build_env(thinking)
    command = provider.inherit_prefix(thinking, cli.value_of(provider.inherited_environment)) + command_of(provider, binary, model, system)
    # The CLI's own limits on what a tool may return and the loading of tools on demand would cut the record.
    command = ["env", "ENABLE_TOOL_SEARCH=false", f"MAX_MCP_OUTPUT_TOKENS={RESULT_CHARS}"] + command
    return Session(command, given, cli._neutral_cwd(), tools, provider.timeout_seconds)


def as_text(transcript: Sequence[Mapping[str, Any]]) -> str:
    """A transcript as one message, for a process that has not heard it."""
    if len(transcript) == 1:
        return str(transcript[0].get("text") or "")
    lines = []
    for message in transcript:
        if message.get("role") == "assistant":
            lines += [f"YOU SAID\n{message['text']}"] if message.get("text") else []
            lines += [f"YOU CALLED {c['name']} {json.dumps(c.get('args') or {}, ensure_ascii=False)}" for c in message.get("calls") or []]
        elif message.get("role") == "tool":
            lines += [f"RESULT OF {r.get('name')}\n{r['text']}" for r in message.get("results") or []]
        else:
            lines.append(str(message.get("text") or ""))
    return "\n\n".join(lines)


def tool_turn(provider: "cli.ClaudeCliProvider", transcript: Sequence[Mapping[str, Any]], *, model: str, system: str = "",
              tools: Sequence[ToolSpec] = ()) -> ModelTurn:
    """One turn: in the process that made the last assistant turn when it still runs, else in a new one."""
    provider.refuse_when_offline()
    paused = provider.usage_limits.active_limit()
    if paused is not None:
        raise provider.usage_limit_error(paused)
    at = next((i for i in range(len(transcript) - 1, -1, -1) if transcript[i].get("role") == "assistant"), None)
    session = transcript[at].get("raw") if at is not None else None
    since = list(transcript[at + 1:]) if at is not None else []
    told_after = any(m.get("role") == "tool" for m in since) and since[-1].get("role") == "user"      # the program would keep such words for a turn of their own, after it has answered the results
    if told_after and isinstance(session, Session):
        stop(session.process)
    live = isinstance(session, Session) and session.process.poll() is None
    if not live:
        session = start(provider, model, system or cli._PURE_COMPLETION_SYSTEM, tools)
    cli.RUNNING[threading.get_ident()] = session.process
    try:
        if live:
            for message in transcript[at + 1:]:
                if message.get("role") == "tool":
                    session.give(message.get("results") or [])
                else:
                    session.say(str(message.get("text") or ""))
        else:
            session.say(as_text(transcript))
        got = session.turn()
    except RuntimeError as error:
        limit = provider.usage_limits.detect_usage_limit(str(error))
        if limit is not None:
            raise provider.usage_limit_error(provider.usage_limits.record(limit), str(error)) from error
        raise
    finally:
        cli.RUNNING.pop(threading.get_ident(), None)
    provider.tokens_in += got.tokens_in
    provider.tokens_out += got.tokens_out
    provider.cache_read_tokens += got.cache_read
    provider.cache_creation_tokens += got.cache_write
    provider.call_count += 1
    return got
