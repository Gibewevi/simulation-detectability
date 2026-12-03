# Cycle 0 — Foundations: what an internal observer can and cannot learn from its data stream

Author: Claude (setup session, 2026-12-02). Lean: `lean/SimLab/{Basic,Detectability,LimitVerifier,Computable}.lean`.
This document is a *proposal*, open to refutation by the next cycles (see `counterexamples/`).

## 1. Reformulation

"Is our universe a simulation?" is not yet a mathematical question. We split it into:

* **Data.** Everything an internal observer ever learns is a stream `x ∈ {0,1}^ℕ` (any countable
  alphabet reduces to this by a computable bijection).
* **Hypotheses.** A *host class* `S ⊆ {0,1}^ℕ`: the streams some admissible simulator can produce.
  "Simulated" means `x ∈ S`; "fundamental (relative to the host class)" means `x ∉ S`.
  Important: fundamentality is **relative to a host class**. There is no host-independent notion.
* **Success criteria** (Kelly 1996), from strongest to weakest:
  certification by a finite history; decision in the limit; verification in the limit.
* **Observers.** Arbitrary maps from histories to verdicts. Impossibility for this class implies
  impossibility for all physically realisable observers.

## 2. Results (all Lean-verified)

Assume (H-count) `S` is countable and (H-univ) every finite history is extended by some element
of `S`. Both hold for Turing machines (`SimLab.simulable_countable`, `SimLab.simulable_reproduces`)
and for *any* host class with countably many programs: oracle machines with a fixed oracle,
any countable family of hypercomputers, finite-precision physics engines, etc.

1. **No finite certificate either way** (T0.3, T0.4). The first because a cylinder is
   uncountable, the second because hosts reproduce all histories.
2. **One-sided limit impossibility** (T0.6). No observer, however powerful, can verify in the
   limit that its world is *fundamental*. Proof: a verifier for `Sᶜ` makes `S` a `Gδ`; `S` is
   countable hence `Sᶜ` is `Gδ`; both are dense; by the Baire category theorem in Cantor space
   `S ∩ Sᶜ` would be dense, but it is empty.
3. **No limit decision** (T0.7), a corollary.
4. **Asymmetry** (T0.8). "Simulated" *is* verifiable in the limit by a (non-computable)
   mind-change observer that conjectures the first enumerated host stream compatible with the
   data and says `true` when its conjecture did not change.

Slogan: *an idealised observer could eventually become (correctly, stably) convinced that it is
simulated if it is; it can never become stably convinced that it is not.*

## 3. Why this is a baseline, not a discovery

* The topology is classical (Baire; Σ⁰₂/Π⁰₂ characterisation of limit verifiability/refutability
  in Kelly 1996, Ch. 4; limiting recursion: Gold 1965, Putnam 1965).
* The abstract statement does not use any physics. It says: **passive observation of a single
  data stream can never establish fundamentality**. Any positive result must break a hypothesis:

| Hypothesis | How to break it | Candidate direction |
|---|---|---|
| H-pass (passive stream) | observer *chooses* experiments; host must answer adaptively | interactive proofs, proofs of quantumness (BCMVV 2018), Bell tests with free choice |
| H-count (countable hosts) | uncountable host families (analog/real-number hosts) | requires a physical argument; likely makes S everything |
| H-univ (unbounded host) | host has bounded computational resources per simulated time | complexity-theoretic detectability; cryptographic assumptions (LWE) |
| H-cert (worst case) | probabilistic success under a prior / measure | Bayesian merging (Blackwell–Dubins), algorithmic randomness |

## 4. A sharper result for computable observers (PROVED on paper, Lean pending)

**Claim C0.1.** No *computable* observer verifies Turing-simulability in the limit.

*Proof.* Let `f` be computable and suppose it verifies `S = {computable streams}` in the limit.
Build `x` by stages: `σ₀ = []`; given `σₖ`, search (computably, by enumerating finite strings) for
a proper extension `τ ⊋ σₖ` with `f(τ) = false`, and set `σₖ₊₁ = τ`.
The search always succeeds: otherwise every proper extension of `σₖ` gets `true`, so every stream
in the cylinder `[σₖ]` makes `f` eventually-true, hence lies in `S` — impossible, since `S` is
countable and `[σₖ]` is not (T0.2). Thus `x = ⋃ σₖ` is total and computable, so `x ∈ S`, while
`f(x|n) = false` for infinitely many `n`, so `f` does not verify `S` at `x`. ∎

Consequence: for *computable* observers, Turing-simulation is **neither verifiable nor refutable
in the limit**; the asymmetry of §2 exists only for non-computable observers (our construction
uses an enumeration of the total programs, which is computable from `0''`; the least sufficient
Turing degree is open problem 2). This is the first point where the observer's own computational
power matters — an instance of the self-reference theme: a computable observer living in a
computable world is itself something the host can diagonalise against.

## 5. Open problems generated

1. Formalize C0.1 in Lean (Mathlib `Computable`, `Partrec.rfind`).
2. Characterise exactly the observers (by Turing degree) that verify `S` in the limit.
3. Break H-univ: define resource-bounded hosts (time `T(n)` per simulated step) and find a
   *finite-time*, *high-confidence* detection theorem conditional on a hardness assumption.
4. Break H-pass: model the observer as a verifier interacting with the host as prover; relate
   "fundamental quantum universe" to the impossibility of efficient classical provers.
5. Break H-cert: measure-theoretic version. Under Lebesgue measure `S` is null; what does a
   Bayesian observer with a prior over host programs conclude, and how prior-dependent is it?
