# Research state

_Last updated: 2026-12-02 (Cycle 0, setup session). The orchestrator replaces this file at the end of every cycle._

## Question
Can an observer inside a universe determine whether it is simulated or fundamental, and under which
exact formal conditions? (Reformulated in `research/PROBLEM.md` and `research/cycle0-foundations.md`.)

## Proved (Lean-verified, see `research/THEOREMS.md`)
- Formal setting: streams in Cantor space, unbounded observers, host class `S`.
- **Asymmetry theorem** for any countable host class that reproduces all finite histories
  (incl. Turing machines, `SimLab.turing_asymmetry`):
  no finite certificate either way; "fundamental" is never verifiable in the limit;
  the question is not decidable in the limit; "simulated" is verifiable in the limit by a
  non-computable observer.

## Proved on paper, not yet in Lean
- C0.1: no *computable* observer verifies Turing-simulability in the limit (diagonalisation).

## Main strategic insight
Passive, worst-case, resource-unbounded detection is impossible: this is a theorem, not an
opinion. Every interesting positive result must break one of H-pass, H-count, H-univ, H-cert
(table in `research/cycle0-foundations.md` §3). The most promising: **resource-bounded hosts +
interactive (quantum) experiments**, where cryptographic proofs of quantumness might give
finite-time, high-confidence detection of *efficient classical* simulations — while hosts with
quantum or unbounded resources stay undetectable.

## Originality status
Cycle 0 results are known mathematics in a new framing (originality LOW). No claim of novelty yet.

## Physical hypotheses in force
P1–P5 (`research/HYPOTHESES.md`).
