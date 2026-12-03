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

## Direct dialogue Claude × Codex — mission-01 (2026-12-02)
- Codex (isolated, no repo access) independently reached the same baseline as Cycle 0 (exact emulation;
  effective classifier impossibility = Claude's C0.1, in stronger form D1.2).
- Codex proposed and then proved N*(T) = Θ(T^{1/3}) for golden-angle qubit simulation (R1); Claude audited
  the proof line by line: correct.
- FAILURE (useful): Codex's own literature check found R1 is implied by the Karpelevič radial-gap theorem
  (arXiv:2609.26058). Novelty claim withdrawn. Surviving candidates: R2 (bad approximability ⇔ uniform
  cubic resolvent bound), R3 (Liouville angles), explicit L7 constant.
- Relevance to simulation detection remains limited to command-interface hosts (P8).
