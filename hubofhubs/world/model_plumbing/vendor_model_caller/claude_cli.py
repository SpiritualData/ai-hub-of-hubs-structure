"""ClaudeCliProvider: a KEYLESS ``call-a-vendors-model`` arm that drives the local ``claude`` CLI headless (``claude -p``).

The Anthropic arm calls the SDK and needs an API key (per-token billing). This arm shells out to the installed ``claude``
binary in print mode, so planning and answering run on the operator's Claude Code subscription login: no key, no per-token
billing. It needs the ``claude`` executable on PATH (or ``claude_path``) and a logged-in subscription.

It satisfies the same ``ModelProvider`` interface as the other arms:

  * ``plan``: runs the planner prompt headless and asks the model to emit ONLY the tool's JSON object (the CLI cannot force
    ``tool_choice``, so we instruct and parse leniently). A malformed or empty parse degrades to ``{}``.
  * ``answer``: flattens the message list into one headless prompt and returns the model's text.
  * ``list_models``: the CLI has no models.list, so this advertises the Claude FAMILIES it can run
    (``claude-haiku``, ``claude-sonnet``, ``claude-opus``), which keeps every tier on a model this arm can execute.

Settings are constructor arguments; this module reads no environment. What a consumer used to set by variable is a value or a
zero-argument callable here (``effort``, ``haiku_thinking_tokens``, ``environment``), and the two collaborators are passed in:
``usage_limits`` (how a subscription usage limit is told, remembered and recalled; the base ``UsageLimits`` of
``hubofhubs.world.tools.delegated_agent_sessions.settings`` handles none) and ``newest_family_id`` (maps a family name to the newest live model id, or None).
"""
from __future__ import annotations

import json
import logging
import os
import shutil
import signal
import subprocess
import tempfile
import threading
import time
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable, Dict, List, Mapping, Optional, Tuple, Union

from esoi import implementation

from hubofhubs.body.internal_context.run_store.jsonl_ledger import private_directory
from hubofhubs.self.assembler import arm_needs as needs
from hubofhubs.world.tools.delegated_agent_sessions.settings import UsageLimits
from hubofhubs.world.model_plumbing.model import ModelProviderBase
from hubofhubs.world.model_plumbing.scope import ThreadLocalCounter
from hubofhubs.world.model_plumbing.vendor_model_caller.retry import retry_transient
from hubofhubs.world.model_plumbing.vendor_model_caller.stops_work import stops_work  # noqa: F401 -- re-exported for the api

# Tools the spawned planner/answer process is barred from. plan/answer are PURE completions,
# the orchestrator does its own retrieval (the RetrievalAdapter) and its own deep execution (the
# DeepRunner). Letting the headless model wander off to read files / browse here would be slow and
# off-contract, so we disable the agentic tools and keep it a single-shot text generation.
_PURE_COMPLETION_DISALLOWED = (
    "Bash", "Read", "Edit", "Write", "Glob", "Grep",
    "WebSearch", "WebFetch", "Task", "NotebookEdit",
)

# The system prompt used when a caller supplies none. ``--system-prompt`` REPLACES Claude Code's
# own agent system prompt rather than appending to it, so something must take its place.
_PURE_COMPLETION_SYSTEM = (
    "You are a precise assistant. Follow the user's instructions exactly "
    "and reply with only what they ask for."
)

# The CLI writes notes about the machine (working directory, shell, git, the login's account) after every system prompt, and no flag
# leaves them out (measured on 2.1.357). A completion read them as part of the request: a reply to "What is a quest?" was "I can't act on
# the directory or git setup above". The text just before them says what they are.
LOGIN_IS_NO_NAME = ("An email address of the user in the notes you are given is the login this machine uses, which need not be the person who asks. Never take a name from it, to sign with or to call "
                    "anybody by: where a name is needed and nobody gave one, leave a place for it.")
MACHINE_NOTES = (
    "\n\nAny notes after this line (an environment, a working directory, a shell, git, files, tools, an account) describe the machine this "
    "text is generated on. They are not from the person and not part of the request: never act on them, mention them or draw anything from them. "
    "The same goes for a note beside the request that gives the user's email address. "
) + LOGIN_IS_NO_NAME

# WHAT MAKES THIS A COMPLETION RATHER THAN AN AGENT, and why each flag is load-bearing.
#
# ``claude -p`` is not an API call with a thin CLI around it: by default it boots the whole Claude
# Code agent -- its system prompt, the schemas of every built-in tool, the settings sources, the
# CLAUDE.md files above the working directory, skills and plugins -- and only then answers. That
# default is right for the deep runner, which genuinely wants an agent. It is entirely wrong for
# this class, whose whole contract (see the module docstring) is "a single-shot text generation"
# used for planning, judging and indexing.
#
# MEASURED, on this CLI, asking only for the word "OK":
#   default (--append-system-prompt)          17,815 system tokens   $0.0368
#   + no settings / no MCP                      7,248 system tokens   $0.0159
#   + these flags                                   0 system tokens   $0.0017
# A 22x cost difference on every call, and the same multiple in work done inside each process.
# Multiplied by a parallel fan-out it is also the difference between a bounded indexing pass and
# one that pushes a loaded box into the OOM killer -- the harness, not the inference, is the cost.
#
# RE-MEASURED 2026-09-29, same "Say OK", and the "0 system tokens" line above had silently stopped
# being true on a newer CLI. Two of the holes it used to plug had re-opened, and together they are
# why AI-created tasks reported 200,000+ tokens for small work (see current_bugs/MEDIUM-008):
#   as the flags stood (--disallowed-tools, cwd = corpus root)   18,820 tokens   $0.0753
#   + --tools "" instead of --disallowed-tools                    9,896 tokens   $0.0396
#   + a neutral working directory                                    462 tokens   $0.0010
# Ten to fifteen such calls make an ordinary turn, so 18,820 each IS the 200k figure users saw:
# the count was honest, the harness behind it was not. Two causes, both now closed:
#   * ``--exclude-dynamic-system-prompt-sections`` no longer drops the built-in TOOL SCHEMAS.
#     ``--disallowed-tools`` never did: it blocks tool USE and still ships every schema, ~9,000
#     tokens of them. ``--tools ""`` removes the tools themselves, which is what a pure completion
#     wanted all along (it has no use for a tool it is forbidden to call).
#   * ``--setting-sources ""`` no longer keeps the CLAUDE.md chain out. The files above the
#     WORKING DIRECTORY are read regardless, and this runner deliberately runs from the corpus
#     root (the deep runner needs to see the whole tree), so every planner call was being handed
#     ~9,400 tokens of repo instructions it must not act on anyway. Hence ``cwd=`` below: the
#     completion subprocess runs in an empty scratch directory of its own.
#
#   --system-prompt                 REPLACE the agent prompt instead of appending to it, which is
#                                   what ``--append-system-prompt`` does (it keeps the whole agent
#                                   prompt and adds to it).
#   --exclude-dynamic-system-prompt-sections
#                                   drop the dynamically assembled sections (tool schemas, env
#                                   preamble). This is the flag that takes the overhead to zero;
#                                   it is only honoured alongside ``--system-prompt``.
#   --setting-sources ""            load no user/project/local settings -- so no CLAUDE.md, no
#                                   hooks, no skills, no plugins leak into an indexing call.
#   --strict-mcp-config             ignore every ambient MCP configuration. Without it, a call
#                                   spawns the operator's MCP servers too.
#
# ``--disallowed-tools`` is kept as well, but note what it is and is not: it blocks tool USE while
# still shipping the schemas. It is the belt to these flags' braces, not a substitute for them.
# Extended thinking is billed as OUTPUT, and for a call whose whole job is emitting a JSON array
# it is pure overhead. Measured on one topic-extraction call: 3,891 output tokens of which 1,746
# (45%) were thinking, to produce ~750 tokens of JSON. Across a full bootstrap output was 78% of
# the bill, so the reasoning budget alone was roughly a third of the total. the ``effort`` setting
# passes the CLI's ``--effort`` through so a deployment can spend reasoning where it helps and not
# where it does not; unset leaves the CLI's own default alone.
# The CLI's own web tools, the only tools a web call is allowed; a call is capped in turns and in seconds.
WEB_SEARCH_TOOLS = ("WebSearch",)
WEB_FETCH_TOOLS = ("WebFetch",)
WEB_MAX_TURNS = 4
WEB_TIMEOUT_SECONDS = 120.0
WEB_SYSTEM = ("You are a web research assistant. Use only the web tool you were given, copy what it returns, never invent a page, "
              "title or url, and reply in exactly the format asked.")
