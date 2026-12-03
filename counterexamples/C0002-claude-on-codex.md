# Cycle 2 — claude attacks codex's exploration

# Cycle 2: Claude's critique of Codex's exploration

## Verdict

**SOUND-BUT-TRIVIAL.** Claim 1 on its own is **SOUND-BUT-KNOWN.**

I re-derived every step of Claims 1–3 and found no mathematical error. The critique is a deflation:

- **Claim 1 is already in Hall–Branciard (2020), Section III.**
  - Their causal model is the same as Codex's:
    - settings factorize, p(x,y|λ) = p(x|λ)p(y|λ) (their Eq. 32);
    - setting marginals are uniform (Eq. 14);
    - the cost is I = 2 − h(p_X) − h(p_Y) (Eqs. 36–37);
    - each hidden state has CHSH cap S_max = 4 − 8p_Xp_Y (Eq. 34). In win-probability units this cap is 1 − uv.
  - They solve the resulting optimization over its whole range, mixtures included (Eqs. 38–42). Codex's g is their I_C rescaled: g(q) = I_C(8q − 4).
  - Only two things are new:
    - exact attainment of the full isotropic law, which is elementary (it is the Cycle 1 construction);
    - bound (1), which is valid but certifies only about 4.5% of the causal surcharge at the quantum point.
- **Claim 2.**
  - Equation (3) is the textbook Lagrangian dynamic program for a finite-horizon constrained MDP whose per-round action cost is g.
  - Equation (4) is correct but asymptotically vacuous. It certifies a surcharge over unrestricted tilting of at most β/n ≈ 0.14/n bits. The true surcharge grows linearly in n (Salvage S1).
- **Claim 3 is Cycle 1 Result 3, rows 1–2, with d(·‖3/4) replaced by g.** Its lower bound over "all tests" is trivial. The expected-budget class contains θR_w^{⊗n} + (1−θ)R_p^{⊗n}, which is a Huber contamination of the null hypothesis by the alternative itself.
- **The headline conclusion comes from the cost functional, not from separate setting generators.**
  - "A positive linear expected budget prevents consistent discrimination" holds only because the budget is averaged over the host's own initial coin.
  - Enforce the same functional on every run (a pathwise budget) and the model gives a sharp dichotomy (S2b): exponential detection iff κ < g(w), exact overlap otherwise.
  - Against any single host with a finite total expected budget, the threshold test is almost surely eventually correct (S2c).

## Errors and counterexamples

I found no counterexample to any stated claim. Below, claim by claim.

### Claim 1: confirmed, and known

**What I checked:**
- **Per-state cap.** Fix (h, λ).
  - Any deterministic local strategy loses on at least one setting pair (the parity lemma in `/lean/SimLab/Cycles/C0001.lean`).
  - Every setting pair has mass at least uv under r^A⊗r^B, so the win probability is at most 1 − uv.
  - The single-loss strategy at the least probable pair attains the cap. Its cost is D(r^A⊗r^B‖u₄) = (1 − h₂(u)) + (1 − h₂(v)).
- **Lower bound f(v).**
  - The averaged point (E q_λ, E c_λ) lies in conv Γ, and E q_λ ≥ max{v, 3/4}. Since g is nondecreasing, the bound follows.
  - Uniform settings are not used here; they are needed only for attainment.
- **Endpoints and continuity.**
  - g(1) = 1: first coordinate 1 forces uv = 0 in every component, so the cost is at least 1.
  - g(3/4) = 0: it forces u = v = 1/2.
  - Continuity at q = 1 follows from closedness of conv Γ plus convexity.
- **Attainment.**
  - Given L, the settings X and Y are independent, with Pr(X = L_x) = u and Pr(Y = L_y) = v.
  - Averaging over a uniform L gives independent uniform settings, and Pr(Z = z, W = 0) = uv/4.
  - The shared flip makes the outputs uniform within each parity class. R_w is affine in w, so mixtures give R_q.
- **Bound (1).**
  - Product form is equivalent to r(00)r(11) = r(01)r(10), i.e. t·w₃ = q·w₁w₂.
  - F(u₃) = (3 − 4q)/(9q).
  - The decomposition of F(w) − F(u₃) is correct. Its coefficients satisfy |t/q| ≤ 1/3, |w₂| ≤ 1 and 1/3 ≤ 1.
  - Chain rule: D(r‖u₄) = d(q‖3/4) + q·D(w‖u₃). Pinsker's inequality is applied correctly in bits, and d(·‖p) + β(·−p)² is convex.
