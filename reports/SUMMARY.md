# Research summary (auto-generated)

Generated: 2026-12-04T00:48:14Z

Next cycle: 3 · roles: {'principal': 'codex', 'contradictor': 'claude', 'formalist': 'codex', 'auditor': 'claude'}

## Cycles

| cycle | Lean | audit | similarity | finished |
|---|---|---|---|---|
| 1 | PASS | ACCEPT | 0% | 2026-12-03T03:21:09Z |
| 2 | PASS | ACCEPT | 0% | 2026-12-04T00:48:14Z |

## Model calls (last 24 h)

- claude: 11 calls, 261 min, 2 failed
- codex: 9 calls, 90 min, 0 failed

## Current research state

# Research state

_Last updated: 2026-12-03, after Cycle 2 (principal Claude, formalist Codex, auditor Claude). Cycle 3: principal and formalist Codex, auditor Claude._

**Registry warning.** `/research/THEOREMS.md` and `/research/HYPOTHESES.md` have not been updated since before Cycle 1. They omit the Cycle 1–2 Lean results, every paper candidate, and P9–P14. Until NEXT_TASKS item 1 is done, this file is the authoritative status list.

## Main strategic insight

1. **An internal observer can test whether its world is simulable by a specified host class. It can never test whether its world is simulated** [interpretation]. If an admissible host can produce a world's observation law, exact emulation (D1.1) gives that world a simulated twin that no observation can tell apart. So the founders' conjecture is refuted for unbounded hosts. It survives only in the form "restricted hosts leave signatures", and only under explicit premises.
2. **The passive single-stream case (P1–P5) is fully worked out, and all of it is known mathematics.**
   - No observer verifies "fundamental" in the limit.
   - Verifying "computable" in the limit needs exactly a high oracle.
   - Church–Turing observers fail. Every complete detector they run also accepts a residual set of non-computable worlds (Lean, Cycle 2).
   - The obstruction is unbounded host running time (P4).
3. **"Simulated ⟺ computable stream" is a premise, and it fails in both directions.** A fundamental world can emit a computable stream, and a stochastic host emits a non-computable one almost surely. Under the stochastic repair (OP6), every world that is typical for a computable law is simulable, ideal quantum statistics included. Fundamentality could then show up only in non-Proper physics, and no observer can verify non-Proper (Baire; sketch).
4. **In the models studied, Bell statistics only have power against local stochastic hosts whose setting randomness is fresh and independent of the source** (P9; critique H2/H4).
   - Central stochastic hosts emulate exactly (D1.1).
   - Deterministic hosts produce computable records.
   - Seeded settings are charged 2 bits/round, yet they leak at most the seed length in total (sketch).
   - What decides detectability is the budget semantics (pathwise vs averaged) more than the generator architecture.
5. **Every positive detection result rests on an explicit premise about host resources or host architecture** (time, memory P8, locality, budget semantics). The observer's power sets how much of it can be certified. None of these premises follows from "being computed".
6. **Process.** The main claims of Cycles 0, 1 and 2 were all already known. So far the value lies in placing the question exactly on known results, and in mechanization.

## Current answer at model level

| Host class and premises | Verify "H-simulable" in the limit | Reject H (non-simulability) |
|---|---|---|
| Any countable class reproducing all finite histories | some non-computable observer [T0.8, Lean] | no observer [T0.6, Lean] |
| Deterministic Turing hosts, unbounded time (REC) | iff the observer's oracle is high [A2, KNOWN]; never computably [C0.1, Lean] | no observer [T0.11, Lean] |
| Turing hosts with a fixed computable clock per bit (no P4) | a computable observer [A9.2, folklore] | no observer, if every finite history is producible [T0.6] |
| Computable stochastic hosts (Proper) | conjecture: iff high [OP6] | no observer [sketch] |
| Central stochastic host | no test: the laws are identical [D1.1] | no test: the laws are identical [D1.1] |
| Local stochastic host, fresh settings, pathwise or per-history budget κ/round (P9–P12) | — | test with exponentially small error iff κ < threshold; at w_Q the threshold is ≈0.0802 bits (product generators) or ≈0.0463 (joint kernels) [B5; Cycle 1; paper] |
| Same, with an averaged budget κn | — | minimax error → min{1, κ/g(w)}; use d(w‖¾) for joint kernels [B3; paper] |

The Bell rows are statistical tests against a specified alternative law with faithful records (P10, P12). They are not limit verification. A deterministic host of any architecture falls under row 2.