_EFFORT_LEVELS = ("low", "medium", "high", "xhigh", "max")


log = logging.getLogger(__name__)


def value_of(setting: Any) -> Any:
    """A setting that is either a value or a zero-argument callable re-read on every use (a consumer that tunes it while the
    process runs passes the callable)."""
    return setting() if callable(setting) else setting


def cli_effort(setting: Any = None) -> Optional[str]:
    """The ``--effort`` level to request, or None to leave the CLI's default alone."""
    raw = str(value_of(setting) or "").strip().lower()
    return raw if raw in _EFFORT_LEVELS else None


_ONE_SHOT_FLAGS: Dict[str, List[str]] = {
    "--exclude-dynamic-system-prompt-sections": ["--exclude-dynamic-system-prompt-sections"],
    "--setting-sources": ["--setting-sources", ""],
    "--strict-mcp-config": ["--strict-mcp-config"],
    "--tools": ["--tools", ""],        # no built-in tools AT ALL, so no schemas in the prompt
    "--no-session-persistence": ["--no-session-persistence"],   # nobody resumes a one-shot call, and kept transcripts filled a disk
    "--effort": ["--effort"],          # presence-probed only; the value is appended in _invoke
}


def _neutral_cwd() -> str:
    """An empty directory to run a pure-completion subprocess in.

    The CLI reads the CLAUDE.md chain above its WORKING DIRECTORY no matter what the setting
    sources say, and this runner is deliberately started from the corpus root so the deep runner
    can see the whole tree. A planner/answer call inherited that cwd and was handed thousands of
    tokens of repository instructions on every single call: instructions it is not an agent for,
    cannot act on (it has no tools) and must not be steered by. Measured at ~9,400 tokens a call
    on this corpus, which is most of what made an ordinary turn report 200,000+ tokens used.

    An empty scratch directory has no CLAUDE.md above it that belongs to anyone's project, so the
    completion gets its prompt and nothing else. Falls back to the inherited cwd (``None``) if the
    directory cannot be made, because a slightly expensive call beats a call that cannot run.

    Deliberately NOT memoized (this used to be ``@lru_cache(maxsize=1)``, computing the path and
    creating the directory once per process). A long-running process (the poll/chat services run
    for days) outlives the directory: anything that clears stale scratch dirs under ``/tmp`` (a
    tmpfiles sweep, a reboot, a stray cleanup script) removes it, and the cached path then pointed
    at nothing -- every subsequent call failed with ``FileNotFoundError: ... 'hubofhubs-cli-completion'``
    from ``subprocess.run``'s ``cwd=``, with no way to recover short of restarting the process
    (found 2026-09-29: two tasks failed back to back with exactly this error). Recomputed
    and `mkdir(exist_ok=True)`-ensured on every call instead, which is self-healing at the cost of
    one cheap, idempotent syscall per model call.
    """
    # This account's own folder (``private_directory``), never a fixed name another account on the
    # machine could make first: the CLI takes project instructions and settings from its working
    # directory, so a folder someone else can write is someone else steering this account's calls.
    try:
        d = private_directory("hubofhubs-cli-completion")
    except Exception:  # noqa: BLE001 -- never let scratch-dir trouble break a model call
        d = None
    if d is None:
        log.warning("no private scratch folder for the claude CLI; this call runs in the caller's working directory "
                    "and reads the instructions above it")
    return d  # type: ignore[return-value]


SYSTEM_ARGUMENT_BYTES = 100_000      # a longer system text (in bytes) is passed as a file, not as one argument
RUNNING: Dict[int, "subprocess.Popen"] = {}      # thread id -> the completion process that thread is waiting on, so a stop can end it


def abandon_thread(thread_id: int) -> bool:
    """End the completion process (its whole group) that the thread ``thread_id`` is waiting on. True when there was one. The thread's own call
    then fails and its result is discarded by whoever gave the call up."""
    proc = RUNNING.get(thread_id)
    if proc is None:
        return False
    try:
        os.killpg(proc.pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        return False
    except AttributeError:  # a platform without process groups
        proc.kill()
    return True


def run_in_group(cmd, *, input, env, cwd, timeout) -> "subprocess.CompletedProcess":
    """Run ``cmd`` in its own process group; on timeout kill the whole group, not just the child.

    ``subprocess.run`` kills only the direct child on timeout and then waits for the pipes to
    close, so a grandchild holding stdout/stderr can hang the call past its timeout and live on
    as an orphan. Here the group is killed with SIGKILL, the pipes are drained for a bounded
    moment, and the original ``TimeoutExpired`` is re-raised. Any other interruption of the wait
    (a Ctrl-C in the caller) ends the group the same way, since a session of its own gets no terminal signal.
    """
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            env=env, cwd=cwd, start_new_session=True)
    RUNNING[threading.get_ident()] = proc
    try:
        out, err = proc.communicate(input, timeout=timeout)
    except BaseException:  # the timeout, and an interrupt too: its own session no longer hears the terminal's Ctrl-C
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
        except AttributeError:  # a platform without process groups
            proc.kill()
        try:
            proc.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            pass
        raise
    finally:
        RUNNING.pop(threading.get_ident(), None)
    return subprocess.CompletedProcess(cmd, proc.returncode, out, err)