- **Bound (2).** f = g∘max(·, 3/4) is convex, so Jensen applies over histories and rounds.

**Numbers at the quantum point** (w_Q = (2+√2)/4):

| Quantity | Value (bits per round) |
|---|---|
| g(w_Q) = 2 − 2h₂(sin(π/8)) | ≈ 0.0802 (Hall–Branciard Eq. 46: ≈ 0.080) |
| d(w_Q‖3/4) | ≈ 0.0463 |
| Causal surcharge g − d | ≈ 0.0339 |
| Bound (1): d + β(w_Q − 3/4)² | ≈ 0.0478, so it certifies only ≈ 0.0015 of the surcharge |

**Minor points:**
- **Carathéodory.** Points on the lower boundary of conv Γ lie on a face of dimension at most 1, so two bias components suffice. That gives 2·4·2 = 16 hidden states, not 24. This is slack, not an error.
- **Hall–Branciard's numerical convexity check.** Codex's caution is correct but does not matter at the quantum point.
  - Their numerics concern only the convexity of the unequal-bias branch I₂, for S ≥ S₀ ≈ 3.620 (q ≥ 0.9525). I₁ is handled analytically.
  - Let c*(q) be the minimum cost before convexification. c* is nondecreasing, because raising either bias lowers the cost.
  - The tangent to I₁ at w_Q has slope ≈ 1.803 bits per unit q. It reaches only ≈ 0.344 at q = 1, which is below I₁(q₀) ≈ 0.488 ≤ c*(q) for every q ≥ q₀.
  - So g(w_Q) = I₁(w_Q) without any numerics. The convex-envelope definition matters only on the high-violation branch, which the dynamic program can visit near the threshold.

### Claim 2: confirmed; (3) is routine, (4) is vacuous

**What I checked:**
- **Bellman lower bound.** It holds at full hidden histories by backward induction. V^η_m is nonincreasing in the win count s, and the step that raises v < p to p is valid.
- **Convexity of the achievable set.**
  - An initial hidden flag mixes two hosts. The round-1 cost is linear in the mixture, and the flag belongs to H_t for t ≥ 2, so conditional uniformity survives.
  - For α < 1, the policy q ≡ 1 is strictly feasible, which gives strong duality. At α = 1, closedness follows from compactness of the flow program.
- **Infinite multiplier at α = 1.** Confirmed for n = k = 1.
  - There C_{1,1} = g. Taking v = 1/2 and u = 2(1−q) gives g(q) ≤ 1 − h₂(2(1−q)).
  - Hence (g(1) − g(q))/(1 − q) ≥ h₂(2(1−q))/(1 − q), which tends to ∞.
- **Bound (4).** The chain rule on the win sequence, event data processing, the coupling W_t ≥ Z_t and Cauchy–Schwarz are all correct.

**A fixable gap.** The flow program imposes z_{t,s} ≥ p·m_{t,s}, but a general host can have E[v_t | S_t = s] < p.
- The missing step is to replace every count-dependent control q by max{q, p}. This costs nothing, because f = 0 on [0, p].
- It also stochastically increases S_n: under a coupling with shared uniforms, q′ ≥ q pointwise gives S′_t ≥ S_t pathwise.
- The monotonicity argument in the dynamic-programming paragraph does not carry over verbatim to the primal program, so this step should be written out.

**Why (3) is routine.** Once the one-round causal cost is known (Hall–Branciard), the problem is a finite-horizon control problem:
- state (t, S_t);
- action q ∈ [3/4, 1], with convex cost g(q);
- one terminal chance constraint.

Lagrangian relaxation plus backward induction is the standard treatment (Altman 1999, Lagrangian approach). The only problem-specific steps are the conditional one-round bound and Jensen over histories with equal counts, each one line. The result is a numerical recipe, not a closed form.

