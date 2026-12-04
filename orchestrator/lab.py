#!/usr/bin/env python3
"""Adversarial research orchestrator: Claude × Codex × Lean 4.

Commands
  python orchestrator/lab.py ping        # test both agents (2 cheap calls)
  python orchestrator/lab.py run         # run up to budget.max_cycles_per_run cycles (resumable)
  python orchestrator/lab.py status      # show state, budget usage, roles of next cycle
  python orchestrator/lab.py pause       # ask a running/next run to stop before its next model call
  python orchestrator/lab.py resume      # clear the pause flag
  python orchestrator/lab.py report      # write reports/SUMMARY.md from the repository state
  python orchestrator/lab.py selftest    # offline tests (no model calls)

Cycle = explore(both, independent) -> critique(both, cross) -> synthesis(principal)
        -> formalize(formalist, Lean repair loop) -> audit(the other AI) -> literature(principal)
        -> direction(principal: updates RESEARCH_STATE / NEXT_TASKS / RESEARCH_LOG).
Roles rotate: principal = agents[c % 2], formalist = agents[(c // 2) % 2], so all four
(principal, formalist) combinations occur every 4 cycles; the auditor is always the AI that did
NOT formalize; each AI critiques the other's exploration every cycle.

Every phase output is written to disk and recorded in state.json before the next phase starts,
so an interrupted run resumes exactly where it stopped.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "scripts"))

import prompts as P  # noqa: E402
from agents import AgentError, UsageLimitError, make_agents  # noqa: E402

STATE_DIR = HERE / "state"
STATE_FILE = STATE_DIR / "state.json"
PAUSE_FILE = STATE_DIR / "PAUSE"
LOCK_FILE = STATE_DIR / "run.lock"
LEAN_DIR = ROOT / "lean"
AGENT_ORDER = ["claude", "codex"]
PHASES = ["explore", "critique", "synthesis", "formalize", "audit", "literature", "direction"]


# ----------------------------------------------------------------------------- utilities

def now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read(path: Path, default: str = "") -> str:
    return path.read_text(encoding="utf-8") if path.exists() else default


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def log(msg: str) -> None:
    line = f"[{now()}] {msg}"
    print(line, flush=True)
    runtime = HERE / "runtime"
    runtime.mkdir(exist_ok=True)
    with open(runtime / "orchestrator.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def load_config() -> dict:
    with open(HERE / "config.toml", "rb") as f:
        return tomllib.load(f)


def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {"cycle": 1, "completed": [], "calls": [], "history": [], "last_branch": "main",
            "directions": {}, "status": "idle"}


def save_state(st: dict) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    tmp = STATE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, STATE_FILE)


def roles(cycle: int) -> dict:
    principal = AGENT_ORDER[cycle % 2]
    formalist = AGENT_ORDER[(cycle // 2) % 2]
    other = lambda a: AGENT_ORDER[1 - AGENT_ORDER.index(a)]  # noqa: E731
    return {"principal": principal, "contradictor": other(principal),
            "formalist": formalist, "auditor": other(formalist)}


def cdir(cycle: int) -> Path:
    return ROOT / "research" / "cycles" / f"C{cycle:04d}"


# ----------------------------------------------------------------------------- stagnation

def shingles(text: str, k: int = 5) -> set:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {" ".join(words[i:i + k]) for i in range(max(0, len(words) - k + 1))}


def jaccard(a: str, b: str) -> float:
    sa, sb = shingles(a), shingles(b)
    return len(sa & sb) / len(sa | sb) if sa and sb else 0.0


def stagnation_note(st: dict, cfg: dict) -> str:
    hist = st.get("history", [])
    thr = cfg["stagnation"]["similarity_threshold"]
    notes = []
    if hist and hist[-1].get("max_similarity", 0) >= thr:
        notes.append(f"STAGNATION WARNING: the last synthesis was {hist[-1]['max_similarity']:.0%} similar "
                     "to an earlier one. You MUST change direction: pick an unexplored task or invent a "
                     "radically different approach.")
    dead = [d for d, n in st.get("directions", {}).items()
            if n >= cfg["stagnation"]["max_failed_cycles_per_direction"]]
    if dead:
        notes.append("PARKED DIRECTIONS (failed repeatedly; do not resume without a new idea): " + "; ".join(dead))
    return ("\n".join(notes) + "\n") if notes else ""


# ----------------------------------------------------------------------------- git

def git(*args: str, check: bool = True) -> str:
    p = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    if check and p.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {p.stderr.strip()}")
    return p.stdout.strip()


def git_commit(msg: str) -> None:
    git("add", "-A", "research", "counterexamples", "literature", "lean", "paper", "experiments",
        "orchestrator", "RESEARCH_STATE.md", "RESEARCH_LOG.md", "NEXT_TASKS.md", "reports", check=False)
    if git("status", "--porcelain", check=False):
        git("commit", "-q", "-m", msg + "\n\nAutomated by orchestrator/lab.py")


# ----------------------------------------------------------------------------- Lean

def lean_gate(cycle: int, lean_src: str) -> tuple[bool, str, str]:
    """Write the cycle file, compile it, and (if OK) add it to the library and run the full gate.
    Returns (ok, compiler/audit output, axiom report)."""
    import check_lean as CL
    rel = f"SimLab/Cycles/C{cycle:04d}.lean"
    path = LEAN_DIR / rel
    # `import SimLab` would create an import cycle (the root imports this file): expand it into the
    # root's current imports instead.
    root_imports = [l for l in read(LEAN_DIR / "SimLab.lean").splitlines()
                    if l.startswith("import ") and f"C{cycle:04d}" not in l]
    lean_src = re.sub(r"^import SimLab\s*$", "\n".join(root_imports), lean_src, flags=re.M)
    write(path, lean_src)
    problems = CL.scan_forbidden([path])
    if problems:
        return False, "Forbidden constructs:\n" + "\n".join(problems), ""
    ok, out = CL.compile_file(rel)
    if not ok:
        return False, out[-6000:], ""
    # integrate into the library, rebuild, audit axioms of the whole library
    root = LEAN_DIR / "SimLab.lean"
    imp = f"import SimLab.Cycles.C{cycle:04d}"
    src = read(root)
    if imp not in src:
        write(root, src.rstrip() + "\n" + imp)
    built, bout = CL.lake_build()
    aok, report = CL.audit_axioms() if built else (False, "")
    if not (built and aok):
        write(root, src)  # roll back the import
        return False, (bout[-4000:] if not built else "") + "\n" + report, report
    return True, out[-3000:], report


def extract_lean(text: str) -> str | None:
    m = re.search(r"```lean\s*\n(.*?)```", text, re.S)
    return m.group(1).strip() if m else None


# ----------------------------------------------------------------------------- engine

class Budget:
    def __init__(self, cfg: dict, st: dict):
        self.cfg, self.st = cfg["budget"], st
        self.calls_this_run = 0

    def check(self) -> None:
        if PAUSE_FILE.exists():
            raise Paused("pause flag present (python orchestrator/lab.py resume to clear)")
        if self.calls_this_run >= self.cfg["max_calls_per_run"]:
            raise Paused(f"per-run call cap reached ({self.cfg['max_calls_per_run']})")
        cutoff = time.time() - 86400
        recent = [c for c in self.st["calls"] if c["t"] >= cutoff]
        if len(recent) >= self.cfg["max_calls_per_day"]:
            raise Paused(f"24h call cap reached ({self.cfg['max_calls_per_day']})")

    def record(self, agent: str, phase: str, seconds: float, ok: bool) -> None:
        self.calls_this_run += 1
        self.st["calls"].append({"t": time.time(), "agent": agent, "phase": phase,
                                 "seconds": round(seconds, 1), "ok": ok})
        self.st["calls"] = self.st["calls"][-500:]
        save_state(self.st)


class Paused(Exception):
    pass


class Lab:
    def __init__(self):
        self.cfg = load_config()
        self.st = load_state()
        self.agents = make_agents(self.cfg, ROOT)
        self.budget = Budget(self.cfg, self.st)

    # -- model call with budget, pause, retry and error handling
    def ask(self, agent: str, prompt: str, phase: str, web: bool = False) -> str:
        retries = self.cfg["budget"]["retries_on_transient_error"]
        for attempt in range(retries + 1):
            self.budget.check()
            time.sleep(self.cfg["budget"]["min_seconds_between_calls"])
            log(f"cycle {self.st['cycle']} · {phase} · {agent} · calling (attempt {attempt + 1})")
            t0 = time.time()
            try:
                res = self.agents[agent].call(prompt, phase=phase, web=web)
            except UsageLimitError as e:
                self.budget.record(agent, phase, time.time() - t0, False)
                raise Paused(f"{agent}: subscription usage limit — {str(e)[:300]}")
            except AgentError as e:
                self.budget.record(agent, phase, time.time() - t0, False)
                log(f"  error: {str(e)[:500]}")
                if attempt == retries:
                    raise
                continue
            self.budget.record(agent, phase, res.seconds, True)
            log(f"  done in {res.seconds:.0f}s ({len(res.text)} chars) {res.meta.get('models', '')}")
            return res.text
        raise AgentError("unreachable")

    def done(self, key: str) -> bool:
        return key in self.st["completed"]

    def mark(self, key: str, commit_msg: str) -> None:
        self.st["completed"].append(key)
        save_state(self.st)
        if self.cfg["git"]["commit_each_phase"]:
            git_commit(commit_msg)

    def ctx(self) -> dict:
        return {
            "charter": P.CHARTER,
            "cycle": self.st["cycle"],
            "state": read(ROOT / "RESEARCH_STATE.md"),
            "theorems": read(ROOT / "research" / "THEOREMS.md"),
            "next_tasks": read(ROOT / "NEXT_TASKS.md"),
            "stagnation": stagnation_note(self.st, self.cfg),
        }

    # -- branch handling
    def ensure_branch(self) -> None:
        c = self.st["cycle"]
        br = f"{self.cfg['git']['branch_prefix']}C{c:04d}"
        current = git("rev-parse", "--abbrev-ref", "HEAD")
        if current == br:
            return
        existing = git("branch", "--list", br)
        if existing:
            git("checkout", "-q", br)
        else:
            git("checkout", "-q", "-b", br, self.st.get("last_branch", "main"))
        log(f"on branch {br}")

    # -- one full cycle
    def cycle(self) -> None:
        c = self.st["cycle"]
        R = roles(c)
        d = cdir(c)
        self.ensure_branch()
        log(f"=== cycle {c} · roles {R}")
        ctx = self.ctx()

        # 1-2. independent exploration
        for a in AGENT_ORDER:
            key = f"C{c}:explore:{a}"
            if not self.done(key):
                role = "principal investigator" if R["principal"] == a else "contradictor"
                txt = self.ask(a, P.EXPLORE.format(**ctx, role=role), "explore", web=True)
                write(d / f"explore-{a}.md", f"# Cycle {c} — independent exploration by {a}\n\n{txt}")
                self.mark(key, f"cycle {c}: exploration by {a}")

        # 3-5. cross critique (each AI attacks the other's exploration)
        for a in AGENT_ORDER:
            author = AGENT_ORDER[1 - AGENT_ORDER.index(a)]
            key = f"C{c}:critique:{a}"
            if not self.done(key):
                work = read(d / f"explore-{author}.md")
                txt = self.ask(a, P.CRITIQUE.format(**ctx, author=author, work=work), "critique", web=True)
                write(ROOT / "counterexamples" / f"C{c:04d}-{a}-on-{author}.md",
                      f"# Cycle {c} — {a} attacks {author}'s exploration\n\n{txt}")
                self.mark(key, f"cycle {c}: critique by {a} of {author}")

        # 6. synthesis by principal
        key = f"C{c}:synthesis"
        if not self.done(key):
            txt = self.ask(R["principal"], P.SYNTHESIS.format(
                **ctx,
                explore_claude=read(d / "explore-claude.md"), explore_codex=read(d / "explore-codex.md"),
                critique_claude=read(ROOT / "counterexamples" / f"C{c:04d}-claude-on-codex.md"),
                critique_codex=read(ROOT / "counterexamples" / f"C{c:04d}-codex-on-claude.md"),
            ), "synthesis")
            write(d / "synthesis.md", f"# Cycle {c} — synthesis (principal: {R['principal']})\n\n{txt}")
            self.mark(key, f"cycle {c}: synthesis by {R['principal']}")
        synthesis = read(d / "synthesis.md")
        m = re.search(r"## Formalization target\s*(.*?)(\n## |\Z)", synthesis, re.S)
        target = m.group(1).strip() if m else synthesis[-4000:]

        # 7-8. formalization with Lean repair loop
        key = f"C{c}:formalize"
        if not self.done(key):
            lean_version = read(LEAN_DIR / "lean-toolchain").strip()
            listing = "\n".join(f"- lean/{p.relative_to(LEAN_DIR).as_posix()}"
                                for p in sorted((LEAN_DIR / "SimLab").rglob("*.lean")))
            repair, previous, ok, out, axioms = "", "", False, "", ""
            for attempt in range(self.cfg["budget"]["max_lean_repairs"] + 1):
                txt = self.ask(R["formalist"], P.FORMALIZE.format(
                    **ctx, lean_version=lean_version, target=target, library_listing=listing,
                    repair=repair), "formalize")
                src = extract_lean(txt)
                if not src:
                    out = "No ```lean block found in the answer."
                else:
                    ok, out, axioms = lean_gate(c, src)
                    previous = src
                write(d / f"formalize-attempt{attempt + 1}.md",
                      f"# Formalization attempt {attempt + 1} by {R['formalist']}\n\n{txt}\n\n"
                      f"## Lean gate: {'PASS' if ok else 'FAIL'}\n```\n{out[-3000:]}\n```")
                if ok:
                    break
                repair = P.REPAIR.format(errors=out[-5000:], previous=previous[:20000])
            result = {"lean_ok": ok, "axioms": axioms, "attempts": attempt + 1}
            if not ok:
                failed = LEAN_DIR / "SimLab" / "Cycles" / f"C{c:04d}.lean"
                if failed.exists():
                    drafts = LEAN_DIR / "drafts"
                    drafts.mkdir(exist_ok=True)
                    os.replace(failed, drafts / f"C{c:04d}-failed.lean")
            write(d / "formalize-result.json", json.dumps(result, indent=2))
            self.mark(key, f"cycle {c}: formalization by {R['formalist']} — Lean {'PASS' if ok else 'FAIL'}")
        fres = json.loads(read(d / "formalize-result.json", "{}") or "{}")
        lean_path = LEAN_DIR / "SimLab" / "Cycles" / f"C{c:04d}.lean"
        if not lean_path.exists():
            lean_path = LEAN_DIR / "drafts" / f"C{c:04d}-failed.lean"

        # audit by the AI that did NOT formalize
        key = f"C{c}:audit"
        if not self.done(key):
            txt = self.ask(R["auditor"], P.AUDIT.format(
                **ctx, formalist=R["formalist"],
                lean_status="PASS (compiled, no sorry, axioms audited)" if fres.get("lean_ok") else "FAIL",
                axioms=fres.get("axioms") or "(none)", target=target, lean=read(lean_path)[:30000]),
                "audit")
            write(d / "audit.md", f"# Cycle {c} — audit by {R['auditor']}\n\n{txt}")
            self.mark(key, f"cycle {c}: audit by {R['auditor']}")
        audit = read(d / "audit.md")
        verdict = "ACCEPT" if re.search(r"VERDICT:\s*ACCEPT", audit) else "REJECT"

        # 9. literature comparison (principal, with web access)
        key = f"C{c}:literature"
        if not self.done(key):
            txt = self.ask(R["principal"], P.LITERATURE.format(
                **ctx, synthesis=synthesis,
                verified="yes" if fres.get("lean_ok") and verdict == "ACCEPT" else "no",
                web_note="You have web search: use it to verify every reference you cite."),
                "literature", web=True)
            write(ROOT / "literature" / "cycles" / f"C{c:04d}.md", f"# Cycle {c} — literature (by {R['principal']})\n\n{txt}")
            self.mark(key, f"cycle {c}: literature review by {R['principal']}")

        # 10. state update and next directions
        key = f"C{c}:direction"
        if not self.done(key):
            txt = self.ask(R["principal"], P.DIRECTION.format(
                **ctx, synthesis=synthesis, audit=audit,
                literature=read(ROOT / "literature" / "cycles" / f"C{c:04d}.md"),
                verified="Lean PASS" if fres.get("lean_ok") else "Lean FAIL",
                audit_verdict=verdict), "direction")
            self.apply_direction(c, R, txt, fres, verdict)
            self.mark(key, f"cycle {c}: state update by {R['principal']}")

        self.finish_cycle(c, fres, verdict)

    def apply_direction(self, c: int, R: dict, txt: str, fres: dict, verdict: str) -> None:
        parts = re.split(r"^=== (RESEARCH_STATE\.md|NEXT_TASKS\.md|LOG) ===\s*$", txt, flags=re.M)
        sections = {parts[i]: parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}
        write(cdir(c) / "direction.md", txt)
        if "RESEARCH_STATE.md" in sections:
            write(ROOT / "RESEARCH_STATE.md", sections["RESEARCH_STATE.md"])
        if "NEXT_TASKS.md" in sections:
            write(ROOT / "NEXT_TASKS.md", sections["NEXT_TASKS.md"])
        entry = (f"\n## Cycle {c} — {now()}\n"
                 f"Roles: {R}. Lean: {'PASS' if fres.get('lean_ok') else 'FAIL'} "
                 f"({fres.get('attempts', 0)} attempt(s)); audit: {verdict}.\n\n"
                 + sections.get("LOG", "(no log section returned)") + "\n")
        with open(ROOT / "RESEARCH_LOG.md", "a", encoding="utf-8") as f:
            f.write(entry)

    def finish_cycle(self, c: int, fres: dict, verdict: str) -> None:
        synth = read(cdir(c) / "synthesis.md")
        prev = [read(cdir(i) / "synthesis.md") for i in range(1, c)]
        sim = max([jaccard(synth, p) for p in prev if p] or [0.0])
        m = re.search(r"## Direction\s*\n(.+)", read(cdir(c) / f"explore-{roles(c)['principal']}.md"))
        direction = (m.group(1).strip()[:80] if m else f"cycle {c}")
        success = bool(fres.get("lean_ok")) and verdict == "ACCEPT"
        if not success:
            self.st["directions"][direction] = self.st["directions"].get(direction, 0) + 1
        self.st["history"].append({"cycle": c, "lean_ok": fres.get("lean_ok"), "audit": verdict,
                                   "max_similarity": round(sim, 3), "finished": now()})
        br = git("rev-parse", "--abbrev-ref", "HEAD")
        self.st["last_branch"] = br
        self.st["cycle"] = c + 1
        save_state(self.st)
        write_report()
        git_commit(f"cycle {c}: finished (Lean {'PASS' if fres.get('lean_ok') else 'FAIL'}, audit {verdict})")
        if self.cfg["git"]["push"]:
            git("push", "-q", "-u", "origin", br, check=False)
            if self.cfg["git"]["open_pull_request"]:
                body = (f"Automated research cycle {c}.\n\n- Lean gate: {'PASS' if fres.get('lean_ok') else 'FAIL'}\n"
                        f"- Cross-AI audit: {verdict}\n- Synthesis similarity to earlier cycles: {sim:.0%}\n\n"
                        f"See `research/cycles/C{c:04d}/`. Merge only if CI (Lean gate) is green and the "
                        f"audit is ACCEPT.\n")
                subprocess.run(["gh", "pr", "create", "--base", "main", "--head", br,
                                "--title", f"Research cycle {c}", "--body", body],
                               cwd=ROOT, capture_output=True, text=True)
        log(f"=== cycle {c} finished · Lean {'PASS' if fres.get('lean_ok') else 'FAIL'} · audit {verdict} · sim {sim:.0%}")


# ----------------------------------------------------------------------------- reports

def write_report() -> None:
    st = load_state()
    lines = ["# Research summary (auto-generated)", "", f"Generated: {now()}", "",
             f"Next cycle: {st['cycle']} · roles: {roles(st['cycle'])}", "", "## Cycles", "",
             "| cycle | Lean | audit | similarity | finished |", "|---|---|---|---|---|"]
    for h in st.get("history", []):
        lines.append(f"| {h['cycle']} | {'PASS' if h.get('lean_ok') else 'FAIL'} | {h.get('audit')} | "
                     f"{h.get('max_similarity', 0):.0%} | {h.get('finished')} |")
    lines += ["", "## Model calls (last 24 h)", ""]
    cutoff = time.time() - 86400
    recent = [c for c in st.get("calls", []) if c["t"] >= cutoff]
    for a in AGENT_ORDER:
        rs = [c for c in recent if c["agent"] == a]
        lines.append(f"- {a}: {len(rs)} calls, {sum(c['seconds'] for c in rs) / 60:.0f} min, "
                     f"{sum(1 for c in rs if not c['ok'])} failed")
    lines += ["", "## Current research state", "", read(ROOT / "RESEARCH_STATE.md")]
    write(ROOT / "reports" / "SUMMARY.md", "\n".join(lines))


# ----------------------------------------------------------------------------- CLI

def cmd_run(args) -> int:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(LOCK_FILE, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
    except FileExistsError:
        print(f"Another run holds {LOCK_FILE}. If it crashed, delete that file.")
        return 2
    lab = Lab()
    lab.st["status"] = "running"
    save_state(lab.st)
    try:
        n = args.cycles or lab.cfg["budget"]["max_cycles_per_run"]
        for _ in range(n):
            lab.cycle()
        lab.st["status"] = "idle"
        return 0
    except Paused as e:
        lab.st["status"] = f"paused: {e}"
        log(f"PAUSED — {e}. Re-run `python orchestrator/lab.py run` to resume from the same phase.")
        return 3
    except Exception as e:  # noqa: BLE001
        lab.st["status"] = f"error: {e}"
        log(f"ERROR — {e}. State saved; fix and re-run to resume.")
        return 1
    finally:
        save_state(lab.st)
        try:
            git_commit(f"orchestrator: run ended ({lab.st['status'][:60]})")
        except Exception:  # noqa: BLE001
            pass
        LOCK_FILE.unlink(missing_ok=True)


def cmd_ping(args) -> int:
    lab = Lab()
    ok = True
    for a in AGENT_ORDER:
        try:
            out = lab.ask(a, P.PING, "ping")
            print(f"{a}: {out.strip()[:80]}")
            ok &= "PONG" in out
        except Exception as e:  # noqa: BLE001
            print(f"{a}: FAILED — {e}")
            ok = False
    return 0 if ok else 1


def cmd_status(args) -> int:
    st = load_state()
    cutoff = time.time() - 86400
    recent = [c for c in st["calls"] if c["t"] >= cutoff]
    print(json.dumps({"cycle": st["cycle"], "status": st.get("status"), "roles_next": roles(st["cycle"]),
                      "completed_phases_this_cycle": [k for k in st["completed"] if k.startswith(f"C{st['cycle']}:")],
                      "calls_24h": len(recent), "paused_flag": PAUSE_FILE.exists(),
                      "history": st["history"][-5:]}, indent=2))
    return 0


def cmd_selftest(args) -> int:
    assert roles(1)["principal"] == "codex" and roles(2)["principal"] == "claude"
    combos = {(roles(c)["principal"], roles(c)["formalist"]) for c in range(1, 5)}
    assert len(combos) == 4, combos
    for c in range(1, 9):
        r = roles(c)
        assert r["auditor"] != r["formalist"] and r["contradictor"] != r["principal"]
    assert jaccard("a b c d e f g", "a b c d e f g") == 1.0 and jaccard("a b c d e", "v w x y z") == 0.0
    assert extract_lean("x\n```lean\ntheorem t : True := trivial\n```\n") == "theorem t : True := trivial"
    txt = "=== RESEARCH_STATE.md ===\nS\n=== NEXT_TASKS.md ===\nT\n=== LOG ===\nL\n"
    parts = re.split(r"^=== (RESEARCH_STATE\.md|NEXT_TASKS\.md|LOG) ===\s*$", txt, flags=re.M)
    assert {parts[i]: parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)} == \
        {"RESEARCH_STATE.md": "S", "NEXT_TASKS.md": "T", "LOG": "L"}
    for name in ("EXPLORE", "CRITIQUE", "SYNTHESIS", "FORMALIZE", "AUDIT", "LITERATURE", "DIRECTION"):
        assert "{charter}" in getattr(P, name), name
    cfg = load_config()
    assert cfg["budget"]["max_calls_per_run"] > 0
    print("selftest OK")
    return 0


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--cycles", type=int, default=0)
    for name in ("ping", "status", "pause", "resume", "report", "selftest"):
        sub.add_parser(name)
    args = ap.parse_args()
    if args.cmd == "run":
        return cmd_run(args)
    if args.cmd == "ping":
        return cmd_ping(args)
    if args.cmd == "status":
        return cmd_status(args)
    if args.cmd == "pause":
        STATE_DIR.mkdir(parents=True, exist_ok=True)
        PAUSE_FILE.write_text(now())
        print("Pause flag set: the orchestrator stops before its next model call.")
        return 0
    if args.cmd == "resume":
        PAUSE_FILE.unlink(missing_ok=True)
        print("Pause flag cleared. Run `python orchestrator/lab.py run` to continue.")
        return 0
    if args.cmd == "report":
        write_report()
        print("reports/SUMMARY.md written")
        return 0
    if args.cmd == "selftest":
        return cmd_selftest(args)
    return 1


if __name__ == "__main__":
    sys.exit(main())