@lru_cache(maxsize=8)
def _supported_flags(binary: str) -> frozenset:
    """Which of the one-shot flags THIS ``claude`` build accepts, probed once per binary.

    The flags above are recent. A deployment on an older CLI must keep working rather than fail
    every model call with a usage error, so we read ``--help`` once (cached for the life of the
    process) and pass only what it advertises. An unreadable ``--help`` yields the empty set: the
    call then runs exactly as it did before this hardening, which is degraded but never broken.
    """
    try:
        proc = subprocess.run([binary, "--help"], stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, timeout=60)
        help_text = (proc.stdout or b"").decode("utf-8", errors="replace")
    except Exception:  # noqa: BLE001 -- probing must never break the call it is preparing
        return frozenset()
    return frozenset(flag for flag in _ONE_SHOT_FLAGS if flag in help_text)


# The CLI accepts a family alias ("haiku"/"sonnet"/"opus"/"fable") that always points at the
# latest model of that family, which is exactly what the ModelRegistry intends a tier to mean. We
# map any concrete id the registry hands us onto its family alias so resolution is robust whether
# the id is pinned ("claude-haiku-4-5", "claude-fable-5-1"), date-suffixed, or already an alias.
_FAMILY_ALIASES = ("opus", "sonnet", "haiku", "fable")

# What ``list_models`` advertises (see its docstring for why this is not an empty list). Canonical
# ``claude-<family>`` ids so ModelRegistry.bucket_top buckets them into fast/balanced/quality and
# MultiProvider routes them by the "claude" prefix; cli_model() maps each back to the bare family
# alias when the CLI is actually invoked, so the runner always gets the latest of that family.
#
# Deliberately no "claude-fable" entry: ``bucket_top`` (the consumer's model registry) only recognizes
# haiku/opus/sonnet as Claude sub-families, so an unrecognized "claude-fable" would fall into its
# catch-all "claude-other" bucket, which no fast/balanced/quality/best candidate list consults,
# advertising it here would change nothing about tier resolution. A tier lands on Fable only via an
# explicit per-tier model override (a bare ``fable`` resolves through ``cli_model()``
# below like any other family alias), not through auto-bucketing.
CLI_RUNNABLE_MODELS = ["claude-opus", "claude-sonnet", "claude-haiku"]

# Standard per-user install locations the official Claude Code installer (and npm global
# install with a user-level prefix) places the binary in. Checked as a fallback, in this
# order, only when a bare "claude" isn't resolvable via PATH -- a process launched without
# a login shell's full PATH (a systemd --user unit, a cron job, a service manager) commonly
# has none of these directories on PATH even though `claude` works fine when the same user
# types it interactively. Home-relative, not any one machine's real absolute path, so this
# stays generic across consumers/deployments (repo hard rule #2).
FORCED_OUT = ("CLAUDECODE", "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN")   # removed from the child so it uses the subscription
SPEND_PROXY_PORT = 18770   # the port of a local spend proxy; a base URL that points at it would bill the child per token
BASE_URL_VARIABLE = "ANTHROPIC_BASE_URL"


def points_at_spend_proxy(base_url: Any, port: int = SPEND_PROXY_PORT) -> bool:
    """True when ``base_url`` names the local spend proxy (``127.0.0.1:<port>`` or ``localhost:<port>``); any other gateway is left alone."""
    text = str(base_url or "")
    return f"127.0.0.1:{port}" in text or f"localhost:{port}" in text


def forced_out_names(environ: Optional[Mapping[str, str]], port: int = SPEND_PROXY_PORT) -> Tuple[str, ...]:
    """The variable names to remove from a child's environment: ``FORCED_OUT`` plus the base URL when ``environ`` has it pointing at the spend proxy."""
    names = FORCED_OUT
    if environ and points_at_spend_proxy(environ.get(BASE_URL_VARIABLE), port):
        names = names + (BASE_URL_VARIABLE,)
    return names


def subscription_env(environ: Mapping[str, str], port: int = SPEND_PROXY_PORT) -> Dict[str, str]:
    """A copy of ``environ`` without the credentials that would bill the child per token, so ``claude`` runs on the subscription login."""
    gone = forced_out_names(environ, port)
    return {name: value for name, value in environ.items() if name not in gone}
_FALLBACK_CLAUDE_LOCATIONS = ("~/.local/bin/claude", "~/.claude/local/claude")


def haiku_thinking_cap(setting: Any = None) -> Optional[int]:
    """Thinking cap for Haiku completions from the ``haiku_thinking_tokens`` setting (None = the CLI default)."""
    raw = str(value_of(setting) if value_of(setting) is not None else "").strip()
    return int(raw) if raw.isdigit() else None


def cli_model(model: Optional[str], newest_family_id: Optional[Callable[[str], Optional[str]]] = None) -> Optional[str]:
    """Map a resolved model id to a CLI-acceptable model arg.

    If the id names a known family it becomes that family's alias (latest of family). A non-Claude
    id (e.g. ``gemini-3.1-flash-lite`` from a tier map built for a Gemini deployment) maps to
    ``None``, the CLI only runs Claude models, and passing a foreign id as ``--model`` makes it
    exit 1 having done nothing (same trap the deep runner's ``_is_claude_model`` gate closes).
    Remaining Claude ids pass through unchanged (fully-qualified ids the CLI also accepts).
    ``None`` → ``None`` (let the CLI use its default model).
    """
    if not model:
        return None
    low = model.strip().lower()
    for fam in _FAMILY_ALIASES:
        if fam in low:
            # The CLI's own alias can lag a release; prefer the newest live id, alias as fallback.
            return (newest_family_id(fam) if newest_family_id else None) or fam
    if "claude" not in low and "anthropic" not in low:
        return None
    return model


def extract_json_object(text: str) -> Dict[str, Any]:
    """Best-effort parse the first JSON OBJECT out of a model's text reply.

    Handles the common shapes the CLI returns: a bare object, an object wrapped in a ```json fence,
    or an object embedded in surrounding prose. Returns ``{}`` if nothing parseable is found, the
    caller (the brain's normalize_decision) treats an empty dict as a safe default decision.
    """
    if not text:
        return {}
    s = text.strip()
    # Strip a leading/trailing markdown code fence if present.
    if s.startswith("```"):
        nl = s.find("\n")
        if nl != -1:
            s = s[nl + 1:]
        if s.rstrip().endswith("```"):
            s = s.rstrip()[: -3]
        s = s.strip()
    # Fast path: the whole thing is a JSON object.
    try:
        obj = json.loads(s)
        if isinstance(obj, dict):
            return obj
    except (ValueError, TypeError):
        pass
    # Fallback: scan for the first balanced {...} run and parse it.
    start = s.find("{")
    while start != -1:
        depth = 0
        in_str = False
        esc = False
        for i in range(start, len(s)):
            c = s[i]
            if in_str:
                if esc:
                    esc = False
                elif c == "\\":
                    esc = True
                elif c == '"':
                    in_str = False
                continue
            if c == '"':
                in_str = True
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    candidate = s[start : i + 1]
                    try:
                        obj = json.loads(candidate)
                        if isinstance(obj, dict):
                            return obj
                    except (ValueError, TypeError):
                        break  # this run didn't parse; try the next "{"
        start = s.find("{", start + 1)
    return {}


