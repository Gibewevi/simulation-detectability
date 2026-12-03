# Research log

Chronological record of discoveries **and failures**. Appended automatically by the orchestrator.

## Cycle 0 — 2026-12-02 (setup session, Claude)
- Environment: Lean 4.36.0 + Mathlib v4.36.0, Codex CLI 0.173.0 (gpt-6-astra), Claude Code 2.1.334 (claude-opus-5-5).
- Formal setting defined (Cantor-space streams, unbounded observers, host class `S`).
- Lean-verified: asymmetry theorem for countable, history-universal host classes; instantiated for
  Turing-computable streams (`SimLab.turing_asymmetry`). 47 theorems audited, 0 forbidden axioms.
- Gate self-test: a planted `sorry` and a planted `axiom` were both rejected by `scripts/check_lean.py`
  (forbidden-construct scan AND Lean-computed axiom audit), while `lake build` alone accepted them.
- Honest status: mathematically known (Baire / formal learning theory); value = framing + baseline.
- Failure noted: initial founders' conjecture is FALSE in the passive/unbounded-host regime.
