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

## Cycle 1 — 2026-12-03T03:21:09Z
Roles: {'principal': 'codex', 'contradictor': 'claude', 'formalist': 'claude', 'auditor': 'codex'}. Lean: PASS (1 attempt(s)); audit: ACCEPT.

- Cycle 1: Codex principal, Claude formalist, Codex auditor; CHSH–TV upper bound accepted on the first formalization attempt, with recorded `AXIOM-AUDIT checked=68 bad=0`.
- Lean verification includes the probability cap and zero-dependence attainment; positive-dependence sharpness and sequential/computational extensions remain paper candidates.
- Derived candidate exact expected-KL event tradeoffs, mean-rate bounds, and minimum-compatible-dependence characterization; actual hidden cost remains observationally unidentified.
- Corrected the budget distinction: fixed expected total cost permits polynomially decaying worst-case passing probability, while sufficiently small per-history cost permits exponential discrimination.
- Refuted pointwise PPT detection criteria, stochastic-program counting arguments, marginal-setting concentration, and blanket necessity of vanishing dependence.
- Abandoned the faithful-randomness/no-anticipation characterization; general verifier-leakage attacks, exact bounded-time planting claims, and advice-resistant oracle claims remain unsupported.
- Literature established prior TV sharpness, quantum KL optimality, and the single-round information/relative-entropy identity; no medium or likely-new originality claim survives.
- Preserved the ontology obstruction and P8; proposed P9–P13 remain physical assumptions. Next priorities: separate setting generators, independent sequential audits, and subsystem-based observability.

## Cycle 2 — 2026-12-04T00:48:14Z
Roles: {'principal': 'claude', 'contradictor': 'codex', 'formalist': 'codex', 'auditor': 'claude'}. Lean: PASS (1 attempt(s)); audit: ACCEPT.

- **Directions.** Claude explored oracle observers: which oracle degrees can certify Turing-simulability in the limit. Codex explored sequential CHSH with separate setting generators. Both cross-critiques deflated the main claims to KNOWN:
  - Ver(REC) = high degrees (BMSZ 2021 Lemma 3.28; Jockusch 1972 Lemma 2; Adleman–Blum 1991).
  - The product-setting cost is Hall–Branciard 2020 §III.
- **Lean: PASS on the first attempt.** Codex mechanized D1.2 (topological part) and C0.1 in `/lean/SimLab/Cycles/C0002.lean`, with `AXIOM-AUDIT checked=84 bad=0`. This is the first SimLab theorem in which the observer's computability is essential. Claude's audit: ACCEPT, with documentation defects (P4 missing from the modelling gap; P14 unregistered). No mathematical originality.
- **Paper candidates.**
  - A1–A8: detection levels L0 < L1 < L1⁺ < L2, set by the observer's oracle. A7 (almost no oracle supports a complete detector with null false acceptance) is provisionally LIKELY-NEW.
  - B1–B5: CHSH detectability is decided by the budget semantics (pathwise vs averaged), not by the generator architecture. With product generators, the pathwise threshold at the Tsirelson point is ≈0.0802 bits/round.
- **Refuted or withdrawn.**
  - C2.10 as an open problem (it is known).
  - The novelty of Lemma A.
  - "Exact detection fails for PA": 0′ is PA and high.
  - The "least sufficient degree": none exists.
  - Lean plan L3: its `hZ` hypothesis is unsatisfiable.
  - Attributing the separate-generator obstruction to architecture: it is an averaged-budget artifact.
  - Corrections: 16 hidden states suffice, not 24; the flow-program gap is repaired.
- **Failures.**
  - Third consecutive cycle whose main claims were already known. The searches done before committing missed Jockusch/BMSZ and Hall–Branciard §III.
  - The literature phase verified nothing new; web search hit the usage limit.
  - The direction phase failed twice on the 5-hour usage limit before this run.
- **Process gap.** `/research/THEOREMS.md` and `/research/HYPOTHESES.md` have not been reconciled since Cycle 1, and no orchestrator phase writes them. RESEARCH_STATE.md is authoritative until NEXT_TASKS item 1 is done.
- **Strategic shift.** Internal tests can only target simulability by a specified host class. Next:
  - repair the registry and the literature checks;
  - stochastic hosts (Proper);
  - the clock-tree Lean target (the P4 boundary and the sufficiency half of A2);
  - seeded hosts in Bell tests;
  - the host's causal structure (finite-speed influences), as the radically different direction.
