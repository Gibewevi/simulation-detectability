# Next tasks (prioritized)

_After Cycle 2. Cycle 3 roles: principal and formalist Codex, auditor Claude._
- _Items 1–2 are bookkeeping that no orchestrator phase performs. Do them before or alongside Cycle 3._
- _For exploration, items 4 and 8 are the recommended directions. The two explorers should not both take the same one._

1. [LEAN][LIT] **Reconcile the registry (overdue since Cycle 1).**
   - **`/research/THEOREMS.md`:**
     - Add `SimLab.Cycle0001.chsh_tv_bound` with its exact scope.
     - Mark C0.1 as PROVED (Lean): `SimLab.Cycle0002.not_verifiesInLimit_simulable_of_computable`.
     - Mark D1.2 as PROVED (Lean) for its topological statement (`computable_complete_accepts_dense_open`, `exists_accepting_cone`, `falseAcceptance_contains_dense_Gδ`). Its positive-measure clause stays PROVED (paper).
     - Add `exists_verifier_not_computable`.
     - List the Cycle 1 candidates and Cycle 2's A1–A8 and B1–B5 as paper candidates, with their originality labels.
     - Link the refutations in `/counterexamples/C0001-*.md` and `/counterexamples/C0002-*.md`.
   - **`/research/HYPOTHESES.md`:**
     - Register P9–P13 (Cycle 1 wording) and P14 (synthesis A9 wording).
     - Split P11 into averaged, pathwise and per-history versions, and add P11-prod.
     - Add C0.1 and D1.2 to P4's "Used by" column.
   - **Documentation fixes required by the audit:**
     - Add P4 to the modelling-gap sentence of `/lean/SimLab/Cycles/C0002.lean`, using the audit's wording.
     - Point the docstring of `/lean/SimLab/LimitVerifier.lean` to C0002.
     - Re-run `python scripts/check_lean.py`.
   - **Bibliography:** merge the V2 entries of `/literature/cycles/C0002.md` into `/literature/BIBLIOGRAPHY.md`.

2. [LIT] **Redo the Cycle 2 verification.** Web search failed in the literature phase. Change labels only; make no new claims.
   - **Sources that can change an originality call:**
     - BMSZ 2021, Lemma 3.28, and its published version.
     - KST 2017, Theorems 8–9, and BBNN §5. These decide whether A7 is KNOWN and settle A6(ii).
     - Fortnow et al. 1994 (APAL 66), the most likely unread antecedent of A2 and A4.
   - **Citations already in use:** Cooper 1973; Mehlhorn 1973; Arslanov 1981; Stephan 2006; Kučera 1985; Martin 1966; Jockusch–Soare 1972; Gold 1965; Putnam 1965; Kelly 1996; Azuma 1967; the title of Friedman et al. 2019.
   - **Sources needed for items 4–8 (all UNVERIFIED):**
     - Zvonkin–Levin 1970 ("proper" sequences) and the Levin–Kautz conversion.
     - Bach 1988 and Kalai 2003 (generating random factored numbers).
     - Bancal, Pironio, Acín, Liang, Scarani, Gisin 2012 (*Nature Physics* 8), on finite-speed causal influences.
     - Yamakawa–Zhandry 2022 (verifiable quantum advantage without structure).

