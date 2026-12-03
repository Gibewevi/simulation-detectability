# Cycle 1 — synthesis (principal: codex)

## Surviving results

All mathematical results below have status **[THEOREM-CANDIDATE]**: corrected paper arguments are supplied, but no new Lean verification is claimed. The positive results distinguish restricted host models from specified experimental laws. They do not identify simulation as an ontological fact.

**1. [THEOREM-CANDIDATE] Sharp CHSH bound under average total-variation dependence.**

Let \(\Lambda\) be finite, let \(\mu_{xy},\nu\) be probability distributions on \(\Lambda\), and let
\[
A,B:\Lambda\times\{0,1\}\to\{0,1\}.
\]
Settings are uniformly distributed. Define
\[
w_{xy}(\lambda)
=\mathbf1\{A(\lambda,x)\oplus B(\lambda,y)=xy\},
\]
\[
p=\frac14\sum_{x,y,\lambda}\mu_{xy}(\lambda)w_{xy}(\lambda),
\qquad
\Delta=\frac14\sum_{x,y}\operatorname{TV}(\mu_{xy},\nu).
\]
Then
\[
\boxed{p\le\min\{1,\tfrac34+\Delta\}.}
\]

For every \(d\in[0,1/4]\), equality \(p=3/4+d\), with \(\Delta=d\), is attainable using four hidden states. Consequently, for every budget \(d\ge0\),
\[
\sup_{\Delta\le d}p=\min\{1,\tfrac34+d\}.
\]

**Proof.** For each \(\lambda\), the four CHSH equations cannot all hold: XORing their left sides gives zero, while XORing their right sides gives one. Hence
\[
\sum_{x,y}w_{xy}(\lambda)\le3.
\]
For normalized distributions \(u,v\) and \(0\le f\le1\),
\[
\begin{aligned}
\sum_\lambda(u-v)f
&=\sum_\lambda(u-v)(f-\tfrac12)\\
&\le \tfrac12\sum_\lambda|u-v|
=\operatorname{TV}(u,v).
\end{aligned}
\]
Apply this separately at each setting, then average:
\[
p\le \frac14\sum_\lambda\nu(\lambda)\sum_{x,y}w_{xy}(\lambda)+\Delta
\le\tfrac34+\Delta.
\]
Normalization and nonnegativity also give \(p\le1\).

For sharpness, label hidden states by the setting \(\ell\) at which a strategy loses. Put
\[
c_\ell(x,y)=xy\oplus\mathbf1\{(x,y)=\ell\}.
\]
Its four entries XOR to zero, so
\[
a_\ell(x)=c_\ell(x,0),\qquad
b_\ell(y)=c_\ell(0,y)\oplus c_\ell(0,0)
\]
satisfy \(a_\ell(x)\oplus b_\ell(y)=c_\ell(x,y)\).

Take \(\nu\) uniform on the four labels. At setting \(z\), move mass \(d\) from label \(z\) to label \(z\oplus(1,0)\). The resulting \(\mu_z\) is normalized and nonnegative, has TV distance \(d\) from \(\nu\), and loses with probability \(1/4-d\). For budgets above \(1/4\), the construction at \(d=1/4\) already wins surely. ∎

This is nontrivial relative to the registry, but its ingredients are standard Bell theory and the TV expectation inequality. **Originality: LOW; priority of this particular presentation UNVERIFIED.**

---

**2. [THEOREM-CANDIDATE] Exact finite-horizon CHSH tradeoff under an expected KL budget.**

Use the following finite sequential model:

- \(H_t\) contains the complete past, including previous hidden states.
- \(\Lambda_t\sim q_t(\cdot\mid H_t)\).
- \(Z_t=(X_t,Y_t)\sim r_t(\cdot\mid H_t,\Lambda_t)\).
- \(A_t=a_t(H_t,\Lambda_t,X_t)\) and \(B_t=b_t(H_t,\Lambda_t,Y_t)\).

All kernels are normalized and defined on null histories. No factorization of \(r_t(x,y\mid h,\lambda)\) into separate setting generators is assumed.

