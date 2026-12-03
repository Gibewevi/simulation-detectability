# Registry of results

Status legend
- **PROVED (Lean)** — compiled by `lake build`, passes `scripts/check_lean.py` (no `sorry`, no
  custom axiom; only `propext`, `Classical.choice`, `Quot.sound`). Proved *about the formal model*.
- **PROVED (paper)** — rigorous informal proof, not yet mechanized.
- **CONJECTURE** — believed, unproved.
- **REFUTED** — shown false (keep the counterexample!).

Physical hypotheses are NOT listed here; see `HYPOTHESES.md`.

## Cycle 0 — foundations (Claude, setup session, 2026-12-02)

Setting (`lean/SimLab/Basic.lean`): observation streams `Obs = ℕ → Bool` (Cantor space),
histories `hist x n`, observers = arbitrary maps `List Bool → Bool` (no computability bound).
`S : Set Obs` = streams producible by the admissible simulators ("simulated"); `Sᶜ` = "fundamental".

| # | Statement | Lean name | Status |
|---|---|---|---|
| T0.1 | `ℕ → Bool` is uncountable (Cantor diagonal) | `SimLab.not_countable_obs` | PROVED (Lean) |
| T0.2 | No countable `S` contains a whole cylinder | `SimLab.not_subset_of_countable` | PROVED (Lean) |
| T0.3 | If `S` is countable, no finite history certifies "simulated" | `SimLab.no_certificate_simulated` | PROVED (Lean) |
| T0.4 | If `S` reproduces every finite history, no finite history certifies "fundamental" | `SimLab.no_certificate_fundamental` | PROVED (Lean) |
| T0.5 | Any set verifiable-in-the-limit for its complement is `Gδ` | `SimLab.isGδ_of_verifiesInLimit_compl` | PROVED (Lean) |
| T0.6 | **No observer of any power verifies "fundamental" in the limit** (S countable + reproduces histories; Baire category) | `SimLab.not_verifiesInLimit_compl` | PROVED (Lean) |
| T0.7 | No observer decides "simulated?" in the limit | `SimLab.not_decidesInLimit` | PROVED (Lean) |
| T0.8 | Every countable `S` is verifiable in the limit (mind-change observer, non-computable) | `SimLab.exists_verifiesInLimit_of_countable` | PROVED (Lean) |
| T0.9 | Abstract asymmetry theorem (T0.3+T0.4+T0.6+T0.7+T0.8) | `SimLab.asymmetry` | PROVED (Lean) |
| T0.10 | Turing-computable streams are countable and reproduce all histories | `SimLab.simulable_countable`, `SimLab.simulable_reproduces` | PROVED (Lean) |
| T0.11 | **Asymmetry for Turing-computable simulations** | `SimLab.turing_asymmetry` | PROVED (Lean) |
| C0.1 | No *computable* observer verifies Turing-simulability in the limit (diagonal construction, see `research/cycle0-foundations.md` §4) | — | PROVED (paper), Lean pending |

### Honest assessment of Cycle 0
- The mathematics is standard descriptive set theory / formal learning theory (Kelly 1996;
  Gold 1965; Putnam 1965). Originality of T0.6–T0.11 **as mathematics is LOW**; the
  contribution is the precise framing for the simulation question and the mechanized proofs.
- What the results *do* establish: any non-trivial detectability theorem must break at least one
  hypothesis: (H-pass) passive single-stream observation, (H-count) countably many host programs,
  (H-univ) unbounded host resources (every finite history reproducible), (H-cert) success = truth
  in *every* world (no probability, no resource bounds). See `NEXT_TASKS.md`.

## Dialogue results (Claude × Codex direct channel, 2026-12-02)

| # | Statement | Source | Status |
|---|---|---|---|
| D1.1 | Exact operational emulation: computable kernels + fresh randomness + unbounded host ⇒ identical transcript laws for every adaptive policy | Codex | PROVED (paper), baseline (originality LOW) |
| D1.2 | A total computable observer that eventually accepts every computable stream eventually accepts every stream of a dense open set (⇒ C0.1 and the λ-a.s. version) | Codex, strengthening Claude's C0.1 | PROVED (paper), cross-audited; Lean target |
| D1.3 | For every η>0 a computable observer eventually accepts all computable streams and rejects with λ-probability ≥ 1−η | Codex | PROVED (paper) |
| R1 | **Classical memory for a golden-angle qubit rotation: N*(T) = Θ(T^{1/3})** (command-interface simulators) | Codex (proof), Claude (audit) | PROVED (paper), cross-audited. **Novelty REFUTED (by Codex, 2026-12-02):** the N^-3 radial gap of the Karpelevič region (arXiv:2609.26058, Cor. 8.2) implies R1 via an elementary spectral↔resolvent reduction — `research/results/R1-qubit-rotation-memory.md` |
| R1.L7 | ‖(e^{iθ}I − P)^{-1}‖_∞ ≤ 24N³ for every N×N stochastic P, θ = 2π(√5−1)/2 (elementary invariant-polygon proof, explicit constant) | Codex | PROVED (paper); order known (Karpelevič), formulation+constant priority UNVERIFIED; Lean target (plan in dialogue 06) |
| R2 | Uniform resolvent bound ‖(zI−P)^{-1}‖ ≤ C_α N³ for all N, P ⇔ α badly approximable; for bounded partial quotients ≤ A the constant is 12(A+1) | Codex | PROVED (paper), audited by Claude (necessity via grid eigenvalue rz, 1−r ≤ 2π²e/q); novelty UNVERIFIED |
| R3 | For irrational α with unbounded partial quotients N*(T)/T^{1/3} → 0 along a subsequence; for Liouville α, liminf log N*(T)/log T = 0, while N*(T) → ∞ for every irrational α | Codex | PROVED (paper), partially audited; novelty UNVERIFIED |