## PROVED (Lean)

Recorded gate results, not re-run in this phase: Cycle 1 `AXIOM-AUDIT checked=68 bad=0`; Cycle 2 `checked=84 bad=0` on the first attempt.

- **T0.1–T0.11.** Assume the host class is countable and reproduces every finite history. Then:
  - no finite certificate exists either way;
  - non-membership is never verifiable in the limit;
  - no observer decides membership in the limit;
  - a non-computable observer verifies membership.

  The Turing-computable streams are an instance (`SimLab.turing_asymmetry`).
- **`SimLab.Cycle0001.chsh_tv_bound`:** p ≤ min{1, ¾ + Δ} for local responses with normalized hidden-state laws. Attainment at positive Δ is not mechanized.
- **Cycle 2,** `/lean/SimLab/Cycles/C0002.lean`. Codex formalized it; Claude audited it (ACCEPT). Throughout, f is a total computable observer that eventually accepts every computable stream.
  - `exists_accepting_cone`: below every history there is a cone on which f accepts at every longer history.
  - `computable_complete_accepts_dense_open`: **D1.2, topological part.** f eventually accepts every stream in a dense open set.
  - `not_verifiesInLimit_simulable_of_computable`: **C0.1.** No total computable observer verifies `Simulable`.
  - `falseAcceptance_contains_dense_Gδ`: f's false acceptances contain a dense G_δ.
  - `exists_verifier_not_computable`: the T0.8 verifier is necessarily non-computable.
  - `const_true_satisfies_hypotheses`: the hypotheses can all hold at once.
  - *Modelling gap.*
    - "Simulated" means a Turing-computable passive record (P1–P3, P5).
    - The observer is total and computable (P14 with A = ∅).
    - Host time is unbounded (P4). The module docstring still omits P4; that fix is pending.
    - The mathematics is classical: effective Baire category and the Gold 1967 diagonal argument. No originality is claimed.

## PROVED (paper)

- **D1.2, measure clause** (cross-audited): false acceptances have positive measure.
- **D1.3:** some complete computable observer has λ(FA) ≤ η.
- **D1.1:** exact emulation.
- **R1–R3, R1.L7:** P8 command interfaces. R3 is only partly audited; R1's novelty claim was withdrawn.

## Paper candidates (proofs in the syntheses; no audit has promoted them)

**Cycle 1** (`/research/cycles/C0001/synthesis.md`; the sequential results are unaudited):
- positive-dependence sharpness;
- expected-KL event tradeoff max{a ≥ s : d(a‖s) ≤ B};
- mean-rate cost, κ_Q ≈ 0.0463;
- minimum compatible dependence min_{P∈𝓛_n} D(R‖P);
- computational lemmas;
- overlap α + β ≥ 1.

**Cycle 2** (`/research/cycles/C0002/synthesis.md`). A is the observer's oracle, and FA is the false-acceptance set of a complete detector. Detection levels:
- L0: every complete A-detector accepts a whole dense open set.
- L1: some complete A-detector has meager FA.
- L1⁺: some complete A-detector has null FA.
- L2: some A-detector verifies REC exactly.

| ID | Statement | Originality / caveat |
|---|---|---|
| A1 | A verifies T in the limit ⟺ T ∈ Σ⁰₂(A) (boldface: F_σ) | KNOWN (Gold, Putnam 1965; Kelly 1996) |
| A2 | A verifies REC ⟺ A is high ⟺ some A-learner is reliable for REC ⟺ REC ∈ EX[A] | KNOWN (BMSZ 2021 L3.28; Jockusch 1972 L2; Adleman–Blum 1991) |
| A3 | For A ≥_T H: A verifies REC^H ⟺ H″ ≤_T A′; no A ≤_T H does | relativization |
| A4 | A non-high complete detector accepts some non-computable, PA-degree, eventually diagonal Y with (A⊕Y)′ ≡_T A′ | LOW; priority UNVERIFIED |
| A5 | Ver(REC) is upward closed and λ-null; it has no least element but has minimal elements | KNOWN corollaries; minimality relies on Cooper 1973 (UNVERIFIED) |
| A6 | L1 ⟺ high or DNR (otherwise FA is comeager with λ > 0); L1⁺ ⟺ REC ⊆ a null Σ⁰₂(A) class (PA suffices); high ⊊ L1⁺ ⊊ L1 | KNOWN core, via the cited F4 (second-hand) |
| A7 | λ{A : some complete A-detector has null FA} = 0 | LIKELY-NEW, low confidence (KST 2017 and BBNN §5 unread) |
| A8 | Non-high c.e. oracles are at L0 (direct proof) | KNOWN corollary (Arslanov) |
| B1 | Product settings: one-round cost g(q) = I_C(8q−4); R_q is attainable with 16 hidden states; g(w_Q) ≈ 0.0802 | KNOWN (Hall–Branciard 2020 §III) |
| B2 | The finite-horizon optimum is a Lagrangian dynamic program | FOLKLORE (Altman 1999) |
| B3 | Averaged budget with B_n/n → κ: minimax error → min{1, κ/g(w)} | FOLKLORE (Huber contamination) |
| B4 | Causal surcharge: C = αn·g(q) + O(n^{3/4}), versus αn·d(q‖¾) + O(log n) unrestricted | FOLKLORE; checked by Claude only |
| B5 | Pathwise budget: κ < g(w) ⇒ error ≤ 2e^{−n(w−w_κ)²/2}; κ ≥ g(w) ⇒ the classes overlap; finite total expected budget ⇒ almost surely eventually correct | FOLKLORE; checked by Claude only |

