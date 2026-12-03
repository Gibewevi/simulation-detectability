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
