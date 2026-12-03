#!/usr/bin/env python3
"""Mechanical gate for every Lean result in the repository (used locally, by the orchestrator, and in CI).

Checks
  1. Forbidden constructs in lean/SimLab/**/*.lean (comments and docstrings stripped first):
     sorry, admit, axiom declarations, unsafe, implemented_by, extern, native_decide,
     debug.skipKernelTC.
  2. `lake build` succeeds.
  3. Axiom audit: every theorem defined in a `SimLab.*` module depends only on
     propext, Classical.choice, Quot.sound (computed by Lean itself, see lean/AuditAxioms.lean),
     and no `axiom` is declared in a SimLab module.

Exit code 0 iff all checks pass.  Usage:  python scripts/check_lean.py [--skip-build]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEAN_DIR = ROOT / "lean"
LIB_DIR = LEAN_DIR / "SimLab"

FORBIDDEN = [
    (re.compile(r"\bsorry\b"), "sorry"),
    (re.compile(r"\badmit\b"), "admit"),
    (re.compile(r"^\s*(@\[[^\]]*\]\s*)?((private|protected|noncomputable|partial)\s+)*axiom\b", re.M), "axiom declaration"),
    (re.compile(r"\bunsafe\b"), "unsafe"),
    (re.compile(r"implemented_by"), "implemented_by"),
    (re.compile(r"@\[\s*extern"), "extern"),
    (re.compile(r"\bnative_decide\b"), "native_decide"),
    (re.compile(r"skipKernelTC"), "debug.skipKernelTC"),
]


def strip_comments(src: str) -> str:
    """Remove nested block comments /- ... -/ (incl. docstrings) and line comments -- ..."""
    out, i, depth, n = [], 0, 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            depth += 1
            i += 2
            continue
        if depth and src.startswith("-/", i):
            depth -= 1
            i += 2
            continue
        if depth:
            out.append("\n" if src[i] == "\n" else " ")
            i += 1
            continue
        if src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        out.append(src[i])
        i += 1
    return "".join(out)


def scan_forbidden(paths=None) -> list[str]:
    problems = []
    files = paths or sorted(LIB_DIR.rglob("*.lean")) + [LEAN_DIR / "SimLab.lean"]
    for f in files:
        code = strip_comments(Path(f).read_text(encoding="utf-8"))
        for rx, label in FORBIDDEN:
            for m in rx.finditer(code):
                line = code.count("\n", 0, m.start()) + 1
                problems.append(f"{Path(f).relative_to(ROOT)}:{line}: forbidden `{label}`")
    return problems


def _run(cmd, timeout=7200):
    p = subprocess.run(cmd, cwd=LEAN_DIR, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=timeout)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def lake_build() -> tuple[bool, str]:
    code, out = _run(["lake", "build"])
    return code == 0, out


def compile_file(rel_path: str) -> tuple[bool, str]:
    """Elaborate a single file against the built library (fast feedback loop)."""
    code, out = _run(["lake", "env", "lean", rel_path], timeout=3600)
    return code == 0 and ": error" not in out, out


def audit_axioms() -> tuple[bool, str]:
    code, out = _run(["lake", "env", "lean", "AuditAxioms.lean"])
    summary = re.search(r"AXIOM-AUDIT checked=(\d+) bad=(\d+)", out)
    if code != 0 or not summary:
        return False, "axiom audit did not run correctly:\n" + out[-4000:]
    checked, bad = int(summary.group(1)), int(summary.group(2))
    lines = [l for l in out.splitlines() if "AXIOM-AUDIT" in l]
    ok = bad == 0 and checked > 0
    return ok, "\n".join(lines)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-build", action="store_true", help="assume `lake build` already ran")
    args = ap.parse_args()

    ok = True
    problems = scan_forbidden()
    if problems:
        ok = False
        print("FORBIDDEN CONSTRUCTS:\n  " + "\n  ".join(problems))
    else:
        print("forbidden-construct scan: OK")

    if not args.skip_build:
        built, out = lake_build()
        print("lake build:", "OK" if built else "FAILED")
        if not built:
            print(out[-6000:])
            return 1

    aok, report = audit_axioms()
    print(report)
    print("axiom audit:", "OK" if aok else "FAILED")
    ok = ok and aok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