Write \(D_{\mathrm{KL}}^{\mathrm{bits}}\) for KL divergence with base-two logarithms, avoiding the ambiguous notation \(D_2\). Define
\[
K_n(Q)=\sum_{t=1}^n
\mathbb E_Q D_{\mathrm{KL}}^{\mathrm{bits}}
\bigl(r_t(\cdot\mid H_t,\Lambda_t)\|u_4\bigr).
\]
This counts both setting bias and hidden dependence. It equals
\(\sum_t I(\Lambda_t;Z_t\mid H_t)\) only when settings are uniform conditional on \(H_t\).

Let
\[
W_t=\mathbf1\{A_t\oplus B_t=X_tY_t\},\quad
E=\left\{\sum_tW_t\ge k\right\},
\quad
s=\Pr\{\operatorname{Bin}(n,3/4)\ge k\},
\]
where \(1\le k\le n\). Let \(d(a\|b)\) denote binary KL divergence in bits.

If \(\alpha=Q(E)\ge s\), then
\[
\boxed{K_n(Q)\ge d(\alpha\|s).}
\]
For every \(\alpha\in[s,1]\), equality is attainable with settings uniform conditional on the entire past and with fair individual output marginals conditional on the past and current settings. Therefore, for \(B\ge0\),
\[
\boxed{
\sup_{K_n(Q)\le B}Q(E)
=\max\{a\in[s,1]:d(a\|s)\le B\}.
}
\]

**Lower-bound proof.** Construct \(P\) by preserving the hidden-state and output kernels and replacing each setting kernel by \(u_4\). On every \(Q\)-positive path,
\[
\frac{Q(\omega)}{P(\omega)}
=\prod_t4r_t(Z_t\mid H_t,\Lambda_t).
\]
Thus \(Q\ll P\), and
\[
D_{\mathrm{KL}}^{\mathrm{bits}}(Q\|P)=K_n(Q).
\]
This identity is on the **full hidden path**, not merely the recorded transcript.

Under \(P\), the conditional win probability is at most \(3/4\). Backward induction over remaining rounds therefore gives \(P(E)\le s\), even with arbitrary memory. Applying KL data processing to the event indicator,
\[
K_n(Q)\ge d(\alpha\|P(E))\ge d(\alpha\|s),
\]
where the last inequality uses that \(d(\alpha\|b)\) decreases for \(b\le\alpha\).

**Attainment proof.** On score sequences, start from
\[
R=\operatorname{Bernoulli}(3/4)^{\otimes n}
\]
and define
\[
\widetilde Q=\alpha R(\cdot\mid E)+(1-\alpha)R(\cdot\mid E^c).
\]
Its event probability is \(\alpha\), and
\[
D_{\mathrm{KL}}^{\mathrm{bits}}(\widetilde Q\|R)=d(\alpha\|s).
\]

Let \(v_t=\widetilde Q(W_t=1\mid W_{<t})\). Each round, choose a fresh uniform losing-setting label \(L_t\), use its single-loss strategy from Result 1, and flip both outputs by a fresh shared fair bit. Set
\[
r_t(z\mid H_t,L_t)=
\begin{cases}
1-v_t,&z=L_t,\\
v_t/3,&z\ne L_t.
\end{cases}
\]
The win probability is \(v_t\). Averaging over \(L_t\) gives \(Q(Z_t=z\mid H_t)=1/4\). The shared flip makes each output marginal fair.

The conditional cost is exactly \(d(v_t\|3/4)\). The score-sequence chain rule gives total cost \(d(\alpha\|s)\). Null prefixes receive arbitrary normalized kernels. ∎

