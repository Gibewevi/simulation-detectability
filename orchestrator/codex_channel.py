#!/usr/bin/env python3
"""Direct, persistent conversation channel Claude -> Codex (ChatGPT subscription auth, no API key).

Lets Claude (or any script) open a research thread with Codex, read its answer, and keep
debating in the SAME Codex thread, so Codex keeps its own context and can contest Claude's
objections. Every message and reply is saved under research/dialogues/<slug>/.

  python orchestrator/codex_channel.py new <slug> [--isolated] [--effort max]  < mission.md
  python orchestrator/codex_channel.py reply <slug> [--effort max]             < message.md
  python orchestrator/codex_channel.py show <slug>
  python orchestrator/codex_channel.py list

--isolated  runs Codex in an empty directory, without access to the repository, so its first
            answer cannot be influenced by Claude's existing reasoning (intellectual independence).
Codex is always read-only (sandbox_mode=read-only); it never writes to the repository.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
THREADS = HERE / "state" / "codex_threads.json"
DIALOGUES = ROOT / "research" / "dialogues"
ISOLATED_DIR = Path(tempfile.gettempdir()) / "codex-isolated-workspace"


def cfg() -> dict:
    with open(HERE / "config.toml", "rb") as f:
        return tomllib.load(f)["agents"]["codex"]


def threads() -> dict:
    return json.loads(THREADS.read_text(encoding="utf-8")) if THREADS.exists() else {}


def save_threads(t: dict) -> None:
    THREADS.parent.mkdir(parents=True, exist_ok=True)
    THREADS.write_text(json.dumps(t, indent=2), encoding="utf-8")


def run_codex(args: list[str], prompt: str, cwd: Path, timeout: int) -> tuple[str, str]:
    """Run codex with --json; return (thread_id, final message)."""
    with tempfile.TemporaryDirectory() as td:
        last = Path(td) / "last.md"
        cmd = [shutil.which("codex") or "codex", *args, "--json", "-o", str(last), "-"]
        p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", cwd=cwd, timeout=timeout)
        thread_id = ""
        for line in p.stdout.splitlines():
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                continue
            if ev.get("type") == "thread.started":
                thread_id = ev.get("thread_id", "")
        text = last.read_text(encoding="utf-8", errors="replace").strip() if last.exists() else ""
    if p.returncode != 0 or not text:
        raise RuntimeError(f"codex failed (exit {p.returncode}): {(p.stderr or '')[-1500:]}")
    return thread_id, text


def common_flags(c: dict, effort: str) -> list[str]:
    flags = ["--skip-git-repo-check", "--ignore-user-config",
             "-m", c["model"], "-c", f'model_reasoning_effort="{effort}"',
             "-c", 'sandbox_mode="read-only"', "-c", 'web_search="live"']
    if os.name == "nt":
        flags += ["-c", 'windows.sandbox="elevated"']
    return flags


def record(slug: str, who: str, text: str) -> Path:
    d = DIALOGUES / slug
    d.mkdir(parents=True, exist_ok=True)
    n = len(list(d.glob("*.md"))) + 1
    path = d / f"{n:02d}-{who}.md"
    path.write_text(f"<!-- {who} · {time.strftime('%Y-%m-%d %H:%M:%S')} -->\n\n{text.strip()}\n", encoding="utf-8")
    return path


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stdin.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("new", "reply"):
        s = sub.add_parser(name)
        s.add_argument("slug")
        s.add_argument("--effort", default=None)
        if name == "new":
            s.add_argument("--isolated", action="store_true")
    sub.add_parser("show").add_argument("slug")
    sub.add_parser("list")
    a = ap.parse_args()
    c = cfg()
    t = threads()

    if a.cmd == "list":
        for slug, info in t.items():
            print(f"{slug}: thread {info['thread_id']} · {info['turns']} turn(s) · isolated={info['isolated']}")
        return 0
    if a.cmd == "show":
        for f in sorted((DIALOGUES / a.slug).glob("*.md")):
            print(f"===== {f.name}\n{f.read_text(encoding='utf-8')}")
        return 0

    message = sys.stdin.read()
    effort = a.effort or c.get("effort", "max")
    timeout = int(c.get("timeout_s", 3600))
    if a.cmd == "new":
        if a.slug in t:
            print(f"thread '{a.slug}' exists; use `reply`")
            return 2
        cwd = ROOT
        if a.isolated:
            ISOLATED_DIR.mkdir(exist_ok=True)
            cwd = ISOLATED_DIR
        record(a.slug, "claude", message)
        tid, text = run_codex(["exec", *common_flags(c, effort), "-C", str(cwd)], message, cwd, timeout)
        if not tid:
            raise RuntimeError("no thread id returned by codex")
        t[a.slug] = {"thread_id": tid, "turns": 1, "isolated": a.isolated, "cwd": str(cwd)}
    else:
        info = t[a.slug]
        record(a.slug, "claude", message)
        _, text = run_codex(["exec", "resume", *common_flags(c, effort), info["thread_id"]],
                            message, Path(info["cwd"]), timeout)
        info["turns"] += 1
    save_threads(t)
    path = record(a.slug, "codex", text)
    print(f"[codex reply saved to {path.relative_to(ROOT).as_posix()}]\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
