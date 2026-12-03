# Internal Detectability of Simulation: Limits and Conditions (working draft)

## Abstract (provisional)
We formalise the question whether an observer inside a universe can detect that the universe is
produced by a simulator from a given host class. For every host class with countably many
programs and unbounded resources — including Turing machines — we prove, and verify in Lean 4,
an asymmetry theorem: no finite observation certifies either hypothesis, "fundamental" is never
verifiable in the limit, and "simulated" is verifiable in the limit only by non-computable
observers. Detectability therefore requires breaking passivity, unbounded host resources, or
worst-case success criteria; we study these regimes. [To be completed by research cycles.]

## 1. Introduction
## 2. Formal setting  (→ lean/SimLab/Basic.lean)
## 3. The asymmetry theorem  (→ Detectability.lean, LimitVerifier.lean, Computable.lean)
## 4. Computable observers  (C0.1)
## 5. Beyond the passive unbounded regime  (cycles ≥ 1)
## 6. Physical interpretation and modelling gap  (→ research/HYPOTHESES.md)
## 7. Related work  (→ literature/)
