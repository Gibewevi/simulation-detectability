"""Adapters that call Claude Code and Codex CLIs non-interactively, on subscription auth.

Design constraints
------------------
* No API keys: `claude -p` uses the `claude auth login` (claude.ai) session, `codex exec`
  uses the `codex login` (ChatGPT) session.
* Agents are READ-ONLY. They never write to the repository themselves: they return text, and
  the orchestrator decides what is written, compiled and committed. Claude gets only read tools
  (plus web tools in the literature phase); Codex runs with `--sandbox read-only`.
* Prompts are passed on stdin (no command-line length limits, no shell quoting issues).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path


class AgentError(RuntimeError):
    """Transient or unknown failure of an agent call."""


class UsageLimitError(AgentError):
    """The subscription's usage limit (or a paid-only model) was hit: pause, never retry."""


_LIMIT_MARKERS = (
    "usage limit", "rate limit", "limit reached", "requires usage credits", "usage credits",
    "quota", "too many requests", "429", "upgrade your plan", "hit your limit",
    "hour limit", "hit your", "resets ", "weekly limit",
)


def _looks_like_limit(text: str) -> bool:
    t = (text or "").lower()
    return any(m in t for m in _LIMIT_MARKERS)


@dataclass
class CallResult:
    agent: str
    text: str
    seconds: float
    meta: dict = field(default_factory=dict)


def _which(name: str) -> str:
    path = shutil.which(name)
    if not path:
        raise AgentError(f"`{name}` CLI not found on PATH")
    return path


class ClaudeAgent:
    name = "claude"

    def __init__(self, cfg: dict, repo: Path):
        self.model = cfg.get("model", "opus")
        self.effort = cfg.get("effort", "max")
        self.timeout = int(cfg.get("timeout_s", 3600))
        self.repo = repo

    def call(self, prompt: str, *, phase: str, web: bool = False) -> CallResult:
        tools = "Read,Grep,Glob" + (",WebSearch,WebFetch" if web else "")
        cmd = [
            _which("claude"), "-p",
            "--model", self.model,
            "--effort", self.effort,
            "--output-format", "json",
            "--no-session-persistence",
            "--tools", tools,
            "--allowedTools", tools,
            "--permission-prompts", "none",   # anything that would prompt is denied
        ]
        t0 = time.time()
        try:
            proc = subprocess.run(
                cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                errors="replace", cwd=self.repo, timeout=self.timeout,
            )
        except subprocess.TimeoutExpired as e:
            raise AgentError(f"claude timed out after {self.timeout}s in phase {phase}") from e
        dt = time.time() - t0
        out = proc.stdout.strip()
        try:
            data = json.loads(out)
        except json.JSONDecodeError:
            msg = (out + "\n" + proc.stderr)[-2000:]
            if _looks_like_limit(msg):
                raise UsageLimitError(msg)
            raise AgentError(f"claude returned non-JSON output (exit {proc.returncode}): {msg}")
        text = data.get("result") or ""
        if data.get("is_error") or proc.returncode != 0:
            if _looks_like_limit(text):
                raise UsageLimitError(text)
            raise AgentError(f"claude error in phase {phase}: {text[:1000]}")
        meta = {
            "models": list((data.get("modelUsage") or {}).keys()),
            "num_turns": data.get("num_turns"),
            "usage": data.get("usage"),
        }
        return CallResult(self.name, text, dt, meta)


class CodexAgent:
    name = "codex"

    def __init__(self, cfg: dict, repo: Path):
        self.model = cfg.get("model", "gpt-6-astra")
        self.effort = cfg.get("effort", "max")
        self.effort_explore = cfg.get("effort_explore", self.effort)
        self.timeout = int(cfg.get("timeout_s", 3600))
        self.web_search = cfg.get("web_search", "live")
        self.repo = repo

    def call(self, prompt: str, *, phase: str, web: bool = False) -> CallResult:
        effort = self.effort_explore if phase == "explore" else self.effort
        with tempfile.TemporaryDirectory() as td:
            last = Path(td) / "last.md"
            cmd = [
                _which("codex"), "exec",
                "--skip-git-repo-check", "--ephemeral",
                "--ignore-user-config",          # isolate from the user's MCP servers/plugins
                "--sandbox", "read-only",
                # On Windows the default sandbox rejects even read commands; the "elevated"
                # Windows sandbox allows reads and still denies writes (verified 2026-12-02).
                *(["-c", 'windows.sandbox="elevated"'] if os.name == "nt" else []),
                "-C", str(self.repo),
                "-m", self.model,
                "-c", f'model_reasoning_effort="{effort}"',
                "-c", f'web_search="{self.web_search if web else "disabled"}"',
                "--color", "never",
                "-o", str(last),
                "-",
            ]
            t0 = time.time()
            try:
                proc = subprocess.run(
                    cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                    errors="replace", cwd=self.repo, timeout=self.timeout,
                )
            except subprocess.TimeoutExpired as e:
                raise AgentError(f"codex timed out after {self.timeout}s in phase {phase}") from e
            dt = time.time() - t0
            text = last.read_text(encoding="utf-8", errors="replace").strip() if last.exists() else ""
        if proc.returncode != 0 or not text:
            msg = (proc.stderr or "")[-2000:] + (proc.stdout or "")[-1000:]
            if _looks_like_limit(msg):
                raise UsageLimitError(msg)
            raise AgentError(f"codex error in phase {phase} (exit {proc.returncode}): {msg}")
        return CallResult(self.name, text, dt, {"model": self.model, "effort": effort})


def make_agents(cfg: dict, repo: Path) -> dict:
    agents = {}
    for name, acfg in cfg["agents"].items():
        kind = acfg.get("kind", name)
        agents[name] = (ClaudeAgent if kind == "claude" else CodexAgent)(acfg, repo)
    return agents