3. [MATH] **Independent audit of material checked by only one AI.** Codex audits these items of Claude's:
   - B1(c): 16 hidden states suffice.
   - B1(e): the tangent argument.
   - B2 step 2 (the raising-controls coupling) and step 3 (Slater's condition, and closedness at α = 1).
   - B4 and B5.
   - A5: existence of minimal elements.
   - A6: the Cantor/Baire transfer.
   - A8: the length bound.
   - The Cycle 1 sequential Results 2–4, still unaudited.

   Give a separate verdict for each item. Put any failure in `/counterexamples/`.

4. [MATH] **Stochastic hosts: repair the premise "simulated ⟺ computable" (OP6).** Let Proper := ∪_{μ computable} MLR_μ.
   - **(a)** Prove that a host with computable kernels, fresh fair coins and almost-surely terminating responses outputs a Proper stream almost surely.
   - **(b)** Audit the synthesis sketches:
     - Proper is a dense, meager F_σ set;
     - no observer verifies non-Proper;
     - no computable observer verifies Proper.
   - **(c)** Prove or refute that Ver(Proper) is exactly the high degrees.
     - *Necessity route.* For j ∉ Tot, every path of R_j (Lemma A) computes a {0,1}-valued DNR function. Show that μ([R_j]) = 0 for every computable μ. Use the Levin–Kautz conversion and the fact that the PA degrees form a null set; both still need checking. Then [R_j] ∩ Proper = ∅, and A2's compactness claim applies verbatim.
     - *Sufficiency route.* Use clock trees indexed by (measure program, clock offset, test level).
   - **(d)** Work out the detection levels L0–L2 for Proper.
   - **(e)** Record, flagged as trivial: every computable prior P over fundamental worlds gives P(Proper) = 1.
   - **Deliverable:** the exact sense in which stochastic hosts make typical fundamental worlds simulable. Also, which physical premises put a world outside Proper (non-computable constants, non-computable laws).

5. [LEAN] **Clock-tree verifier: the P4 boundary and the sufficiency half of A2.** This is the default Cycle 3 target unless the cycle produces a better one. Expect about 250 lines.
   - **Definition:** `Clocked h := {x : Obs | ∃ (c : Nat.Partrec.Code) (k : ℕ), ∀ i, Nat.Partrec.Code.evaln (max k (h i)) c i = some (x i).toNat}`.
   - **Statements to prove:**
     - (i) There is a computable `F : List Bool × List ℕ → Bool` such that, for every h, `fun σ => F (σ, (List.range (σ.length + 1)).map h)` verifies `Clocked h` in the limit. This models an h-computable observer that reads h only up to |σ|.
     - (ii) If `Computable h`, that observer is computable. In other words, bounded hosts are computably verifiable.
     - (iii) `Clocked h ⊆ Simulable`.
     - (iv) If h eventually dominates every computable function, then `Clocked h = Simulable`. By C0002, h is then not computable.
     - (v) Non-vacuity: some dominating h exists.
   - **Mathlib names:** `Nat.Partrec.Code.evaln_mono`, `evaln_sound`, `evaln_complete`, `evaln_bound`, `primrec_evaln` (the name is not `evaln_prim`), `exists_code` and `Partrec.rfind`. Re-check each one against the pinned Mathlib.
   - **Modelling gap:**
     - Oracle access is modelled as a computable functional that reads only finitely much of h, because Mathlib has no `ComputableIn` API.
     - `evaln` fuel is not physical time.

6. [MATH] **Seeded hosts and the scope of B1–B5.**
   - Model a host whose setting generators are a PRNG with seed s and whose responses are local. Show three things:
     - It violates the fresh-settings condition, so the per-round accounting charges it K_n = 2n, although I(Λ; Z_{1:n}) ≤ |s|.
     - Once it knows s, it reproduces any target conditional law exactly.
     - For a deterministic host, exact certification reduces to the passive REC problem (A2/C0.1), and detection at finite n reduces to distinguishing the PRNG from uniform.
   - Find a dependence measure that charges seeded and fresh hosts consistently.
   - Then attack OP8. Sketch: with fresh settings, a memoryless per-round channel of capacity C between the generators and the source should give the per-history regime, by data processing. Timing channels, where silence carries information, make budgets that count bits non-robust.

7. [MATH][LIT] **Computational detection when the host controls the coins** (Cycle 1 tasks 5–6, untouched in Cycle 2).
   - **Classify quantum-easy challenge families by whether a classical host can plant them:**
     - DLP: trivially plantable, by setting h = g^x.
     - Factoring: a classical host can generate uniform integers together with their factorizations (Bach 1988; Kalai 2003; UNVERIFIED), so Shor-based challenges can be planted.
     - BCMVV: decide whether knowing the verifier's trapdoor gives a classical strategy that passes.
     - Open case: publicly verifiable challenges with no trapdoor and no instance sampling (Yamakawa–Zhandry type).
   - **For the open case, state the strongest meaningful theorem with explicit quantifiers.** It must include:
     - a premise bounding host time per simulated step, replacing P4;
     - a uniform host family;
     - a named classical hardness assumption;
     - the obstruction that a single finite history can be hardcoded.

8. [MATH][LIT] **Radically different direction: the host's causal structure.**
   - **Model.**
     - The host is a parallel local machine (a lattice or cellular automaton) with a preferred foliation and finite internal propagation speed v.
     - Observers are local subsystems running multipartite Bell experiments.
   - **Known input.** Bancal et al. 2012 (UNVERIFIED here) show that finite-speed hidden-influence models that reproduce quantum predictions imply superluminal signalling.
   - **Tasks:**
     - (a) Restate this as a detectability theorem with explicit premises: local host update, finite v, faithful records (P10), and quantum predictions in a stated family of configurations.
     - (b) Find the minimal number of parties and a finite-sample rejection test, allowing for an unknown preferred frame.
     - (c) Characterize what a globally updating (sequential) host evades.
     - (d) Assess originality against Bancal et al. and its follow-ups.
   - This is the first candidate for positive detection under a premise about host architecture rather than a dependence budget.

9. [LEAN] **Backup targets.**
   - **(a) Conditional binomial domination** (Cycle 1 task 4, unchanged). It is needed to mechanize B5(b) and the per-history regime.
   - **(b) Per-state cap for product settings.**
     - Take local deterministic responses and settings r^A ⊗ r^B whose smaller marginal probabilities are u and v.
     - Prove win ≤ 1 − uv and D(r^A⊗r^B‖u₄) = 2 − h₂(u) − h₂(v).
     - Reuse `SimLab.Cycle0001.chsh_no_perfect_local`.

10. [EXP] **Reproducible numerics.** Store scripts and tolerances in `/experiments/`.
    - Compute the lower boundary of conv Γ on a grid. Confirm g(w_Q) ≈ 0.0802, the branch switch at q₀ ≈ 0.9525, and the B1(e) tangent argument.
    - Solve the B2 dynamic program for n ≤ 40 and compare it with the lottery construction of B4.
    - Keep the checks from Cycle 1 task 7.

11. [MATH] **Lower priority.**
    - Observers as subsystems (Cycle 1 task 8), kept as a second radically different direction.
    - OP1–OP4: refinements in degree theory, not needed for the research question.
    - OP5: simple promise versions reduce to Σ⁰₂/Baire arguments (sketch). Only a genuinely interactive game against the host is worth stating.
    - OP7: non-isotropic causal cost.
    - The R3 audit, keeping R1–R3 restricted to P8.