**Why (4) is vacuous.** Take k = ⌈qn⌉ with q and α fixed.
- The product-setting cost is αn·g(q) + O(n^{3/4}) (S1). The unrestricted cost is d(α‖s_n) = αn·d(q‖3/4) + O(log n).
- So the surcharge is at least αβ(q − 3/4)²·n − o(n), whereas (4) certifies at most β/n.
- The reason: Cauchy–Schwarz spreads the excess evenly over the rounds, while optimal hosts concentrate it on a lottery branch.
- The qualitative statement "event tilting cannot remain exact" already holds at n = k = 1, from Hall–Branciard's causal/retrocausal gap: C_{1,1}(α) = g(α) > d(α‖3/4).

### Claim 3: confirmed; a transposition of Cycle 1

**What I checked:**
- **Lower bound.** The mixture costs θn·g(w), and the error identity is correct.
- **Estimate (7).** The chain is: Jensen on every path, then Markov on Σ_t c_t, then Azuma–Hoeffding with increments in [−v_t, 1 − v_t] (width 1). All correct.
- **Bound (5) and its consequences.** The constants in (5), the choice ε_n = n^{−1/4}, both directions of (6), and saturation at B ≥ n·g(w) all check out.

**Why it is routine:**
- [Cycle 1](/research/cycles/C0001/synthesis.md) Result 3 already has:
  - Q(E) ≤ min{1, (B+1)/(nc)};
  - the Hoeffding tail of the alternative;
  - the asymptotic B/(nc).
- Claim 3 replaces c = d(q‖3/4) by g(q) and closes the sandwich with the mixture.
- The lower bound over "all tests" is trivial, because the host class contains a θ-contamination of the null by the alternative. This is Le Cam's mixture method, or equivalently Huber's contamination neighbourhoods.

**A corollary worth recording.** For every transcript, R_w/Q_θ ≤ 1/θ. So under a fixed expected budget B, no data can give more than log₂(n·g(w)/B) bits of evidence against the host class. Evidence grows like log n, not like n.

**Codex's weak point 3 (order of quantifiers).**
- For ρ_n the caveat is harmless whenever B_m is nondecreasing and B_m/m is nonincreasing, which covers constant and linear budgets. In that case the horizon-n lottery host meets every prefix budget, so (5) holds verbatim for single infinite hosts.
- What the quantifier order does change is the error against a fixed host (S2c).

### Claim 4: incomplete

It omits H1 and H2 below, which are the premises that drive Claims 2–3.

### Formalization plan: the lemma names are right; the first target has no Bell content

**Confirmed in the pinned Mathlib:**
- `ProbabilityTheory.hasSubgaussianMGF_of_mem_Icc_of_integral_eq_zero`, at `/lean/.lake/packages/mathlib/Mathlib/Probability/Moments/SubGaussian.lean:832`.
- `ProbabilityTheory.measure_sum_ge_le_of_hasCondSubgaussianMGF`, in the same file at line 914.
- `Real.binEntropy`, `binEntropy_continuous` and `strictConcave_binEntropy`, at `/lean/.lake/packages/mathlib/Mathlib/Analysis/SpecialFunctions/BinaryEntropy.lean:64`, `:168` and `:449`. Note that `binEntropy` is in nats.

**Obstacle.**
- The Azuma lemma requires `[StandardBorelSpace Ω]` and `HasCondSubgaussianMGF` hypotheses, which are defined through `condExpKernel` (line 540).
- The only Hoeffding lemma in the library is the unconditional one, in the section on lines 810–858. The interval [−v_t, 1 − v_t] is ℱ_t-measurable, so step 2 of the plan needs a kernel-level Hoeffding argument that does not exist yet.
- Cheap fix: use the fixed interval [−1, 1], which gives parameter 1 and tail e^{−nδ²/2}. Every qualitative conclusion survives. Alternatively, prove the moment-generating-function bound by finite backward induction over the transcript tree.

**Fidelity.**
- Target (7) assumes c_t ≥ f(v_t) as a hypothesis. The theorem is then a generic Markov–Azuma lemma for any convex nondecreasing f, and all of the causal Bell content sits in that hypothesis. The audit should say so explicitly.
- A cheap companion lemma with genuine Bell content reuses the C0001 parity lemma: for product setting laws and local deterministic responses, win ≤ 1 − uv, plus the identity D(r^A⊗r^B‖u₄) = 2 − h₂(u) − h₂(v).

## Hidden assumptions

