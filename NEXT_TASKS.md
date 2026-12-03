# Next tasks (prioritized)

_Cycle 1 leaves one accepted Lean target and several paper candidates. Preserve those boundaries in every subsequent artifact._

1. [MATH][LEAN][LIT] **Reconcile the registry and assumptions.** Add the accepted `SimLab.Cycle0001.chsh_tv_bound` and its exact verification scope to `research/THEOREMS.md`. Record positive-dependence sharpness and Results 2–6 as pending paper candidates. Register P9–P13 without changing P8. Preserve every refutation in `counterexamples/` and link it from the registry or log. Incorporate the Cycle 1 bibliography and remove superseded novelty claims.

2. [MATH][LIT] **Solve the sequential problem with separate setting generators.** Impose
   \[
   r_t(x,y\mid h,\lambda)=r_t^A(x\mid h,\lambda)r_t^B(y\mid h,\lambda),
   \qquad Q(Z_t=z\mid H_t=h)=1/4.
   \]
   Determine \(\inf\{K_n(Q):Q(\sum_tW_t\ge k)\ge\alpha\}\). Start with the admissible one-round win/cost region, then derive a finite-horizon recursion. Establish an attaining construction or a strict obstruction to unrestricted event tilting. Treat Hall–Branciard's approximately \(0.080\)-bit causal quantum optimum as a known benchmark.

3. [MATH][LIT] **Independently audit the sequential candidates before promotion.** Check the full-path likelihood identity, zero-probability histories, endpoint attainment, expected-budget asymptotics, and the per-history bound. For the observational characterization, verify sequential local-law compactness, conditional decompositions, and the KL chain rule. Deliver separate verdicts for Results 2, 3, and 4. Search for complete sequential antecedents beyond the established single-round and event-tilting results.

4. [LEAN] **Next formalization target: conditional binomial domination.** For a finite filtered binary process satisfying \(\Pr(W_t=1\mid H_t=h)\le p\) at every positive-probability history, prove
   \[
   \Pr\!\left(\sum_{t=1}^nW_t\ge k\right)
   \le\Pr\{\operatorname{Bin}(n,p)\ge k\}.
   \]
   Use backward induction with explicit finite conditional laws and handle \(p=0,1\) and threshold endpoints. This supplies the memory-compatible probability step needed by the sequential candidates. Require the repository gate and a non-author fidelity audit; do not introduce KL assumptions containing the desired tail bound.

5. [MATH][LIT] **Test one concrete standard-model planting-resistance proposal.** Specify a public polynomial-time relation and quantum challenge solver. Seek either a classical planter or a reduction from an independently stated hardness assumption. Use
   \[
   \exists\text{ uniform }(E_n)\ \forall h\in\mathrm{PPT}\ \exists N_h\
   \forall n\ge N_h:\quad
   \operatorname{Pass}_F(E_n)-\operatorname{Pass}_h(E_n)\ge\varepsilon(n).
   \]
   State setup, advice, preprocessing, and conditional coin-faithfulness assumptions. Account for truncation and sampling errors. Keep uniform and nonuniform claims separate; “planting resistance” itself is not an explanatory hardness assumption.

6. [MATH][LIT] **Audit verifier leakage for one specified protocol.** Begin with a precise version of BCMVV and list everything revealed by full verifier-coin access, including trapdoors. Construct an efficient acceptance attack, an honest-view simulator, or identify the unresolved computational step. Track approximation and repetition errors. Extend to KCVY or Mahadev only after obtaining a protocol-specific verdict; secret access alone proves no general attack.

7. [EXP] **Validate finite sequential optimizations reproducibly.** For small horizons, compare the unrestricted formula \(\max\{a:d(a\|s)\le B\}\), its explicit attaining process, and factorized-setting constructions. Check normalization, uniform conditional settings, and accumulated KL cost directly. Include \(B=0\), \(B=\log_2(1/s)\), and the reused-setting counterexample. Preserve scripts and numerical tolerances; numerical optima remain evidence unless certified.

8. [MATH][LIT] **Radically different direction: observers as subsystems.** Replace host-program labels with finite global transition systems, an internal observation map, and explicit interventions available to the subsystem. Construct observationally equivalent systems with different global properties, such as reversibility or hidden-state cardinality. Characterize the reachable observational quotient and identify a nontrivial property recoverable under stated interventions. Compare with automata minimization and Wolpert's inference framework before claiming novelty.

9. [MATH][LEAN] **Retain the foundational backlog with precise scope.** Prepare the computable extension-search construction for D1.2, obtaining C0.1 as a corollary without assuming an effective enumeration of all total computable streams. Separately complete the outstanding R3 paper audit and preserve the P8 restriction on R1–R3. Schedule these after the selected binomial target or when the research direction changes.
