# Cycle 1 — claude attacks codex's exploration

## Verdict

**SOUND-BUT-TRIVIAL.** Claim 3 on its own is **SOUND-BUT-KNOWN.**

I re-derived every step of Claims 1–3 and found no mathematical error. The exact formula also passes small-case checks (below).

- **Claim 1 is routine.** It is the worst-case probability of an event over a KL ball of radius B, centred on the measurement-independent local laws. It follows directly from three known facts:
  - data processing plus the I-projection: sup{Q(E) : D(Q‖P) ≤ B} = max{a : d(a‖P(E)) ≤ B}, attained by tilting P toward E;
  - the binomial bound for local CHSH devices with memory;
  - the single-round optimal measurement-dependent model.

  The "substantive" sequential construction is the single-round model run with a history-dependent parameter v_t; the chain rule does the rest. Originality should be **LOW**, not "potentially MEDIUM".
- **Claim 2's "1/n amplification limit" has no Bell content.** It holds for any event under any expected-KL budget. Its detection reading also needs the total budget B fixed as n → ∞, i.e. per-round dependence tending to 0. Under any constant per-round expected budget, the false-rejection probability never vanishes.
- **Claim 3's constant is already known.** d(w_Q‖3/4) ≈ 0.0462738 bits per round is the known KL distance from ideal CHSH data to the local set: the "statistical strength" of CHSH (van Dam–Gill–Grünwald 2005). S1 below shows why it is also the minimal measurement-dependence information.
- **Nothing new for the research question beyond the known freedom-of-choice loophole.**
  - The host class excludes central classical hosts and quantum hosts.
  - The budget that defines the class cannot be observed from inside.

## Errors and counterexamples

I found no counterexample to any stated claim. Per claim:

### Claim 1 — confirmed, routine

**Checked:**
- **Identity (1).** D(Q‖P) = K_n holds. The path ratio is Π_t 4·r_t(Z_t|H_t,Λ_t). Q ≪ P because u₄ has full support, and defining the kernels on null histories makes P well defined.
- **Bound (2).** The deterministic CHSH bound of 3/4 is correct. The backward induction is correct: it uses u ≤ p and b_{m−1}(j−1) ≥ b_{m−1}(j).
- **Data processing and monotonicity.** Data processing on the event, plus d(α‖·) being decreasing on (0, α], is correct.
- **Losing-setting strategies.** c_ℓ has XOR 0, and the explicit a_ℓ, b_ℓ check out on all four entries. A round is won iff Z_t ≠ L_t.
- **Settings stay uniform.** Q(Z_t = z | H_t) = ¼[(1−v_t) + 3·v_t/3] = ¼.
- **Per-round cost.** (1−v)·log₂ 4(1−v) + v·log₂(4v/3) = d(v‖3/4).
- **Total cost.** The chain rule gives K_n = D(Q̃‖R) = d(α‖s).

**Spot checks of the exact formula:**
- **n = 2, k = 2.** s = 9/16. Making α = 1 costs d(1‖9/16) = log₂(16/9) = 2·log₂(4/3) ≈ 0.830 bits. That is exactly two rounds of the never-lose kernel. ✓
- **n = 2, k = 1.** s = 15/16. Making α = 1 should cost log₂(16/15) ≈ 0.0931 bits.
  - The tilt gives v₁ = 0.8, then v₂ = 3/4 after a win and v₂ = 1 after a loss.
  - Cost: d(0.8‖3/4) + 0.2·log₂(4/3) ≈ 0.0101 + 0.0830 = 0.0931. ✓

**Why this is a deflation:**
- **Generic form.** Write 𝓛 for the measurement-independent local laws and s = sup_{P∈𝓛} P(E). Without the Bell content, Claim 1 says sup{Q(E) : D(Q‖𝓛) ≤ B} = max{a : d(a‖s) ≤ B}. That is the standard event bound over a KL ball (distributionally robust optimization).
- **Where each half comes from.** The lower bound is the adaptive change-of-measure lemma (Kaufmann–Cappé–Garivier). The maximiser is Csiszár's I-projection.
- **Bell-specific inputs.** Only two: the value of s (known: Bierhorst; Elkouss–Wehner) and realizability with uniform settings (the known single-round model).
- **No delicate step.** The host sees W_{<t}, so it can compute v_t.