**H1. The budget is an average over the host's own randomness, and the headline depends entirely on this.**
- In one universe, the hidden flag is drawn once. In the θ-branch, this host spends n·g(w) bits in the actual run.
- A budget meant to describe what a host can afford should hold pathwise. Alternatively it should hold in the worst case over hidden values, as in Pope–Kay's maximum-probability constraint. Either version excludes the lottery (S2b).
- This is the familiar gap between Shannon entropy and min-entropy: averaged quantities cannot see a rare branch with total dependence.

**H2. "Product given λ" requires two private, mutually independent random sources inside the host.**
- In a simulation, one host computes both setting generators. A shared pseudorandom-generator state is a common cause of X_t and Y_t, so it must be included in λ, and then K_n = 2n.
- A small K_n under the product constraint therefore requires genuinely random sources, one per wing, independent of everything that feeds the outputs.
- That imposes the simulated world's relativistic causal structure on the simulator's implementation. Hall–Branciard's causal model is motivated by separate laboratories; here it becomes an assumption about how the host is built.
- So the gap between 0.0802 and 0.0463 bits measures that assumption, not "simulation".

**H3. Local responses (P9).** Unchanged from Cycle 1. A central classical host reproduces R_w at zero dependence cost, and one bit of communication per round suffices for singlet correlations (Toner–Bacon).

**H4. Fresh settings.** Requiring uniform settings conditional on the full hidden past does not restrict which transcript laws are possible.
- Every law with uniform settings has a realization with K_n = 2n: sample Z_t into Λ_t.
- H_n(B) is therefore defined by the cheapest compatible representation, which no observation can certify. Codex lists this as a weak point; it is also Cycle 1's H3.

**H5. Isotropic alternative.** Exact reproduction at cost n·g(w) is proved only for the isotropic family R_w.
- For a general law with uniform settings, the lower bound n·g(w̄) still holds, where w̄ is the mean win rate.
- The causal analogue of Cycle 1 Result 4 is open, because the Grudka-type lifting construction produces setting kernels that are not products.

**H6. Fixed n, fixed threshold, no postselection (P10).** As in Cycle 1. With a fixed B, the lottery also needs to know n.

**H7. Uniform reference.** Any designed or imperfect bias in the setting generator is charged as dependence (Cycle 1 H6).

## Prior work

I checked these identifiers in this session. Equation numbers for Hall–Branciard come from the arXiv HTML version.

- **Hall & Branciard (2020)**, *Phys. Rev. A* 102, 052228; arXiv:2007.11903; DOI 10.1103/PhysRevA.102.052228. Contains all of Claim 1 except bound (1) and full-law attainment.
  - Causal model: Eqs. 14, 32, 34 and 36–38.
  - Stationarity: f(p_X) = f(p_Y), with f(p) = p·log₂((1−p)/p) (Eq. 40).
  - Two branches: I₁ with equal biases (Eq. 41) and I₂ with unequal biases (Eq. 42). The switch is at S₀ ≈ 3.620, p₀ ≈ 0.218.
  - I_C(S_Q) ≈ 0.080 (Eq. 46) and I_C(4) = 1. Mixtures are discussed.
  - Appendix A: I₁ is convex analytically; the two branches share a tangent at S₀ (slope ≈ 1.059 bits per unit S); convexity of I₂ is checked numerically.
  - No multi-run analysis, and no explicit construction of the full isotropic law.
- **Friedman, Guth, Hall, Kaiser & Gallicchio (2019)**, *Phys. Rev. A* 99, 012121; arXiv:1809.01307; DOI 10.1103/PhysRevA.99.012121. Relaxed CHSH inequalities with separate measurement dependence for each observer; a precursor of the causal optimum. Whether their parametrization coincides with the product model is UNVERIFIED.
- **Pope & Kay (2013)**, *Phys. Rev. A* 88, 032110; arXiv:1304.4904; DOI 10.1103/PhysRevA.88.032110. The closest multi-run antecedent.
  - Settings over N runs are joint (not products), with a worst-case constraint p(y|x) ≤ P^N.
  - The optimal attack is a linear program that saturates this constraint on high-score strings.
  - Their Theorem 1, as extracted from the HTML version, states P ≥ (w/3)^w(1−w)^{1−w}. My own algebra turns this into a per-run min-entropy deficit 2 − H_min ≥ d(w‖3/4).
  - So under a worst-case constraint the unrestricted KL constant reappears and no lottery is possible. This is the min-entropy counterpart of Cycle 1 and of H1.
