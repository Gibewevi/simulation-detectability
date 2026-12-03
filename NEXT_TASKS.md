# Next tasks (prioritized)

_The orchestrator's principal investigator rewrites this file at the end of every cycle._

1. [MATH][LEAN] **Resource-bounded hosts.** Define a host with a per-step resource bound and an
   observer that can *choose* inputs (interactive model). Goal: a theorem of the form "efficient
   classical hosts are detectable with error ≤ ε after poly(1/ε) interactions, under assumption A;
   hosts with quantum / unbounded resources are not". Identify the weakest assumption A.
   Literature to check: Brakerski–Christiano–Mahadev–Vazirani–Vidick (2018) proofs of quantumness;
   Mahadev (2018) classical verification of quantum computation; Aaronson–Arkhipov (2011).
2. [LEAN] Formalize C0.1 (no computable observer verifies Turing-simulability in the limit) with
   Mathlib's `Computable` / `Partrec.rfind`.
3. [MATH] Interactive version of the asymmetry theorem: observer actions `a_t`, host strategy
   `(a_1..a_t) ↦ o_t`. Does T0.6 survive when the host class is countable but must answer
   adaptively? (Conjecture: yes — the impossibility is about unbounded hosts, not passivity.)
4. [MATH] Bell / certified randomness: prove formally that every finite Bell experiment's statistics
   are reproducible by a deterministic *global* simulator that reads the settings, and quantify
   the measurement dependence (bits of correlation between settings and hidden state) required —
   compare Hall (2010). Can measurement dependence be *detected* internally?
5. [MATH] Probabilistic criterion: Bayesian observer with a prior over host programs plus a
   non-computable alternative. Prior-dependence theorem? Link to algorithmic randomness
   (Martin-Löf): a computable host cannot output an ML-random stream.
6. [MATH] Self-reference: a simulated observer is itself simulated; formalize "the host can
   predict every computable test the observer will run" (Kleene recursion theorem) and its limits.
7. [LIT] Verify the bibliography in `literature/BIBLIOGRAPHY.md` (several entries UNVERIFIED).
8. [EXP] Numerical experiment: compressibility profile of streams from simple hosts vs. physical
   QRNG data (requires a public QRNG dataset; no paid service).
9. [RADICAL] Drop the single-stream model: observers as subsystems of a host state space; the
   question becomes whether a subsystem can witness properties of the global dynamics
   (Breuer 1995, Wolpert 2008-style inference limits).