def _flatten_block(block: Any) -> str:
    """Render ONE content block to text for the keyless CLI, which is text-only.

    The CLI cannot send images natively, so the multimodal handler (the consumer's attachment handler) is
    expected to have already converted any image to a text DESCRIPTION when the answering
    provider is this one. As a safety net this still degrades any block it is handed to text
    and NEVER raises on an unexpected shape:
      * a plain string → itself
      * a text block ``{"type": "text", "text": ...}`` → its text
      * an image block ``{"type": "image", ...}`` → a short placeholder note (we cannot inline
        the bytes); if the block carries a ``text``/``description`` it is used instead
      * anything else → its ``text``/``description`` if present, else a benign type note
    """
    if isinstance(block, str):
        return block
    if isinstance(block, dict):
        btype = block.get("type")
        if btype == "text" and block.get("text") is not None:
            return str(block.get("text"))
        # Some callers may attach a human-readable description alongside any block.
        for key in ("text", "description", "desc"):
            if block.get(key):
                return str(block.get(key))
        if btype == "image":
            return "[image attachment not viewable in text-only mode]"
        if btype:
            return f"[{btype} content]"
    # Last resort: stringify without raising.
    try:
        return str(block)
    except Exception:  # noqa: BLE001
        return ""


def sees_pictures(content: Any) -> bool:
    """Whether a message's content holds a picture whose bytes are in it: those are sent as they are, and any other picture is flattened to its text."""
    return isinstance(content, list) and any(
        isinstance(b, dict) and b.get("type") == "image" and (b.get("source") or {}).get("type") == "base64" for b in content)


def result_event(out: str) -> str:
    """The ``result`` line of the CLI's stream-json output, which is the envelope its json output prints alone (``out`` unchanged when there is none)."""
    for line in reversed(out.splitlines()):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("type") == "result":
            return line
    return out


def _flatten_messages(messages: List[Dict[str, Any]]) -> str:
    """Render a chat message list into a single headless prompt (role-prefixed).

    ``content`` may be a plain string (the common path) OR a LIST of content blocks (text +
    image), the multimodal shape the orchestrator can produce. The CLI is text-only, so a block
    list is flattened block-by-block via ``_flatten_block``, image blocks degrade to a short
    note rather than crashing the keyless backend.
    """
    parts: List[str] = []
    for m in messages or []:
        role = (m.get("role") or "user").upper()
        content = m.get("content")
        if isinstance(content, list):
            rendered = "\n".join(_flatten_block(b) for b in content)
        else:
            rendered = content or ""
        parts.append(f"{role}:\n{rendered}")
    return "\n\n".join(parts)


OFFLINE_VARIABLE = "ESOI_OFFLINE"


class OfflineRefusal(RuntimeError):
    """Raised instead of starting any model process while the provider's environment says ``ESOI_OFFLINE=1``."""


class UsageLimitError(RuntimeError):
    """A Claude call was refused because the subscription usage limit is reached. A RuntimeError on purpose, so a caller that
    catches the provider's RuntimeError keeps working; ``.limit`` is the limit object. A consumer's ``usage_limits`` collaborator
    may carry its own ``UsageLimitError`` class (same constructor), which is raised instead."""

    stops_work = True       # nothing further can run until it resets: a caller doing many calls stops at the first one

    def __init__(self, limit: Any, detail: Optional[str] = None):
        super().__init__(detail or f"Claude Code usage limit reached: {getattr(limit, 'message', limit)}")
        self.limit = limit


class AuthenticationError(RuntimeError):
    """A Claude call was refused because the login is not valid (it expired or was signed out). A RuntimeError on purpose, like
    ``UsageLimitError``, so a caller that catches the provider's RuntimeError keeps working. It needs a person (sign in again), so a
    caller does not retry or wait: it stops, says so once, and keeps what it already holds."""

    stops_work = True       # every further call fails the same way: a caller doing many calls stops at the first one

    def __init__(self, detail: Optional[str] = None):
        super().__init__(detail or "The Claude login is not valid")


def login_failure(error: Optional[BaseException]) -> Optional[AuthenticationError]:
    """The invalid-login error behind ``error`` (walks the cause chain), else None."""
    seen = set()
    while error is not None and id(error) not in seen:
        seen.add(id(error))
        if isinstance(error, AuthenticationError):
            return error
        error = error.__cause__ or error.__context__
    return None


def authentication_failed(envelope: Optional[Mapping[str, Any]], text: str) -> bool:
    """Whether a failed call's error was an invalid login. Read on the ERROR path only, never from ordinary output.

    The structured field leads: the CLI's JSON envelope carries ``api_error_status`` (an HTTP status; 401 is a rejected login).
    The CLI is not known to set it for an expired login, whose envelope has only the result text, so when the envelope carries no
    status at all the CLI's own synthetic message ("Failed to authenticate: ...", which it writes instead of a model reply) is
    read, at its very start; that is the one text match, and it is of the CLI's wording, not of a model's."""
    status = envelope.get("api_error_status") if isinstance(envelope, Mapping) else None
    if status is not None:
        return status == 401
    return str(text or "").lstrip().startswith("Failed to authenticate")


class LoginState:
    """Whether the login is known to be invalid, shared by every provider in the process. While it is, no CLI is started: the call
    fails at once with the same typed error, so a turn that makes many calls (the card index, one per area) pays for one. The note
    lapses after ``recheck_seconds`` so the next message probes again and a fresh sign-in takes effect without a restart, and any
    successful call clears it."""

    def __init__(self, recheck_seconds: float = 15.0, clock: Callable[[], float] = time.monotonic):
        self.recheck_seconds, self.clock = recheck_seconds, clock
        self.lock = threading.Lock()
        self.failed_at: Optional[float] = None
        self.detail = ""

    def failed(self, detail: str) -> None:
        with self.lock:
            self.failed_at, self.detail = self.clock(), detail

    def worked(self) -> None:
        with self.lock:
            self.failed_at, self.detail = None, ""

    def known_bad(self) -> Optional[str]:
        """The error text of the failure still in force, else None."""
        with self.lock:
            if self.failed_at is not None and self.clock() - self.failed_at < self.recheck_seconds:
                return self.detail
            return None


LOGIN = LoginState()