**Minor issues:**
- **Notation.** `D_2` is standard notation for the Rényi divergence of order 2. Rename it (e.g. D_KL in bits) before any Lean fidelity audit.
- **What H_B contains.** H_B^{(n)} is a set of hidden-variable models (full-path laws), not of transcript laws. The text is consistent about this, but "sup over Q" hides it. S1 below gives the transcript-level description.

### Claim 2 — confirmed; generic; the detection reading depends on B not growing with n

**Checked.** All three steps are correct:
- d(α‖γ) ≥ α·log₂(1/s) − 1, using h₂ ≤ 1 and γ ≤ s;
- Chernoff and Hoeffding bounds;
- α_n·log₂(1/s_n) → B.

The first bound is the known inequality kl(p,q) ≥ p·log(1/q) − log 2 (Garivier–Ménard–Stoltz).

**Constant per-round budgets defeat the test.** Put c = d(q‖3/4) and suppose the budget is κ bits per round on average (B = κn).
- Claim 1's exact formula, with log₂(1/s_n) = nc + O(log n), gives

  sup_{K_n ≤ κn} Q(S_n ≥ ⌈qn⌉) → min{1, κ/c}.

- **Concrete case, q = 0.8 (c ≈ 0.0101 bits):**
  - a host spending 0.001 bits per round on average keeps a false-rejection probability of about 0.099 as n → ∞;
  - 0.0101 bits per round (22% of the Tsirelson cost) drives it to 1.
- **Codex's own sample-size condition** n ≥ (B+1)/(δc), with B = κn, can only be met if κ < δ·c. For δ = 0.01 that means κ < 10⁻⁴ bits per round.
- **Mechanism: the optimal host is a lottery.** Its log-likelihood ratio is about nc bits on the rare passing runs and about −α elsewhere. An expected budget charges for conspiracy only on average, so rare total conspiracy is cheap.
- Codex's weak point 5 says this qualitatively. It decides whether Claim 2 is a detection result at all.

### Claim 3 — confirmed; known

**Checked:**
- **Lower bound.** The uniform-random-round argument works. The two auxiliary laws differ only in Z_T, their divergence is K_n/n, and the reference win probability is at most 3/4.
- **Attainment.** The posterior is Q(L = z | Z = z) = 1 − w, so the conditional output law is the isotropic one. Since (2+√2)/8 = (1 + 1/√2)/4, at w_Q it is the ideal law.
- **Numerics.** d(w_Q‖3/4) = w_Q·log₂((2+√2)/3) + (1−w_Q)·log₂(2−√2) ≈ 0.159265 − 0.112991 = 0.046274 bits. ✓

**Already known:**
- With uniform settings, the KL from the ideal CHSH behaviour to any local behaviour is at least d(w_Q‖P(win)) ≥ d(w_Q‖3/4), by data processing. The isotropic local behaviour with win rate 3/4 attains this.
- So 0.0463 bits per trial is the statistical strength of CHSH. My recollection of van Dam–Gill–Grünwald's tabulated value matches; the computation above forces it either way.
- Codex attributes the single-round measurement-dependence cost to Hall–Branciard 2020. I could not re-check that paper in this session.
- "The transcripts cannot be distinguished" is immediate, because the two laws are equal.

**For our own registry:** this lower bound supersedes the Pinsker-based threshold of about 0.031 bits in Claude's C0001 Claim 7(d). That threshold is loose; the exact per-round threshold is 0.0463 bits.

### Claim 4 — correct but incomplete

It misses:
- the budget-scaling problem (H2);
- the representation-dependence of the cost (H3);
- the no-ontology half of H5;
- the gap between Shannon and computational dependence (H7).

Codex's remark that none of its four assumptions follows from "the host is an efficient classical computer" is correct. It means these results say nothing about efficient classical hosts as such.

### Formalization plan — factually accurate, poor value

The Mathlib facts Codex cites all check out:
- `klDiv_compProd_eq_add` at `lean/.lake/packages/mathlib/Mathlib/InformationTheory/KullbackLeibler/ChainRule.lean:202`;
- `klDiv_map_le` and `klDiv_comp_right_le` at `lean/.lake/packages/mathlib/Mathlib/InformationTheory/KullbackLeibler/DataProcessing.lean:158` and `:184`;
- the conditional-KL TODO at `ChainRule.lean:73-76`;
- `PMF.binomial` is deprecated in favour of `ProbabilityTheory.binomial` (since 2026-05-31).

The plan is still costly for what it buys: sequential kernels, KL over full paths, and realizability of the tilt, all for a trivial result.

## Hidden assumptions