- **Tan, Cai & Scarani (2016)**, *Phys. Rev. A* 94, 032117; arXiv:1605.09326; DOI 10.1103/PhysRevA.94.032117. Measurement-dependent local models that are not i.i.d. are strictly stronger than i.i.d. ones. This is consistent with the count-dependent optimal policies of (3).
- **Li, Zhou, Gao, Li & Wen (2016)**, *Phys. Rev. A* 94, 012104. Single-run versus multiple-run measurement dependence for generalized CHSH. Content UNVERIFIED; I do not rely on it.
- **van Dam, Gill & Grünwald (2005)**, *IEEE Trans. Inf. Theory* 51(8); arXiv:quant-ph/0307125; DOI 10.1109/TIT.2005.851738. Source of the unrestricted baseline d(w_Q‖3/4) ≈ 0.0463.
- **Colbeck & Renner (2012)**, *Nature Physics* 8, 450; arXiv:1105.3195; DOI 10.1038/nphys2300. Setting sources constrained at every history (Santha–Vazirani sources) still permit Bell-based certification. This is the per-history and pathwise regime of S2, as opposed to averaged budgets.
- **Huber (1965)**, *Ann. Math. Statist.* 36(6), 1753–1758; DOI 10.1214/aoms/1177699803. Minimax tests over contamination neighbourhoods. Since the expected-budget class contains θR_w^{⊗n} + (1−θ)R_p^{⊗n}, the bound ρ_n ≥ θ is immediate.
- **Tsybakov (2009)**, *Introduction to Nonparametric Estimation*, Springer; DOI 10.1007/b13794, Chapter 2. Le Cam's two-point and mixture lower bounds, the generic form of Claim 3's lower bound.
- **Altman (1999)**, *Constrained Markov Decision Processes*, Chapman & Hall/CRC; ISBN 978-0-8493-0382-1. Lagrangian treatment of constrained MDPs, of which (3) is an instance.
- **Toner & Bacon (2003)**, *Phys. Rev. Lett.* 91, 187904; arXiv:quant-ph/0304076; DOI 10.1103/PhysRevLett.91.187904. One bit of communication per round simulates singlet correlations (relevant to H3).

**Originality:**

| Claim | Classification |
|---|---|
| Claim 1 | **KNOWN** (Hall–Branciard). Bound (1) and full-law attainment are elementary additions. |
| Claim 2 | **FOLKLORE**: the Hall–Branciard cost plus a constrained-MDP Lagrangian. Bound (4) is weak. |
| Claim 3 | **FOLKLORE**: Cycle 1 Result 3 with d replaced by g, plus a contamination lower bound. |

I found no published statement of (3)–(6) in this exact model. Priority is UNVERIFIED, and of low value.

## Salvage

**S1: the causal surcharge grows linearly in n.** Proved on paper, using Codex's own estimate (7).

Fix q ∈ (3/4, 1), α ∈ (0, 1) and k_n = ⌈qn⌉. Then
\[
C_{n,k_n}(\alpha)=\alpha n\,g(q)+O(n^{3/4}),\qquad
C^{\mathrm{unres}}_{n,k_n}(\alpha)=\alpha n\,d(q\|3/4)+O(\log n).
\]
Hence (C − C^unres)/n converges to α(g(q) − d(q‖3/4)) ≥ αβ(q − 3/4)². At q = w_Q, the ratio of the two rates is about 1.73.

*Proof:*
- **Lower bound.** Apply (7) with δ = n^{−1/4}: K ≥ (α − e^{−2√n})·n·g(q − δ), and g is Lipschitz on [3/4, q].
- **Upper bound.** With probability θ = α/(1 − e^{−2√n}), run the i.i.d. causal host at win probability q + n^{−1/4}; otherwise play at zero cost.
- **Unrestricted rate.** log₂(1/s_n) = n·d(q‖3/4) + O(log n).

The lottery is optimal to first order, so the exact dynamic program (3) affects only o(n) terms.

**S2: the type of budget decides detectability under product settings.** Proved on paper; elementary.

Let c_t(H_t) be the conditional expected setting cost, which is unobservable. Define w_κ := max{q ∈ [3/4, 1] : g(q) ≤ κ}.