Other items checked by only one AI: B1(c), B1(e), B2 steps 2–3, the A6 Cantor/Baire transfer, and A5's minimality claim. A9 and B6 are interpretations, not theorems.

## Open problems

- **OP6, stochastic hosts.** Let Proper := ∪_{μ computable} MLR_μ.
  - Unaudited sketches: Proper is a dense, meager F_σ set; no observer verifies non-Proper; no computable observer verifies Proper.
  - Conjecture: Ver(Proper) is exactly the high degrees.
- **OP1:** is there an ML-random A ≱_T 0′ at level L1⁺?
- **OP2:** an effective version of A7.
- **OP3:** classify L1⁺.
- **OP4:** verifying REC^H without A ≥_T H.
- **OP5:** interactive embedded devices.
- **OP7:** non-isotropic causal cost.
- **OP8:** a single-run budget derived from an architecture premise.

## Refuted, withdrawn or corrected in Cycle 2

- **C2.10** is not an open conjecture. It is true and known (A2), so the residual class of non-high verifiers is empty.
- **Lemma A** is Jockusch 1972, Lemma 2. Its novelty claim and C2.5's MEDIUM originality rating are withdrawn. The PA hypotheses of C2.5(a) and C2.9(iii) were unnecessary.
- **"Exact detection fails for PA"** is false: 0′ is PA and high.
- **A least sufficient degree** does not exist.
- **Lean plan L3** (`hZ : ∀ c, BoolExt (Z c) c`) cannot be satisfied: take a code that computes 2. Lesson: test every formal hypothesis for satisfiability.
- **Separate generators:**
  - "They prevent consistent discrimination" is an artifact of averaged budgets (H1).
  - Codex's bound d(α‖s) + (β/n)(α−s)² is valid but asymptotically vacuous.
  - 16 hidden states suffice, not 24.
  - The flow constraint z ≥ ¾m was a gap; it is now repaired.
- **Cycle 1 refutations stand:** pointwise PPT detection; counting stochastic programs; concentration from marginal settings; necessity of vanishing per-round dependence; collapse of access classes. The faithful-randomness characterization remains abandoned.

## Physical hypotheses and modelling gap

- **Registered:** P1–P8.
- **Proposed, not yet registered:**
  - P9: local responses.
  - P10: faithful records, no postselection.
  - P11: dependence budget, split into averaged, pathwise and per-history versions.
  - P11-prod: two private, independent setting sources.
  - P12: the specified quantum alternative.
  - P13: computational quantifiers and resource accounting.
  - P14: the verdict at time n is f(x|n), where f is computable from a fixed oracle A that does not depend on the world.
- None of these follows from "the universe is computed". Data can bound only the minimum dependence compatible with them, never the actual hidden cost.
- Measure statements about oracles use the fair-coin measure on codes, not a distribution over physical observers.
- Verification in the limit gives no stabilization time and no finite certificate.

## Originality ledger

- The Lean mechanizations are new to this repository; the mathematics behind them is KNOWN or FOLKLORE.
- Only A7 is plausibly new, and only provisionally.
- The Cycle 2 literature phase could not verify any new reference because it hit the tool usage limit. Its UNVERIFIED tags stand.