**H1. Locality inside each round (P10) carries all the detection power.**
- A central classical host reproduces the ideal law at zero setting-dependence cost. Examples: Codex's weak point 1, or Toner–Bacon's one bit of communication per round. A quantum host does too.
- The class is a hybrid:
  - the host may correlate the distant settings with Λ, a global operation that is charged;
  - but it may not let A depend on Y, which any computer could do for free.
- What it really describes is local hidden variables with a limited conspiracy budget ('t Hooft-style superdeterministic cellular automata), not simulations.

**H2. The budget is a total expected budget, with B fixed as n → ∞.**
- This is equivalent to per-round dependence vanishing asymptotically.
- If the budget is a constant per round on average, there is an error floor of κ/c.
- If it is bounded for every history, errors decay exponentially (S2 below).
- So the headline scaling comes from the chosen cost functional, not from Bell tests.

**H3. The cost depends on the declared hidden-variable model, and no test can bound it.**
- Read literally ("hidden state = host memory"), a deterministic simulator computes Z_t from its own state. Then K_n = 2n bits, the maximum.
- Getting K_n ≤ B ≪ n requires declaring the setting-generating bits to be fresh randomness independent of Λ. That is P7 in quantitative form, and an assumption about the host's internal architecture.
- The Claim 3 host makes the transcript law identical to the ideal one, so no internal test can bound the budget.
- This is not circular, but the premise is exactly what `HYPOTHESES.md` (P7) flags as violable by a global simulator.

**H4. Trials are faithful and fixed in advance.** No postselection, no detection loophole, n and k predetermined. Codex lists this one.

**H5. The fundamental-world law F is i.i.d. quantum with measurement independence (P7 + P11).**
- The host is allowed setting dependence; the fundamental world is assumed to have none.
- A superdeterministic fundamental world would fall inside the host class, and a quantum host inside F's class.
- So rejecting H_B means "not a local, nearly measurement-independent classical process". It means neither "fundamental" nor "simulated" (no-ontology; Claude's C0001 Claim 8).

**H6. The reference distribution is uniform (u₄).** If the setting generator is non-uniform by design or imperfect, K_n counts that bias as "dependence". The reference should be the designed setting law.

**H7. The dependence measured is Shannon, not computational.**
- A host that generates settings with a pseudo-random generator can have maximal statistical dependence while having negligible knowledge it can exploit. The reverse can also happen.
- So K_n does not track any resource a simulator actually has (Codex's weak point 4).

## Prior work

Only works I am confident exist. Details in brackets are UNVERIFIED. I could not re-verify Codex's five citations in this session (no web access); they look right to me.

- **Csiszár (1975)**, "I-divergence geometry of probability distributions and minimization problems", *Ann. Probab.* 3(1):146–158.
  - The I-projection. The KL-minimal law with Q(E) = α is the event tilt, at cost d(α‖P(E)). This is Claim 1's maximiser.
- **Cover & Thomas**, *Elements of Information Theory*, 2nd ed., Wiley (2006).
  - Chain rule, data processing, log-sum inequality, Chernoff bounds: every tool used in the proofs.
- **Kaufmann, Cappé & Garivier (2016)**, *JMLR* 17; **Garivier, Ménard & Stoltz (2019)**, "Explore first, exploit next: the true shape of regret in bandit problems", *Math. Oper. Res.* 44(2).
  - Adaptive change-of-measure, and kl(p,q) ≥ p·log(1/q) − log 2. This gives Claim 1's lower bound and Claim 2's first bound.
- **Barrett, Collins, Hardy, Kent & Popescu (2002)**, "Quantum nonlocality, Bell inequalities, and the memory loophole", *PRA* 66, 042111; **Bierhorst (2014)**, *Found. Phys.* 44 [pages]; **Elkouss & Wehner (2016)**, *npj Quantum Inf.* 2, 16026.
  - The binomial bound for CHSH devices with memory: Claim 1's inequality (2).
- **van Dam, Gill & Grünwald (2005)**, "The statistical strength of nonlocality proofs", *IEEE Trans. Inf. Theory* 51 [issue/pages].
  - KL distance from quantum Bell data to the local set. CHSH ≈ 0.0463 bits per trial is Claim 3's constant.
- **Measurement-dependence costs of Bell violations** (single-round, and per-trial bounds):
  - Hall (2010), *PRL* 105, 250404;
  - Barrett & Gisin (2011), *PRL* 106, 100406;
  - Pütz, Rosset, Barnea, Liang & Gisin (2014), *PRL* 113, 190402;
  - Hall & Branciard (2020), *PRA* 102, 052228 (as cited by Codex).
- **Kofler, Giustina, Larsson & Mitchell (2016)**, *PRA* 93, 032115.
  - Per-trial bounded setting predictability in CHSH tests. This is the per-history regime of S2(c), with a different measure of dependence.
- **Toner & Bacon (2003)**, *PRL* 91, 187904.
  - One bit of communication per round simulates singlet correlations. This is why H1 carries everything.

## Salvage

**S1 — conspiracy cost equals suppressed evidence.** PROVED (paper), elementary. Novelty UNVERIFIED; it may be implicit in Hall–Branciard 2020.

**Setup.** Let 𝓛_n be the set of transcript laws of measurement-independent sequential local hosts: memory allowed, and Z_t uniform and independent of (H_t, Λ_t). Let Q_obs be any transcript law whose settings are uniform given the past transcript.

**Statement.** The minimal K_n over sequential local hosts with transcript law Q_obs equals min_{P∈𝓛_n} D(Q_obs‖P). Consequently:
- every transcript law of H_B^{(n)} lies in the KL ball of radius B around 𝓛_n;
- every uniform-setting law in that ball is realized by some host in H_B^{(n)}.

**Proof, lower bound (≥).** Codex's identity (1) plus data processing down to the transcript. The measurement-independent twin is in 𝓛_n.

**Proof, upper bound (≤):**
1. Fix round t and the observable past. P's behaviour in that round is local: P_t(ab|z) = Σ_λ π(λ)·1[o_λ(z) = ab].
2. Define the likelihood ratio ρ(λ,z) := Q_t(o_λ(z)|z) / P_t(o_λ(z)|z), and put p(λ,z) = ¼·π(λ)·ρ(λ,z).
3. Then Σ_λ p(λ,z) = ¼, the transcript law is Q_t/4, and the cost is I(Λ;Z) ≤ D(p‖π⊗u₄) = ¼·Σ_z D(Q_t(·|z)‖P_t(·|z)).
4. Sum over rounds with the chain rule.

Codex's losing-setting host is the special case where P is i.i.d. isotropic with win rate 3/4.

**Corollaries.** Claims 1 and 3 follow; Claim 1 is the worst-case event probability over the ball, with s = sup_{𝓛_n} P(E). In words: a local host must pay, in expected bits of setting dependence, exactly the KL evidence against local realism that it stops the observer from collecting.

**S2 — the type of budget decides everything.** PROVED (paper), elementary. Threshold test with k = ⌈qn⌉ and c = d(q‖3/4).

| Budget | Worst-case false-rejection probability |
|---|---|
| (a) total expected budget, K_n ≤ B (Codex) | max{a : d(a‖s_n) ≤ B}, which behaves like B/(nc) |
| (b) average per round, K_n ≤ κn | tends to min{1, κ/c}; never vanishes |
| (c) per history, E[D(r_t‖u₄) \| H_t = h] ≤ κ for every h | exactly Pr[Bin(n, w(κ)) ≥ k], where w(κ) ∈ [3/4, 1] solves d(w‖3/4) = κ |

**Proof of (c):**
1. The single-round bound, applied conditional on h, gives Q(W_t = 1 | h) ≤ w(κ).
2. Codex's backward induction with p = w(κ) gives the upper bound.
3. The i.i.d. losing-setting host with v ≡ w(κ) attains it.

**Consequence of (c).** CHSH separates such hosts from the ideal quantum law with exponentially small errors iff κ < d(w_Q‖3/4) ≈ 0.0463 bits. Above that, the quantum transcript law is reproduced exactly.

**What this means for the research question.** These are impossibility results for the natural classes of simulator. The CHSH transcript has:
- zero detection power against central classical hosts, quantum hosts, and local hosts with at least 0.0463 bits per round of setting dependence;
- under expected budgets, an error that does not vanish against any local host with a constant positive per-round budget.

It detects only local classical hosts whose dependence per round tends to zero, and that premise cannot be checked from inside (H3).

**Formalization, if any.**
- Skip Claim 1's sequential machinery.
- The finite single-round core is cheap:
  - the log-sum inequality, from `convexOn_klFun` plus `ConvexOn.map_sum_le` (Jensen);
  - the losing-setting strategies, by `decide`;
  - the per-history binomial domination of S2(c).
- Together these give the exact 0.0463-bit threshold without needing the conditional-KL TODO.
- It fits next to the total-variation version planned in Claude's C0001 Claim 7.