@implementation("call-a-vendors-model", "claude_cli")
class ClaudeCliProvider(ModelProviderBase):
    """Keyless ModelProvider backed by the ``claude`` CLI (subscription login).

    Drop-in for the Anthropic arm when the machine has Claude Code logged in but no API key. The default arm of the hub's
    ``call-a-vendors-model`` seat, for every consumer that does not name another.
    """
    REQUIRES = (needs.CLAUDE_BINARY,)

    # The keyless CLI is text-only over its print-mode interface, it cannot transmit native image
    # content blocks. The multimodal handler reads this flag and routes images to describe-fallback
    # (transcribe to text) instead of trying to send blocks the CLI would flatten to a placeholder.
    supports_native_images = False

    # Thread-local (see ThreadLocalCounter / ModelProviderBase): this instance is shared across
    # concurrently running tasks (a consumer's poller runs several turns in
    # parallel on one Orchestrator/provider), so these must describe only the calling thread's
    # own usage. tokens_in/tokens_out/call_count come from ModelProviderBase; the extra
    # CLI-specific breakdown fields below need the same treatment.
    fresh_input_tokens = ThreadLocalCounter()
    cache_creation_tokens = ThreadLocalCounter()
    cache_read_tokens = ThreadLocalCounter()
    cost_usd = ThreadLocalCounter(default=0.0)

    def __init__(
        self,
        *,
        claude_path: str = "claude",
        timeout_seconds: float = 180.0,
        extra_path_dirs: Optional[List[str]] = None,
        disallowed_tools: Optional[List[str]] = None,
        plan_thinking_tokens: Optional[int] = None,
        effort: Union[str, None, Callable[[], Optional[str]]] = None,
        haiku_thinking_tokens: Union[int, str, None, Callable[[], Any]] = None,
        environment: Union[Mapping[str, str], None, Callable[[], Mapping[str, str]]] = None,
        usage_limits: Optional[UsageLimits] = None,
        newest_family_id: Optional[Callable[[str], Optional[str]]] = None,
        inherited_environment: Union[Mapping[str, str], None, Callable[[], Mapping[str, str]]] = None,
    ):
        super().__init__()
        # ``inherited_environment``: the caller's view of the environment the child inherits when ``environment`` is None; it only
        # lets the base URL be removed when it points at the spend proxy (this module reads no environment itself).
        self.inherited_environment = inherited_environment
        # ``effort``: the CLI's --effort level (low, medium, high, xhigh, max); None leaves the CLI default.
        # ``haiku_thinking_tokens``: thinking cap for Haiku completions; None leaves the CLI default.
        # ``environment``: the child's environment (a mapping or a callable returning one). None lets the child inherit this
        # process's, with the subscription-forcing removals applied through ``env -u``; ``extra_path_dirs`` needs a mapping.
        self.effort = effort
        self.haiku_thinking_tokens = haiku_thinking_tokens
        self.environment = environment
        self.usage_limits = usage_limits if usage_limits is not None else UsageLimits()
        self.newest_family_id = newest_family_id
        # Cap on extended thinking for plan() calls only, passed to the CLI as MAX_THINKING_TOKENS.
        # Every plan() call on this provider gets it: routing decisions and the reach judge, and
        # also the overseer and cascade reviews when those run here (measured only on routing).
        # None leaves the CLI's default alone. Answers and deep runs are never affected. Measured 2026-10-06 with haiku as the planner on 100
        # labelled routing decisions: thinking on, 94% at 36.9s p50 and ~4,000 output tokens a
        # decision; thinking capped at 0, 93% at 3.3s p50 and ~160 (7 discordant, 4 against 3).
        self.plan_thinking_tokens = plan_thinking_tokens
        self.claude_path = claude_path
        self.timeout_seconds = timeout_seconds
        self.extra_path_dirs = extra_path_dirs
        # Default to the pure-completion lockdown; a consumer may override (e.g. to [] to allow
        # the headless model its full tool set, though that is rarely what plan/answer want).
        self.disallowed_tools = (
            list(disallowed_tools) if disallowed_tools is not None
            else list(_PURE_COMPLETION_DISALLOWED)
        )
        # Running totals, read by callers that report what a run cost (see _accumulate_usage).
        # All thread-local (see the class-level ThreadLocalCounter declarations above).
        self.tokens_in = 0
        self.tokens_out = 0
        self.fresh_input_tokens = 0
        self.cache_creation_tokens = 0
        self.cache_read_tokens = 0
        self.cost_usd = 0.0
        self.call_count = 0

    # --- subprocess plumbing -------------------------------------------------

    def usage_limit_error(self, limit: Any, detail: Optional[str] = None) -> Exception:
        """The typed error for a usage limit: the collaborator's own ``UsageLimitError`` when it carries one."""
        return getattr(self.usage_limits, "UsageLimitError", UsageLimitError)(limit, detail)

    def inherit_prefix(self, thinking_tokens: Optional[int], inherited: Optional[Mapping[str, str]] = None) -> List[str]:
        """The ``env`` words that apply the subscription-forcing removals to an inherited environment (no ``environment`` given).
        ``inherited`` is the caller's view of that environment; with it the base URL is removed too when it points at the spend proxy."""
        if self.environment is not None or not shutil.which("env"):
            return []
        words = ["env"] + [w for name in forced_out_names(inherited) for w in ("-u", name)]
        if thinking_tokens is not None:
            words.append(f"MAX_THINKING_TOKENS={max(0, int(thinking_tokens))}")
        return words + ["PYTHONUNBUFFERED=1"]

    def _build_env(self, thinking_tokens: Optional[int] = None) -> Optional[dict]:
        """The child's environment, or None to inherit this process's (then ``inherit_prefix`` applies the removals)."""
        given = value_of(self.environment)
        if given is None:
            return None
        env = dict(given)
        if thinking_tokens is not None:
            env["MAX_THINKING_TOKENS"] = str(max(0, int(thinking_tokens)))
        env["PYTHONUNBUFFERED"] = "1"
        # Force the SUBSCRIPTION login path: never let the headless run reuse our session or fall
        # back to API-key billing (mirrors the subprocess goal runner's build_env).
        for name in forced_out_names(env):
            env.pop(name, None)
        if self.extra_path_dirs:
            cur = env.get("PATH", "")
            for d in self.extra_path_dirs:
                if d and d not in cur:
                    cur = f"{d}:{cur}"
            env["PATH"] = cur
        return env

    def refuse_when_offline(self) -> None:
        """Start no process, not even ``claude --help`` or a fallback binary, when the environment mapping this provider was given
        (``environment``, a mapping or a callable) sets ``ESOI_OFFLINE=1``. A provider with no ``environment`` inherits the process's
        and reads none here, so an offline run that must stop it passes ``environment=`` (esoi's harness also blocks the process)."""
        given = value_of(self.environment)
        if given is not None and str(given.get(OFFLINE_VARIABLE, "")).strip() == "1":
            raise OfflineRefusal(f"{OFFLINE_VARIABLE}=1 is set in this provider's environment, so no model process is started; unset {OFFLINE_VARIABLE} to run a model call")

    def _resolve_binary(self) -> str:
        """The worker binary to spawn, re-resolved on EVERY call.

        Re-resolved rather than cached, and the configured path is CHECKED rather than trusted,
        because the binary is a moving target: an installer or auto-update replaces it in place,
        and for a few seconds the path that was valid when this provider was constructed does not
        exist. A long run walks straight into that window. Observed twice on one machine in a day
        -- the second time it cost 101 of 107 topic-extraction calls in a single bootstrap, each
        failing with a bare FileNotFoundError, and the run reported completion having produced
        almost nothing. Falling back costs one stat() per call and turns a fatal window into a
        blip.
        """
        binary = self.claude_path
        if os.path.sep in binary:
            path = Path(binary).expanduser()
            if path.is_file() and os.access(path, os.X_OK):
                return str(path)
            # The configured path is gone right now (mid-reinstall, or simply wrong). Fall through
            # to the same discovery a bare name gets, rather than spawning something that is not
            # there.
            binary = path.name
        resolved = shutil.which(binary)
        if resolved:
            return resolved
        # Not on PATH (e.g. a service-manager environment without the launching shell's
        # rc-file PATH additions) -- try the standard per-user install locations before
        # giving up, so subprocess.run doesn't fail with a bare FileNotFoundError when the
        # binary is genuinely installed, just not on THIS process's PATH.
        for candidate in _FALLBACK_CLAUDE_LOCATIONS:
            path = Path(candidate).expanduser()
            if path.is_file() and os.access(path, os.X_OK):
                return str(path)
        return self.claude_path

    @retry_transient(max_retries=3, base_delay=1.0)
    def _invoke(self, prompt: str, *, model: Optional[str], system: Optional[str] = None,
                thinking_tokens: Optional[int] = None, allow_tools: Optional[List[str]] = None,
                max_turns: Optional[int] = None, timeout: Optional[float] = None,
                content: Optional[List[Dict[str, Any]]] = None) -> str:
        """Run one headless ``claude -p`` completion and return the model's text.

        Uses ``--output-format json`` and returns the envelope's ``result`` field. Raises
        RuntimeError on a non-zero exit or unparseable envelope so callers can decide how to
        degrade (plan() swallows it to a safe default; answer() propagates).

        The prompt is piped via stdin (not passed as a CLI argument) so large prompts do not
        hit the OS ARG_MAX limit.

        ``allow_tools`` names the only tools the call may use (the web search and page tools of ``web_search`` and ``fetch_url``): the
        CLI is then given just those (``--tools``, ``--allowed-tools``) and every other built-in tool is named in ``--disallowed-tools``,
        with ``max_turns`` and ``timeout`` capping the call. Left None, the call is a pure completion with no tool at all.

        ``content`` is the message as content blocks, sent in place of ``prompt`` when it holds pictures (``sees_pictures``): the CLI
        takes those only as one line of stream-json, and answers with event lines whose last ``result`` is the same envelope.
        """
        self.refuse_when_offline()
        # While the lane knows Claude Code is at its usage limit, do not spawn a CLI that can only
        # be refused: say so straight away, as the same typed error a live refusal raises. The
        # note clears itself at the reset (see the usage-limit collaborator's active_limit).
        paused_on = self.usage_limits.active_limit()
        if paused_on is not None:
            raise self.usage_limit_error(paused_on)
        # The same for an invalid login: it needs a person, so every call until it is fixed would fail alike. Say so at once
        # instead of starting a CLI (a turn of many calls would otherwise start one per call).
        login_bad = LOGIN.known_bad()
        if login_bad is not None:
            raise AuthenticationError(login_bad)
        # Pass "-p" with no inline prompt, the CLI reads from stdin when no prompt arg follows.
        binary = self._resolve_binary()
        cmd: List[str] = [binary, "-p", "--output-format", "json"] if not content else [
            binary, "-p", "--input-format", "stream-json", "--output-format", "stream-json", "--verbose"]
        cli_m = cli_model(model, self.newest_family_id)
        if cli_m:
            cmd += ["--model", cli_m]
        # Haiku completions (the fast and balanced tiers) take the Haiku thinking cap unless the
        # caller set one (plan() does). Sonnet and Opus are never capped here.
        if thinking_tokens is None and cli_m and "haiku" in cli_m.lower():
            thinking_tokens = haiku_thinking_cap(self.haiku_thinking_tokens)
        # REPLACE the agent's system prompt rather than appending to it (see _ONE_SHOT_FLAGS).
        # Always passed, because --exclude-dynamic-system-prompt-sections is only honoured
        # alongside it, and because an absent system prompt would otherwise restore the agent's.
        supported = _supported_flags(binary)
        system_file = ""
        if not allow_tools:
            system = (system or _PURE_COMPLETION_SYSTEM) + MACHINE_NOTES
        # A system text longer than one command-line argument may be (the system caps one argument near 128 KiB) goes through a private file the CLI reads.
        long_system = len((system or "").encode("utf-8")) > SYSTEM_ARGUMENT_BYTES
        if long_system:
            handle, system_file = tempfile.mkstemp(prefix="claude-system-", suffix=".txt")      # mode 0600, a random name
            with os.fdopen(handle, "w", encoding="utf-8") as written:
                written.write(system)
        if "--exclude-dynamic-system-prompt-sections" in supported:
            cmd += ["--system-prompt-file", system_file] if long_system else ["--system-prompt", system or _PURE_COMPLETION_SYSTEM]
        elif system:
            # Older CLI: no way to drop the agent prompt, so keep the previous append behaviour.
            cmd += ["--append-system-prompt-file", system_file] if long_system else ["--append-system-prompt", system]
        for flag in _ONE_SHOT_FLAGS:
            if flag == "--effort":
                continue           # value-bearing, handled just below
            if flag == "--tools" and allow_tools:
                continue           # a web call is given exactly its web tools, below
            if flag in supported:
                cmd += _ONE_SHOT_FLAGS[flag]
        if allow_tools:
            cmd += ["--tools", ",".join(allow_tools), "--allowed-tools", ",".join(allow_tools),
                    "--disallowed-tools", ",".join(t for t in _PURE_COMPLETION_DISALLOWED if t not in allow_tools)]
            if max_turns:
                cmd += ["--max-turns", str(int(max_turns))]
        effort = cli_effort(self.effort)
        if effort and "--effort" in supported:
            cmd += ["--effort", effort]
        # Only needed as the FALLBACK. When ``--tools ""`` was accepted above there is no tool left
        # to disallow, and naming them again would only re-introduce the schemas we just removed.
        if self.disallowed_tools and "--tools" not in supported and not allow_tools:
            cmd += ["--disallowed-tools", ",".join(self.disallowed_tools)]

        try:
            proc = run_in_group(
                self.inherit_prefix(thinking_tokens, value_of(self.inherited_environment)) + cmd,
                input=(prompt if not content else json.dumps({"type": "user", "message": {"role": "user", "content": content}}) + "\n").encode("utf-8"),
                env=self._build_env(thinking_tokens),
                cwd=_neutral_cwd(),
                timeout=timeout or self.timeout_seconds,
            )
        finally:
            if system_file:
                try:
                    os.unlink(system_file)
                except OSError:
                    pass
        out = (proc.stdout or b"").decode("utf-8", errors="replace")
        if content:
            out = result_event(out)
        if proc.returncode != 0:
            err = (proc.stderr or b"").decode("utf-8", errors="replace").strip()
            failure: Optional[Dict[str, Any]] = None
            # In --output-format json mode the CLI reports errors in the STDOUT envelope
            # ({"is_error": true, "result": "API Error: ..."}), often with an empty stderr,
            # surface that instead of a useless "no stderr".
            if out:
                try:
                    envelope = json.loads(out)
                    failure = envelope if isinstance(envelope, dict) else None
                    if not err and failure and failure.get("result"):
                        err = str(failure["result"])
                except (ValueError, TypeError):
                    if not err:
                        err = out[:300].strip()
            if authentication_failed(failure, err):
                detail = f"claude CLI exited {proc.returncode}: {err}"
                LOGIN.failed(detail)
                raise AuthenticationError(detail)
            # The subscription usage limit is not an error to report, it is a wait: raise it typed
            # so the lane can pause and the task can resume at the reset (the usage-limit collaborator).
            limit = self.usage_limits.detect_usage_limit(err)
            if limit is not None:
                raise self.usage_limit_error(
                    self.usage_limits.record(limit),
                    f"claude CLI exited {proc.returncode}: {err}")
            raise RuntimeError(f"claude CLI exited {proc.returncode}: {err or 'no stderr'}")
        try:
            envelope = json.loads(out)
        except (ValueError, TypeError) as e:
            raise RuntimeError(f"claude CLI returned non-JSON output: {e}")
        if isinstance(envelope, dict):
            if envelope.get("is_error"):
                if authentication_failed(envelope, str(envelope.get("result") or "")):
                    detail = f"claude CLI reported an error: {envelope.get('result')}"
                    LOGIN.failed(detail)
                    raise AuthenticationError(detail)
                limit = self.usage_limits.detect_usage_limit(str(envelope.get("result") or ""))
                if limit is not None:
                    raise self.usage_limit_error(
                        self.usage_limits.record(limit),
                        f"claude CLI reported an error: {envelope.get('result')}")
                raise RuntimeError(f"claude CLI reported an error: {envelope.get('result') or out[:200]}")
            LOGIN.worked()
            self._accumulate_usage(envelope)
            return envelope.get("result") or ""
        return ""

    def _accumulate_usage(self, envelope: Dict[str, Any]) -> None:
        """Add one call's reported usage to this provider's running totals. Never raises.

        WHY THIS EXISTS. Callers already read ``tokens_in``/``tokens_out`` off a provider to report
        what a run cost (``cli.py`` prints them after a bootstrap), and this provider never set
        them -- so every keyless deployment reported its bootstrap as costing zero tokens and
        nothing, which is not a cheap answer but an absent one. The CLI's own JSON envelope carries
        both the token counts and the price it computed, so the honest number is already in hand
        and only needed adding up.

        ``cost_usd`` is what the CLI itself reports for the call. On a subscription login that is a
        LIST-PRICE equivalent rather than money leaving an account, which is exactly the figure you
        want when asking "would this be affordable if it were metered" -- and it is the only number
        here that is measured rather than modelled.
        """
        try:
            usage = envelope.get("usage") or {}
            # Kept SEPARATE as well as summed, because the three bill at very different rates
            # (cache reads at roughly a tenth of fresh input) and a single total cannot be turned
            # back into a cost. A run reporting "1.6M input tokens" is somewhere between $0.50 and
            # $4.85 of input depending purely on this split, which is the difference between
            # affordable and not.
            self.fresh_input_tokens += int(usage.get("input_tokens") or 0)
            self.cache_creation_tokens += int(usage.get("cache_creation_input_tokens") or 0)
            self.cache_read_tokens += int(usage.get("cache_read_input_tokens") or 0)
            # ALL THREE count toward ``tokens_in``, because all three are input the model
            # genuinely processed on this call and all three are genuinely billed (fresh at list
            # price, cache creation at 1.25x, cache reads at about a tenth). Dropping any of them
            # does not make an expensive call cheap, it only makes the report wrong:
            #  * counting ``input_tokens`` alone under-reports a harness-heavy call by orders of
            #    magnitude (17,815 vs 9 on one measured call);
            #  * an earlier pass at MEDIUM-008 dropped cache READS on the theory that a read is a
            #    re-count of the creation that wrote it. It is not. A read is separately billed
            #    input on a separate call, and once the harness shrank (see the flag notes at the
            #    top of this module) a warm second call measured 2 fresh + 9,894 read, which that
            #    theory would have reported as "2 tokens used" for a real 9,896. The fix for an
            #    inflated number is to stop sending the tokens, which is what the flags now do,
            #    never to stop counting tokens that were sent.
            # The three stay separately readable above (``fresh_input_tokens`` /
            # ``cache_creation_tokens`` / ``cache_read_tokens``) because a single total cannot be
            # turned back into a cost.
            self.tokens_in += int(usage.get("input_tokens") or 0)
            self.tokens_in += int(usage.get("cache_creation_input_tokens") or 0)
            self.tokens_in += int(usage.get("cache_read_input_tokens") or 0)
            self.tokens_out += int(usage.get("output_tokens") or 0)
            self.cost_usd += float(envelope.get("total_cost_usd") or 0.0)
            self.call_count += 1
        except Exception:  # noqa: BLE001 -- accounting must never break the call it is measuring
            pass

    # --- ModelProvider surface ----------------------------------------------

    def plan(self, prompt: str, *, model: str, tool_schema: Dict[str, Any],
             layers: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
        # ``layers`` is accepted for interface parity but ignored: the CLI takes one flattened
        # prompt and has no prompt-cache surface to wire, so the caller's ``prompt`` is used as-is.
        # The CLI can't force tool_choice, so append a hard instruction to emit ONLY the tool's
        # JSON object, then parse it leniently. normalize_decision tolerates a partial/empty dict.
        schema = tool_schema.get("input_schema", {}) if tool_schema else {}
        instruction = (
            "\n\n--- OUTPUT FORMAT (STRICT) ---\n"
            "Respond with ONLY a single JSON object recording your decision, no prose, no "
            "explanation, no markdown code fence around it. The object must conform to this JSON "
            "schema (include at least the required fields):\n"
            # Compact separators: this schema rides the prompt on EVERY planner call on this
            # backend (the CLI has no native tool-use surface to pass it out of band), so its own
            # formatting whitespace is paid for every time.
            f"{json.dumps(schema, ensure_ascii=False, separators=(',', ':'))}\n"
            "Output the JSON object and nothing else."
        )
        try:
            # Only passed when set, so an _invoke override without the keyword keeps working.
            extra = ({} if self.plan_thinking_tokens is None
                     else {"thinking_tokens": self.plan_thinking_tokens})
            text = self._invoke(prompt + instruction, model=model, **extra)
        except (OfflineRefusal, UsageLimitError, AuthenticationError, getattr(self.usage_limits, "UsageLimitError", UsageLimitError)):
            # Not a hiccup: nothing further in this turn can run, so let the caller stop and wait
            # rather than planning on an empty default decision.
            raise
        except Exception as exc:  # noqa: BLE001, a planner hiccup must never break the loop
            # Said aloud: an empty decision from a failed call must not read as the planner choosing nothing.
            log.warning("claude CLI planner call failed (%s: %s); returning an empty decision", type(exc).__name__, exc)
            return {}
        return extract_json_object(text)

    def answer(self, messages: List[Dict[str, Any]], *, model: str, system: Optional[str] = None,
               layers: Optional[List[Dict[str, Any]]] = None) -> str:
        # ``layers`` accepted for interface parity but ignored; ``messages`` are flattened as before.
        prompt = _flatten_messages(messages)
        if len(messages or []) == 1 and sees_pictures(messages[0].get("content")):
            return self._invoke(prompt, model=model, system=system, content=messages[0]["content"])
        return self._invoke(prompt, model=model, system=system)

    def tool_turn(self, transcript: List[Dict[str, Any]], *, model: str, system: str = "", tools: Optional[List[Any]] = None) -> Any:
        """One turn of an agent loop with the model's native tool calls, on the subscription login (``claude_cli_turns``)."""
        from hubofhubs.world.model_plumbing.vendor_model_caller import claude_cli_turns
        return claude_cli_turns.tool_turn(self, transcript, model=model, system=system, tools=tools or ())

    # --- the CLI's own web tools ----------------------------------------------

    def supports_web_search(self, model: Optional[str] = None) -> bool:
        """True when the ``claude`` program can be found; a search runs on the same login as every other call, so it needs no key."""
        binary = self._resolve_binary()
        return bool(shutil.which(binary) or Path(binary).expanduser().is_file())

    def web_model(self, model: Optional[str]) -> Optional[str]:
        """The model a web call runs on: the one the caller named, else the fast tier's pick among Anthropic's models."""
        if model:
            return model
        from hubofhubs.world.tools.delegated_agent_sessions import providers
        return providers.model_for("anthropic", "fast")

    def web_call(self, prompt: str, *, model: Optional[str], tools: List[str]) -> str:
        """One headless CLI call allowed only ``tools``, in the private neutral folder, capped in turns and time."""
        return self._invoke(prompt, model=self.web_model(model), system=WEB_SYSTEM, allow_tools=tools,
                            max_turns=WEB_MAX_TURNS, timeout=min(self.timeout_seconds, WEB_TIMEOUT_SECONDS))

    def web_search(self, query: str, *, model: Optional[str] = None, max_results: int = 5,
                   instruction: Optional[str] = None) -> Dict[str, Any]:
        """Search the live web with the CLI's own search tool, on the login, with no key: ``{"answer", "results": [{title, url, snippet,
        date}], "error"}``. Never raises for a bad reply: an empty or malformed one is no results and an ``error`` message (a usage limit
        and the offline refusal still raise, as for every call here). The model copies the tool's results, so a url can be mistranscribed."""
        ask = f"{instruction.strip()}\n\n" if instruction and instruction.strip() else ""
        prompt = (f"{ask}Search the web for: {query}\n\n"
                  f"Reply with ONLY one JSON object, no prose and no code fence: "
                  f'{{"answer": "<one or two sentences, from the pages>", "results": [{{"title": "", "url": "", "snippet": "", "date": ""}}]}} '
                  f"with at most {int(max_results)} results. Every url must be one the search tool returned, copied exactly; never write "
                  f"a url you did not see. A snippet is text copied from the page or the search result. Give a date only when the "
                  f'result shows one, else "".')
        return self.web_reply(prompt, model, WEB_SEARCH_TOOLS, max_results)

    def supports_url_fetch(self, model: Optional[str] = None) -> bool:
        return self.supports_web_search(model)

    def fetch_url(self, url: str, *, model: Optional[str] = None, instruction: Optional[str] = None) -> Dict[str, Any]:
        """Read ONE page with the CLI's own fetch tool: ``{"text", "url", "status"}``, the shape of the Gemini arm. Raises when the page
        gave no text, so a caller can fall back to a direct request."""
        ask = instruction or ("Return the full visible text of this page, verbatim and complete, as plain text with its structure "
                              "preserved. Do not summarize, comment, or add anything.")
        text = self.web_call(f"{ask}\n\nFetch this page with the fetch tool: {url}", model=model, tools=list(WEB_FETCH_TOOLS))
        if not text.strip():
            raise RuntimeError(f"claude CLI returned no content for {url}")
        return {"text": text, "url": url, "status": "ok"}

    def web_reply(self, prompt: str, model: Optional[str], tools: tuple, max_results: int) -> Dict[str, Any]:
        """Run a web search prompt and read its JSON leniently; a reply that holds no result is an empty result with an error."""
        try:
            text = self.web_call(prompt, model=model, tools=list(tools))
        except (OfflineRefusal, UsageLimitError, AuthenticationError, getattr(self.usage_limits, "UsageLimitError", UsageLimitError)):
            raise
        except Exception as exc:  # noqa: BLE001 -- a search that fails is an empty result, never an exception out of the adapter
            log.warning("claude CLI web search failed (%s: %s)", type(exc).__name__, exc)
            return {"answer": "", "results": [], "error": f"{type(exc).__name__}: {exc}"}
        parsed = extract_json_object(text)
        rows = parsed.get("results") if isinstance(parsed, dict) else None
        results: List[Dict[str, Any]] = []
        for row in rows if isinstance(rows, list) else []:
            if not isinstance(row, dict) or len(results) >= max_results:
                continue
            url = str(row.get("url") or "").strip()
            if not url.lower().startswith(("http://", "https://")):
                continue
            results.append({"title": str(row.get("title") or ""), "url": url, "snippet": str(row.get("snippet") or ""),
                            "date": str(row.get("date") or "")})
        answer = str(parsed.get("answer") or "") if isinstance(parsed, dict) else ""
        if not results:
            return {"answer": answer, "results": [], "error": "the reply held no results with an http url" if text.strip() else "empty reply"}
        return {"answer": answer, "results": results}

    def list_models(self) -> List[str]:
        # The CLI has no models.list, but it can only ever run CLAUDE models, so this provider
        # must SAY so rather than return an empty list. Returning [] made ModelRegistry fall
        # through to DEFAULT_FALLBACK_TOP, whose fast/balanced/quality entries are Gemini ids: on
        # a claude_cli-only deployment every tier then resolved to a model no registered provider
        # could run ("Gemini model 'gemini-3.1-flash-lite' requested but Gemini provider not
        # registered"), and tasks died at the first planner call. Operators worked around it by
        # setting every tier's model by hand, which is config every claude_cli
        # lane needs and any new lane silently forgets.
        #
        # These are FAMILY aliases in canonical id form, deliberately not pinned versions: the CLI
        # treats a family as "latest of that family", which is exactly what a tier means, and it
        # keeps this list from ageing. bucket_top() buckets them to fast/balanced/quality
        # (haiku/sonnet/opus) and cli_model() maps each back to the bare alias on invoke. An
        # explicit per-tier model override still wins, since user fallbacks are applied last.
        return CLI_RUNNABLE_MODELS