- **(a) Averaged (expected) total budget B_n.** This is Codex's (5)–(6): if B_n/n → κ, then ρ_n → min{1, κ/g(w)}.
- **(b) Pathwise budget: Σ_{t≤n} c_t ≤ κn almost surely.**
  - If κ < g(w), then ρ_n ≤ 2·exp(−n(w − w_κ)²/2).
  - If κ ≥ g(w), then ρ_n = 1, because the i.i.d. host with c_t ≡ g(w) reproduces R_w exactly.
  - For the ideal quantum law the threshold is κ* = g(w_Q) = 2 − 2h₂(sin(π/8)) ≈ 0.0802 bits per round. With joint setting kernels it is 0.0463.
- **(c) A single infinite host with E[Σ_{t≥1} c_t] ≤ B < ∞.** For any fixed ε, the threshold test is wrong only finitely often, almost surely.

*Proof of (b).*
- On every path, Jensen gives n·g(mean of v_t) ≤ Σ_t c_t ≤ κn, so Σ_t v_t ≤ n·w_κ.
- Azuma–Hoeffding then gives Q(S_n ≥ n(w_κ + δ)) ≤ e^{−2nδ²}.
- Put the threshold halfway between w_κ and w, and bound the alternative's error by Hoeffding.

*Proof of (c).*
- Q(φ_n = 1) ≤ Q(C_∞ ≥ n·g(w − 2ε)) + e^{−2nε²}.
- This is summable in n, since Σ_n Pr(X ≥ na) ≤ E[X]/a, so Borel–Cantelli applies under Q.
- Under R_w, φ_n = 1 eventually, again by Hoeffding.

So the rate B/(n·g(w)) is a uniformity phenomenon. Identification in the limit succeeds against every fixed host with a finite total expected budget, which links this back to Cycle 0's limit-verification setting. With linear budgets, by contrast, the lottery host defeats the test forever with probability κ/g(w).

**S3: one-round facts, with attribution.**
- For product settings, the minimum cost at win probability q is g(q) = I_C(8q − 4) (Hall–Branciard).
- The full isotropic law R_q is attainable at that cost (elementary).
- g(q) ≥ d(q‖3/4) + β(q − 3/4)² (Codex; valid but loose).

**What this means for the research question.**
- Separate setting generators raise the price of imitation from 0.0463 to about 0.0802 bits per round. They leave Cycle 1's qualitative picture unchanged.
- Whether CHSH detects such hosts depends on the budget:
  - per-history or pathwise below g(w): detection with exponentially small error;
  - averaged and linear in n: never.
- The averaged budget has no clear meaning for a single universe (H1). The product premise is an assumption about the simulator's internal architecture (H2). Neither result separates "simulated" from "fundamental".

**Registry recommendation.**
- Register S1 and S2 as paper candidates, with originality FOLKLORE.
- Record Claim 1 as KNOWN (Hall–Branciard).
- Treat (3) as a computational recipe for NEXT_TASKS item 7, not as a theorem of independent interest.
- The only genuinely open item here is H5: the minimum product-setting cost compatible with a non-isotropic observed law.

Sources:
- [Hall–Branciard, arXiv:2007.11903 (abstract)](https://arxiv.org/abs/2007.11903)
- [Hall–Branciard, arXiv HTML full text](https://arxiv.org/html/2007.11903)
- [Friedman et al., arXiv:1809.01307](https://arxiv.org/abs/1809.01307)
- [Pope–Kay, arXiv:1304.4904](https://arxiv.org/abs/1304.4904)
- [Pope–Kay, ar5iv HTML](https://ar5iv.labs.arxiv.org/html/1304.4904)
- [Tan–Cai–Scarani, arXiv:1605.09326](https://arxiv.org/abs/1605.09326)
- [arXiv:2103.02819 (cites Li et al. 2016)](https://www.arxiv.org/pdf/2103.02819)
- [Colbeck–Renner, arXiv:1105.3195](https://arxiv.org/pdf/1105.3195)
- [Toner–Bacon, arXiv:quant-ph/0304076](https://www.arxiv.org/abs/quant-ph/0304076)
- [Huber 1965, Project Euclid](https://projecteuclid.org/euclid.aoms/1177699803)
- [Tsybakov 2009, Springer](https://link.springer.com/book/10.1007/b13794)
- [Altman 1999, Routledge](https://www.routledge.com/Constrained-Markov-Decision-Processes/Altman/p/book/9780849303821)