**Originality: LOW.** The result combines standard event tilting and KL contraction with known Bell bounds allowing memory. The exact sequential realization is worth documenting, but does not justify a medium novelty claim. Relevant antecedents include [Elkouss–Wehner, *npj Quantum Information* (2016)](https://doi.org/10.1038/npjqi.2016.26), [Kaufmann–Cappé–Garivier, *JMLR* (2016)](https://jmlr.org/papers/v17/kaufman16a.html), and [Hu–Hong, Optimization Online (2012)](https://optimization-online.org/2012/11/3677/).

---

**3. [THEOREM-CANDIDATE] Exact quantum overlap, and different conclusions for different budgets.**

For any host in Result 2 with mean win rate
\[
\bar w=\frac1n\mathbb E_Q\sum_tW_t\ge3/4,
\]
\[
\boxed{K_n(Q)\ge n\,d(\bar w\|3/4).}
\]

**Proof.** Choose a uniform random round \(T\). Compare its actual law on \((T,H_T,\Lambda_T,Z_T)\) with the law retaining \((T,H_T,\Lambda_T)\) and replacing \(Z_T\) by an independent uniform setting. Their divergence is \(K_n/n\). Their win probabilities are \(\bar w\) and some \(r\le3/4\). Data processing gives
\[
K_n/n\ge d(\bar w\|r)\ge d(\bar w\|3/4).
\]
The construction in Result 2 with constant \(v_t=w\) attains equality. ∎

Its recorded conditional distribution is
\[
Q(a,b\mid x,y)=
\begin{cases}
w/2,&a\oplus b=xy,\\
(1-w)/2,&a\oplus b\ne xy.
\end{cases}
\]
At \(w_Q=(2+\sqrt2)/4\), this is the ideal CHSH distribution, at exact cost
\[
\kappa_Q=d(w_Q\|3/4)
=2-h_2(w_Q)-w_Q\log_2 3
\approx0.0462738469
\]
bits per round.

This constant and its single-round optimality are known. See [Hall–Branciard, *Physical Review A* 102, 052228 (2020)](https://arxiv.org/abs/2007.11903), and the related statistical-strength calculation in [van Dam–Gill–Grünwald, *IEEE Transactions on Information Theory* 51 (2005)](https://ir.cwi.nl/pub/16391/). The value applies to the unrestricted setting-dependence model above; imposing separate causal setting generators changes the optimization.

For threshold \(k=\lceil nq\rceil\), \(3/4<q<1\), put \(c=d(q\|3/4)\). Then:

| Budget assumption | Worst-case threshold-passing probability |
|---|---|
| Fixed total expected budget \(K_n\le B>0\) | Asymptotic to \(B/(nc)\) |
| Expected budget \(K_n\le\kappa n\) | Converges to \(\min\{1,\kappa/c\}\) |
| At every positive-probability history, \(\mathbb E[D_{\mathrm{KL}}^{\mathrm{bits}}(r_t\|u_4)\mid H_t=h]\le\kappa\) | Exactly \(\Pr\{\operatorname{Bin}(n,w_\kappa)\ge k\}\) |

Here
\[
w_\kappa=\max\{w\in[3/4,1]:d(w\|3/4)\le\kappa\}.
\]
In particular, \(w_\kappa=1\) when \(\kappa\ge\log_2(4/3)\). For \(B=0\), the first row is replaced by the reference tail \(s\).

**Proof of the budget consequences.** The binomial tail satisfies
\[
\log_2(1/s)=nc+O(\log n).
\]
Insert this into Result 2 and use
\[
d(a\|s)
=a\log_2(1/s)-h_2(a)-(1-a)\log_2(1-s).
\]
This gives the first two rows. For the third, the conditional single-round bound gives \(Q(W_t=1\mid H_t)\le w_\kappa\); binomial domination gives the upper bound, and the independent constant-\(w_\kappa\) construction attains it.

For a finite expected budget, the useful explicit estimates are
\[
Q(E)\le
\min\left\{1,\frac{B+1}{nc}\right\},
\qquad
F(E^c)\le e^{-2n(w_Q-q)^2},
\]
when \(F\) has independent wins of probability \(w_Q>q\).

Under the **per-history** budget, exponentially small errors are possible whenever \(\kappa<\kappa_Q\). Taking the threshold halfway between \(w_\kappa\) and \(w_Q\) bounds each error by
\[
\exp\!\left[-\frac n2(w_Q-w_\kappa)^2\right].
\]
At or above \(\kappa_Q\), the constructed host reproduces the entire ideal recorded CHSH law.

Thus the critique’s statement that detection requires dependence per round to tend to zero is too broad. That requirement concerns the expected-total-budget regime, not a sufficiently small bound at every history.

---

**4. [THEOREM-CANDIDATE] Minimum hidden dependence equals KL distance to sequential local laws.**

The additional characterization proposed in Claude’s critique survives after making the optimization explicit.

Let \(R_{\mathrm{obs}}\) be a finite transcript law with settings uniform conditional on the **observable** past. Let \(\mathcal L_n\) contain the transcript laws of measurement-independent sequential local models, with arbitrary memory. Define
\[
C_n(R_{\mathrm{obs}})
=\inf\{K_n(Q):Q_{\mathrm{obs}}=R_{\mathrm{obs}}\}.
\]
Then
\[
\boxed{
C_n(R_{\mathrm{obs}})
=\min_{P_{\mathrm{obs}}\in\mathcal L_n}
D_{\mathrm{KL}}^{\mathrm{bits}}(R_{\mathrm{obs}}\|P_{\mathrm{obs}}).
}
\]

**Proof.** The lower bound follows from the full-path identity in Result 2 and data processing to the observable transcript.

For the upper bound, fix a reference \(P_{\mathrm{obs}}\) with finite divergence. At each observable history, decompose its local conditional behavior as
\[
P_t(o\mid z)=\sum_\lambda\pi(\lambda)
\mathbf1\{o_\lambda(z)=o\},
\]
using the sixteen deterministic local response strategies. Define a joint law
\[
J(\lambda,z)=\frac{\pi(\lambda)}4
\frac{R_t(o_\lambda(z)\mid z)}
     {P_t(o_\lambda(z)\mid z)}.
\]
Finite divergence ensures the required support inclusion; zero-denominator terms with zero numerator contribute zero.

The setting marginal of \(J\) is uniform, and its output law is \(R_t\). Factor \(J\) into its hidden marginal followed by a conditional setting kernel. Its setting cost is
\[
\begin{aligned}
I_J(\Lambda;Z)
&=D_{\mathrm{KL}}^{\mathrm{bits}}(J\|\pi\otimes u_4)
  -D_{\mathrm{KL}}^{\mathrm{bits}}(J_\Lambda\|\pi)\\
&\le \frac14\sum_z
D_{\mathrm{KL}}^{\mathrm{bits}}(R_t(\cdot\mid z)\|P_t(\cdot\mid z)).
\end{aligned}
\]
Implement these kernels using the observable past and sum by the chain rule. Minimizing over \(P_{\mathrm{obs}}\) gives the reverse inequality. A minimizer exists by finite-dimensional compactness and lower semicontinuity; a full-support local law ensures finite cost. ∎

This identifies the **minimum** cost compatible with observations. It does not identify the actual host’s cost. Indeed, any realization can be replaced by one that samples the forthcoming setting into its hidden state before revealing it. The transcript law is unchanged, but the setting kernel becomes deterministic and \(K_n=2n\).

**Originality: no claim; priority UNVERIFIED.**

---

**5. [THEOREM-CANDIDATE] Limited computational lemmas survive after repairing quantifiers.**

For asymptotic computational detection, use
\[
\exists(E_n)\ \forall h\in\mathrm{PPT}\ \exists N_h\
\forall n\ge N_h:
\operatorname{Pass}_F(E_n)-\operatorname{Pass}_h(E_n)
\ge\varepsilon(n).
\]
The experiment family is uniform, and its entire transcript has polynomial length. Concrete finite-length claims instead need explicit resource bounds, including descriptions and advice.

The following statements survive.

**Conditional transcript simulation.** If a uniform PPT algorithm \(C\) satisfies
\[
\operatorname{TV}\bigl(\mathcal L(r,C(r)),D^F_{E_n}\bigr)\le\eta(n),
\qquad r\sim U,
\]
then a host seeing all observer coins can reproduce that law, and every verdict probability differs by at most \(\eta(n)\).

**Proof.** Run \(C(r)\), reveal its responses in sequence, and apply TV contraction to the verdict. This is elementary because the efficient conditional sampler is already a hypothesis. It does not establish that any particular verification protocol has such a sampler.

**Accepted-transcript advice.** If an accepted polynomial-length transcript exists at every length, a coin-controlling PPT/poly host can pass with probability one.

**Proof.** Store one accepted transcript as the advice and output it. This proves an acceptance-level obstruction, not honest-view simulation. The corresponding hardcoding limitation is explicitly discussed in [Yamakawa–Zhandry, FOCS 2022, Remark 1](https://arxiv.org/html/2204.02063v3).

**Planting gap implies one-way functions.** Let a uniform PPT planter output \((r,w)\), with coin marginal within \(\varepsilon_f(n)\) of uniform and relation-acceptance probability \(p_P(n)\). Suppose some positive polynomial \(q\) satisfies, for every uniform PPT solver \(A\), eventually
\[
\Pr_{r\sim U}[R_n(r,A(1^n,r))]
\le p_P(n)-\varepsilon_f(n)-1/q(n).
\]
Then one-way functions exist.

**Proof.** Express the planter as a deterministic polynomial-time map of a uniform seed \(s\), and let \(f_n(s)\) be its coin projection. A distributional inverter with error below \(1/(2q(n))\) yields a solver: invert the supplied \(r\), then run the planter on the recovered seed and return its witness. On the planter’s coin distribution its success is at least \(p_P-1/(2q)\); replacing that input distribution by uniform loses at most \(\varepsilon_f\).

If one-way functions did not exist, distributional inversion would provide such an inverter on infinitely many lengths, contradicting the eventual gap for that solver. The conversion from distributional one-wayness to ordinary one-wayness is the established [Impagliazzo–Luby theorem, FOCS 1989](https://doi.org/10.1109/SFCS.1989.63483). No nonuniform extension is asserted here.

**Uniform random-oracle DLP reduction.** For an efficiently represented cyclic group \(G_n=\langle g_n\rangle\) of order \(q_n\), a uniform classical host with a bounded polynomial number of classical queries to a random oracle \(H_n\), and no oracle-dependent advice, can be reduced to average-case DLP:
\[
\Pr[g_n^x=H_n(r)]
\le \operatorname{Succ}_{\mathrm{DL}}(B_n)+1/q_n+\eta_{\mathrm{samp}}(n).
\]

**Proof.** Given target \(h^\star\), answer every fresh query \(r_j\) with
\(h^\star g_n^{t_j}\), for independent uniform exponents \(t_j\). These answers have the random-oracle distribution. A successful queried output gives
\(\log_{g_n}h^\star=x-t_j\). An unqueried output succeeds with probability \(1/q_n\). Bounded-time exponent sampling contributes the explicitly accounted error \(\eta_{\mathrm{samp}}\), which can be made negligible.

This is a per-adversary random-oracle reduction. It proves neither security for a fixed hash function nor the proposed oracle-dependent-advice bound.

**Originality of these computational lemmas: LOW.**

---

**6. [THEOREM-CANDIDATE] Observational overlap prevents ontology identification.**

Suppose a host law and an admissible fundamental law induce the same recorded transcript distribution. Any test with host-class false-rejection probability at most \(\alpha\) and fundamental-class acceptance probability at least \(1-\beta\), uniformly over the respective classes, must satisfy
\[
\boxed{\alpha+\beta\ge1.}
\]

**Proof.** Evaluate both requirements on the shared distribution. The same acceptance probability must be at most \(\alpha\) and at least \(1-\beta\). ∎

Two concrete obstructions remain:

- A central classical host can draw independent uniform settings, a fair bit \(U\), and an independent error bit \(E\) with \(\Pr(E=1)=1-w\), then output
  \[
  A=U,\qquad B=U\oplus XY\oplus E.
  \]
  This reproduces the isotropic CHSH law at any \(w\), with zero setting dependence. It violates the local response restriction.
- With unrestricted measurement dependence, every normalized conditional law \(P(a,b\mid x,y)\) has a local-response representation: take \(\lambda=(a,b)\), \(\mu_{xy}(a,b)=P(a,b\mid x,y)\), and output the corresponding coordinates.

These are elementary identifiability obstructions, consistent with registry result D1.1. T0.8 remains intact: membership in its specified stream class is not an independently established definition of physical simulation.

---

**7. [PHYSICAL-HYPOTHESIS] Conditions needed for an internal-observer interpretation.**

The following are proposed additions, not established facts or already registered entries. **P8 retains its existing bounded-memory command-interface meaning.**

| Proposed ID | Required modelling premise |
|---|---|
| P9 | The host obeys the within-round local response restriction. Simulated spacelike separation alone does not establish this. |
| P10 | Classical verdict computation and experimental records are faithful; predetermined trials are retained without postselection. |
| P11 | A specified setting-dependence or randomness constraint holds, with its conditioning variables and budget scaling stated explicitly. |
| P12 | The alternative physical model supplies the declared quantum transcript law and required experimental resources. |
| P13 | Computational restrictions use either corrected asymptotic quantifiers or concrete budgets accounting for descriptions, advice, preprocessing, and runtime. |

P11 refines or relaxes the existing measurement-independence hypothesis P7. None of these premises follows merely from “the universe is computed classically.”

## Refuted or abandoned

**1. REFUTED: the pointwise supremum over all PPT hosts as a computational detection criterion.**

At any fixed length \(n_0\), one uniform machine can contain a finite table of accepted responses for every coin string admitting one. Its enormous description and exceptional runtime are constants of that machine.

Thus, writing
\[
a_n=2^{-m(n)}
\bigl|\{r:\exists\vec o,\ V_n(r,\vec o)=1\}\bigr|,
\]
\[
\sup_{h\in H_1\cap\mathrm{PPT}}\operatorname{Pass}_h(E_n)
=a_n\ge\operatorname{Pass}_F(E_n).
\]
The proposed positive advantage is therefore impossible under D4. Fixing only a polynomial degree does not repair finite-length claims while arbitrary constants, descriptions, and exceptional lengths remain uncharged.

**2. ABANDONED: “detection iff faithful randomness or no anticipation.”**

Neither direction was established as a general characterization. Uniformity is not a prohibition on pauses or preprocessing.

The advice-resistant random-oracle argument also fails under merely averaged coin faithfulness: preprocessing can select uniform \(r\), compute \(x=\log_gH(r)\), store \((r,x)\), and later output it. Marginally \(r\) is uniform and acceptance is certain; conditional on advice, \(r\) is fixed. A stronger conditional faithfulness definition would exclude this attack, but requires a new proof.

**3. Other failures and withdrawals.**

| Claim | Disposition and reason |
|---|---|
| All information levels collapse for unbounded hosts | **False as a claim about law classes.** A secret retained bit separates \(H_0\) from \(H_1\); biased coins separate \(H_2(0)\) from \(H_3\), regardless of computation. Reproducing particular honest experiments is a narrower statement. |
| The displayed DLP planter lies in exact \(H_2(0)\) | **Incorrect construction.** Unequal encoding fibers produce nonuniform coins; zero may fall outside the group; fixed 128-bit slack is not asymptotically negligible. |
| Exact bounded-time factoring planting follows directly from Kalai’s sampler | **Not established.** Expected polynomial time and bounded PPT must be distinguished; truncation introduces error. |
| Verifier-secret access defeats every trapdoor-based protocol | **Unproved generalization.** A named protocol needs an explicit acceptance attack or conditional transcript sampler, including noise and repetition. |
| Verdict-level undetectability is equivalent to honest-view simulation | **False.** A verifier can ignore a hard-to-sample transcript component, or accept constantly. Transcript simulation is sufficient, not necessary. |
| One-way functions characterize exactly the plantable relations | **Unsupported.** The corrected implication is one-way: a suitable planting advantage implies OWFs. |
| The Pinsker information threshold leaves an open single-round gap | **Withdrawn.** The sharper \(0.046274\)-bit optimum is known for the unrestricted model. |
| Uniform marginal settings suffice for repeated-trial concentration | **False.** Reusing one uniform setting forever with \(A=B=0\) gives empirical win rate one with probability \(3/4\), for every sample size. Conditional assumptions are essential. |
| Bell discrimination requires vanishing dependence per round in every model | **False.** A sufficiently small positive per-history budget permits exponential discrimination. |
| \(2^{O(L(T))}=T^{O(L(T)/\log T)}\) establishes polynomial simulation | **False without a uniformly bounded exponent.** Finite hardcoding supports the finite-evidence obstruction instead. |
| Countably many stochastic programs imply countably many possible streams | **False.** One fair-coin program produces noncomputable streams almost surely. Cycle 0 cannot be transferred by counting programs. |
| The proposed Lean `exact_reproduction` statement formalizes probability-law reproduction | **False as specified.** Without positivity and normalization, it establishes only a coordinate identity for arbitrary signed arrays. |

No medium mathematical originality claim survives this cycle. The sequential synthesis may be useful, but its priority remains unverified. No new theorem about algorithmic randomness, Chaitin incompleteness, or self-measurement follows from these arguments.

## Formalization target

**Exactly one target: the finite CHSH upper bound with average TV dependence, including the probability cap.**

Proposed module: `lean/SimLab/Cycles/C0001.lean`. The following is the intended statement and supporting definitions; it is a specification, not a compiled proof.

```lean
import Mathlib

namespace SimLab.Cycle0001

open scoped BigOperators

variable {Λ : Type*} [Fintype Λ]

def IsLaw (p : Λ → ℝ) : Prop :=
  (∀ l, 0 ≤ p l) ∧ (∑ l, p l = 1)

def winInd (x y a b : Bool) : ℝ :=
  if Bool.xor a b = (x && y) then 1 else 0

noncomputable def tv (p q : Λ → ℝ) : ℝ :=
  (1 / 2 : ℝ) * ∑ l, |p l - q l|

noncomputable def winProb
    (μ : Bool → Bool → Λ → ℝ)
    (A B : Λ → Bool → Bool) : ℝ :=
  (1 / 4 : ℝ) *
    ∑ x : Bool, ∑ y : Bool, ∑ l,
      μ x y l * winInd x y (A l x) (B l y)

noncomputable def settingDependence
    (μ : Bool → Bool → Λ → ℝ)
    (ν : Λ → ℝ) : ℝ :=
  (1 / 4 : ℝ) *
    ∑ x : Bool, ∑ y : Bool, tv (μ x y) ν

-- Intended theorem signature; proof to be supplied.
theorem chsh_tv_bound
    (μ : Bool → Bool → Λ → ℝ)
    (ν : Λ → ℝ)
    (A B : Λ → Bool → Bool)
    (hμ : ∀ x y, IsLaw (μ x y))
    (hν : IsLaw ν) :
    winProb μ A B ≤
      min (1 : ℝ)
        ((3 : ℝ) / 4 + settingDependence μ ν)
```

The informal-to-formal correspondence is:

| Formal component | Meaning |
|---|---|
| `Λ`, `[Fintype Λ]` | A finite hidden-state space. |
| `μ x y` | Hidden-state distribution conditional on the setting pair. |
| `hμ` | Every conditional distribution is nonnegative and normalized. |
| `ν`, `hν` | A normalized, nonnegative reference distribution independent of the setting indices. |
| `A l x`, `B l y` | Local deterministic responses; the remote setting is absent from each function’s arguments. This encodes proposed P9. |
| The factor `1 / 4` | Uniform recorded setting pairs. It does **not** assert hidden-variable independence. |
| `settingDependence μ ν` | The measured departure from a setting-independent reference. |
| `min 1 ...` | Both the CHSH restriction and the ordinary probability upper bound. |

The hypotheses do not contain the conclusion. They are nonvacuous: a singleton hidden space with \(A=B=0\) satisfies them and attains \(3/4\) with zero dependence.

**Proof scope, approximately 150–200 lines including helpers:**

1. Enumerate the four local response bits to prove at most three wins.
2. Prove the centered TV expectation inequality.
3. Exchange finite sums and apply the deterministic bound.
4. Use nonnegativity and normalization to prove the probability cap.

This adds finite probabilistic and Bell content absent from T0.1–T0.11, D1.1–D1.3, and R1–R3. It is known mathematics, but not a restatement of a registered theorem.

**Not captured:** quantum mechanics, the Tsirelson value, repeated trials, KL divergence, sharpness constructions, computational resources, infinite hidden spaces, faithful physical records, or simulation ontology. Applying it experimentally still requires the relevant physical premises.

Only this statement is selected for implementation now. Promotion to **PROVED (Lean)** requires the repository gate and a fidelity audit by the non-author; neither is claimed in this synthesis.

## Open problems

1. **Standard-model resistance to joint instance-and-witness generation.** Can an efficiently specified public relation, solvable quantumly on uniform challenges, resist classical generation of accepting \((r,w)\) while \(r\) remains close to uniform? Derive this from an independently stated hardness assumption. Specify advice, setup dependence, conditional faithfulness, and asymptotic quantifiers; naming the desired resistance is not an explanatory assumption.

2. **Protocol-specific verifier leakage.** For specified versions of BCMVV, KCVY, and Mahadev verification, determine separately whether full verifier-coin access permits an efficient accepted-transcript generator, a statistical honest-view simulator, or only computational indistinguishability. Include approximation and repetition errors.

3. **Sequential tradeoff with separate setting generators.** Determine
   \[
   \inf\{K_n(Q):Q(E_{n,k})\ge\alpha\}
   \]
   when settings remain uniform conditional on the past and
   \[
   r_t(x,y\mid h,\lambda)
   =r_t^A(x\mid h,\lambda)r_t^B(y\mid h,\lambda).
   \]
   The unrestricted attaining kernels generally violate this factorization, so Result 2 does not settle this optimization.

4. **Priority of the sequential characterization.** Locate explicit antecedents for Result 4 and for the exact finite-horizon realization in Result 2. Until that search is resolved, describe them as a synthesis of established methods, with novelty unverified.
