# Cycle 2 — independent exploration by codex

## Direction

**Separate setting generators: exact sequential optimization and the limits of every transcript-based test.**

I select task 2 in [NEXT_TASKS.md](/NEXT_TASKS.md). The target is stronger than a one-round Bell bound: characterize how a host with memory should allocate an **expected total dependence budget**, and determine when an internal observer can distinguish that host class from a specified independent quantum transcript law.

The literature check changes what merits a claim. Hall–Branciard already study the required conditional-product setting model and its one-round information cost. Pope–Kay study correlated attacks across multiple runs, with a different dependence constraint. Neither source supplies the expected-budget sequential optimization below. [Hall–Branciard (2020)](https://arxiv.org/abs/2007.11903), [Pope–Kay (2013)](https://arxiv.org/abs/1304.4904).

The main proposed conclusion is adversarial:

> Separate setting generators increase the information cost of imitation, but a positive linear **expected** budget still prevents uniformly consistent discrimination. A host can spend its budget reproducing the complete target law on a randomly selected fraction of runs.

The exact finite-horizon characterization and the sharp testing constants are the proposed contributions. They remain theorem candidates, pending cross-audit and formalization.

## Definitions

All logarithms and divergences are in bits. Write
\[
p=\frac34,\qquad
h_2(u)=-u\log_2u-(1-u)\log_2(1-u),
\]
with the usual continuous endpoint conventions, and let \(d(u\|v)\) denote binary KL divergence.

**Sequential host model.** In round \(t\):

1. \(H_t\) contains the complete past, including earlier hidden states.
2. A finite hidden variable \(\Lambda_t\) is drawn.
3. Settings satisfy
   \[
   r_t(x,y\mid h,\lambda)
   =r_t^A(x\mid h,\lambda)r_t^B(y\mid h,\lambda),
   \qquad
   Q(X_t=x,Y_t=y\mid H_t=h)=\frac14.
   \]
4. Outputs have local deterministic forms
   \[
   A_t=A_t(h,\lambda,X_t),\qquad
   B_t=B_t(h,\lambda,Y_t).
   \]

Conditions apply at positive-probability histories; kernels are also defined on null histories. Arbitrary common past information and fresh randomness are allowed.

Define
\[
W_t=\mathbf1\{A_t\oplus B_t=X_tY_t\},\qquad S_n=\sum_{t=1}^nW_t,
\]
and
\[
K_n(Q)=\sum_{t=1}^n
\mathbb E_Q D\!\left(r_t(\cdot\mid H_t,\Lambda_t)\middle\|u_4\right).
\]
Under the stated conditional uniformity,
\[
K_n(Q)=\sum_t I_Q(\Lambda_t;X_t,Y_t\mid H_t).
\]

Let \(\mathcal H_n(B)\) be the observable transcript laws possessing such a realization with \(K_n\le B\). These are **horizon-\(n\) classes**; different horizons may use different hosts.

**One-round causal cost.** Define the compact set
\[
\Gamma=
\left\{
\left(1-uv,\;2-h_2(u)-h_2(v)\right):
0\le u,v\le\frac12
\right\}.
\]
For \(q\in[p,1]\), let
\[
g(q)=\min\{c:(q,c)\in\operatorname{conv}\Gamma\},
\qquad
f(q)=g(\max\{q,p\})\quad(0\le q\le1).
\]

This variational definition incorporates random mixtures of setting biases. It does **not** assume that equal biases are always optimal.

**Finite threshold cost.** For \(1\le k\le n\) and \(0\le\alpha\le1\),
\[
C_{n,k}(\alpha)
=\inf\{K_n(Q):Q(S_n\ge k)\ge\alpha\}.
\]

**Specified alternative.** For \(p<w<1\), define the isotropic one-round transcript law
\[
R_w(x,y,a,b)=
\begin{cases}
w/8,&a\oplus b=xy,\\
(1-w)/8,&a\oplus b\ne xy.
\end{cases}
\]
The alternative is \(R_w^{\otimes n}\). The ideal quantum CHSH experiment corresponds to
\[
w=w_Q=\frac{2+\sqrt2}{4}.
\]

An observer sees only \((X_t,Y_t,A_t,B_t)_{t\le n}\). A randomized test \(\phi\in[0,1]\) declares the alternative with probability \(\phi\). Define its minimax total error by
\[
\rho_n(B;w)=
\inf_\phi\left[
\sup_{Q\in\mathcal H_n(B)}\mathbb E_Q\phi
+\mathbb E_{R_w^{\otimes n}}(1-\phi)
\right].
\]

## Claims

**1. [THEOREM-CANDIDATE] Exact one-round reduction and a quantitative product obstruction.**

The function \(g\) is continuous, convex and nondecreasing, with
\[
g(p)=0,\qquad g(1)=1.
\]
Every admissible one-round model with winning probability \(v\) has cost at least \(f(v)\).

For every \(q\in[p,1]\), the complete law \(R_q\) is attainable at cost exactly \(g(q)\). Moreover,
\[
\boxed{
g(q)\ge d(q\|p)+\beta(q-p)^2,
\qquad
\beta=\frac{8}{81\ln2}.
}
\tag{1}
\]
Consequently, the minimum cost of exactly reproducing \(R_w^{\otimes n}\) is
\[
\boxed{ng(w).}
\tag{2}
\]

The one-round optimization and qualitative causal/unrestricted separation are known. Equation (1) is an explicit auxiliary estimate; no priority claim is made for its constant.

**2. [THEOREM-CANDIDATE] Exact finite-horizon optimization, with strict separation from unrestricted event tilting.**

For \(\eta\ge0\), define
\[
V^\eta_0(s)=-\eta\,\mathbf1_{\{s\ge k\}},
\]
\[
V^\eta_{m+1}(s)=
\min_{q\in[p,1]}
\left[
g(q)+(1-q)V^\eta_m(s)+qV^\eta_m(s+1)
\right].
\]
Then
\[
\boxed{
C_{n,k}(\alpha)=
\sup_{\eta\ge0}\{\eta\alpha+V^\eta_n(0)\}.
}
\tag{3}
\]
The primal optimum is attained by a finite hidden-state construction. At \(\alpha=1\), the dual supremum need not have a finite maximizing multiplier.

Let
\[
s_{n,k}=\Pr\{\operatorname{Bin}(n,p)\ge k\}.
\]
For \(\alpha>s_{n,k}\),
\[
\boxed{
C_{n,k}(\alpha)\ge
d(\alpha\|s_{n,k})
+\frac{\beta}{n}(\alpha-s_{n,k})^2
>d(\alpha\|s_{n,k}).
}
\tag{4}
\]
For \(\alpha\le s_{n,k}\), the cost is zero.

Thus the unrestricted event-tilting value from [Cycle 1](/research/cycles/C0001/synthesis.md) cannot remain exact under conditional-product settings.

**3. [THEOREM-CANDIDATE] Sharp asymptotic minimax detectability.**

For \(B\ge0\) and \(0<2\varepsilon<w-p\),
\[
\boxed{
\min\!\left\{1,\frac{B}{ng(w)}\right\}
\le \rho_n(B;w)
\le
\min\!\left\{
1,\frac{B}{ng(w-2\varepsilon)}
+2e^{-2n\varepsilon^2}
\right\}.
}
\tag{5}
\]

In particular:

- For fixed \(B>0\),
  \[
  \rho_n(B;w)\sim\frac{B}{ng(w)}.
  \]
- If \(B_n/n\to\kappa\ge0\),
  \[
  \rho_n(B_n;w)\longrightarrow
  \min\{1,\kappa/g(w)\}.
  \]
- For arbitrary nonnegative budget sequences,
  \[
  \boxed{\rho_n(B_n;w)\to0\iff B_n=o(n).}
  \tag{6}
  \]
- If \(B\ge ng(w)\), then \(\rho_n(B;w)=1\) already at finite \(n\).

These statements concern **all tests of the specified transcript**, not merely tests based on the win count.

**4. [PHYSICAL-HYPOTHESIS] Application to an internal observer.**

The host obeys the stipulated response locality, conditional-product setting restriction and dependence budget; the observer’s records and verdict remain faithful; and the alternative produces the specified independent transcript law.

These are additional physical premises. They do not follow from classical computation or from the word “simulation.”

## Proofs

**Claim 1: reduction, attainment and product obstruction.**

Fix a hidden state. Let \(u,v\in[0,1/2]\) be the smaller probabilities of the two setting bits. The least probable setting pair has probability \(uv\).

Every deterministic local CHSH strategy loses somewhere. Therefore its winning probability is at most \(1-uv\). This upper bound is attainable: choose a local strategy losing only at the least probable setting pair. Its setting cost is
\[
D(r^A\otimes r^B\|u_4)=2-h_2(u)-h_2(v).
\]

Averaging over hidden states gives a point in \(\operatorname{conv}\Gamma\) for the corresponding maximum achievable win rate. Convexity and monotonicity of \(g\) therefore give the lower bound \(f(v)\) for the actual win rate.

Compactness follows from compactness of \(\Gamma\) and finite-dimensional convex-hull compactness. The lower boundary is convex. Since its minimum is \(g(p)=0\), it is nondecreasing. At \(q=1\), every contributing product law must assign zero mass to some setting pair, which costs at least one bit; the biases \(u=0,v=1/2\) attain this.

For attainment with uniform recorded settings, choose an optimizing mixture of bias pairs. For each component:

- Draw a uniformly random setting pair \(L\).
- Give \(X=L_x\) probability \(u\) and \(Y=L_y\) probability \(v\), independently conditional on \(L\).
- Use a local strategy whose unique losing pair is \(L\).
- Apply an independent shared fair flip to both outputs.

For every setting pair \(z\),
\[
\Pr(Z=z)=\frac14,\qquad
\Pr(Z=z,W=0)=\frac{uv}{4}.
\]
The shared flip splits each output-parity class equally. Hence the full observed law is \(R_{1-uv}\), and mixtures give \(R_q\).

Carathéodory’s theorem supplies at most three bias components, so at most \(3\cdot4\cdot2=24\) hidden states suffice.

For the quantitative gap, relabel the least probable cell of a product setting law as \(00\). Write its mass as \(t=1-q\), and the remaining masses as \(qw_1,qw_2,qw_3\), where \(w_1+w_2+w_3=1\). Product form implies
\[
(t/q)w_3=w_1w_2.
\]
For
\[
F(w)=(t/q)w_3-w_1w_2,
\]
we have
\[
F(w)=0,\qquad
F(1/3,1/3,1/3)=-\frac{4(q-p)}{9q}.
\]
Furthermore,
\[
F(w)-F(\mathbf1/3)
=(t/q)(w_3-1/3)
-w_2(w_1-1/3)-\tfrac13(w_2-1/3).
\]
The coefficients have absolute value at most one, giving
\[
\|w-\mathbf1/3\|_1\ge\frac{4(q-p)}{9q}.
\]
KL decomposition and Pinsker’s inequality in bits yield
\[
\begin{aligned}
D(r\|u_4)-d(q\|p)
&=qD(w\|u_3)\\
&\ge\frac{q}{2\ln2}\|w-u_3\|_1^2\\
&\ge\frac{8(q-p)^2}{81q\ln2}\\
&\ge\beta(q-p)^2.
\end{aligned}
\]
The right side of (1) is convex, so the bound survives mixtures.

Finally, let
\[
v_t=\Pr(W_t=1\mid H_t).
\]
The conditional one-round result gives
\[
K_n\ge\sum_t\mathbb E f(v_t).
\]
If the observed law is \(R_w^{\otimes n}\), then \(\mathbb E v_t=w\). Jensen gives \(K_n\ge ng(w)\). Independent repetitions of the attaining construction give equality. ∎

**Claim 2: dynamic programming and the strict finite-horizon gap.**

First consider the penalized objective
\[
K_n-\eta\,Q(S_n\ge k).
\]
The terminal value is nonincreasing in the number of wins. Backward induction preserves this property.

At a history with current win count \(s\), let \(v\) be the next-round winning probability. The one-round lower bound gives continuation cost at least
\[
f(v)+(1-v)V^\eta_m(s)+vV^\eta_m(s+1).
\]
If \(v<p\), replacing \(v\) by \(p\) weakly decreases this expression: both have zero lower-bound cost, and a win cannot increase the continuation value. For every \(q\ge p\), the construction in Claim 1 attains cost \(g(q)\). This proves the Bellman recursion exactly, including against hosts with hidden memory.

To justify constrained optimization, use state masses \(m_{t,s}\) and outgoing win masses \(z_{t,s}\):
\[
m_{0,0}=1,\qquad
pm_{t,s}\le z_{t,s}\le m_{t,s},
\]
\[
m_{t+1,s}=m_{t,s}-z_{t,s}+z_{t,s-1},
\]
with nonnegative masses and out-of-range terms zero. Minimize
\[
\sum_{t=0}^{n-1}\sum_s
m_{t,s}g\!\left(\frac{z_{t,s}}{m_{t,s}}\right)
\]
subject to
\[
\sum_{s\ge k}m_{n,s}\ge\alpha.
\]
Zero-mass summands are zero.

This is a compact convex optimization problem: the objective uses the perspective of the convex function \(g\). It is attained and implemented by count-dependent controls \(q_{t,s}=z_{t,s}/m_{t,s}\).

For \(\alpha<1\), strict feasibility of the terminal constraint gives Lagrange duality. The endpoint \(\alpha=1\) follows by compactness and passage from \(\alpha\uparrow1\). The Bellman lower bound applies to every original host, while every canonical policy is an original host. This proves (3).

For (4), take an optimal canonical policy and let its terminal success probability be \(\tau\ge\alpha\). Its conditional win probabilities satisfy \(q_t\ge p\). Equation (1), the KL chain rule and event data processing give
\[
K_n\ge d(\tau\|s_{n,k})
+\beta\sum_t\mathbb E(q_t-p)^2.
\]

Couple its wins with independent baseline wins using independent uniform \(U_t\):
\[
W_t=\mathbf1\{U_t\le q_t\},\qquad
Z_t=\mathbf1\{U_t\le p\}.
\]
Then \(W_t\ge Z_t\) pathwise, so
\[
\tau-s_{n,k}\le\sum_t\mathbb E(q_t-p).
\]
Cauchy–Schwarz yields
\[
\sum_t\mathbb E(q_t-p)^2
\ge\frac{(\tau-s_{n,k})^2}{n}.
\]
Both resulting terms increase with \(\tau\ge\alpha>s_{n,k}\), proving (4). ∎

**Claim 3: matching bounds for arbitrary tests.**

For the lower bound, choose a hidden initial flag and generate
\[
Q_\theta=\theta R_w^{\otimes n}+(1-\theta)R_p^{\otimes n},
\qquad
\theta=\min\left\{1,\frac{B}{ng(w)}\right\}.
\]
Both branches have uniform settings conditional on their complete past. Their mixture is admissible and costs \(\theta ng(w)\).

For every test,
\[
\begin{aligned}
\mathbb E_{Q_\theta}\phi+\mathbb E_{R_w^{\otimes n}}(1-\phi)
=\theta+(1-\theta)\bigl[
\mathbb E_{R_p^{\otimes n}}\phi+
\mathbb E_{R_w^{\otimes n}}(1-\phi)
\bigr]
\ge\theta.
\end{aligned}
\]

For the upper bound, first establish the finite budget-tail estimate
\[
Q(S_n\ge nq)
\le
\frac{B}{ng(q-\delta)}+e^{-2n\delta^2},
\qquad 0<\delta<q-p.
\tag{7}
\]
Let \(c_t(H_t)\) be the conditional expected setting cost. Then
\[
c_t(H_t)\ge f(v_t),\qquad
\sum_t c_t(H_t)\ge n f\!\left(\frac1n\sum_t v_t\right).
\]
Markov’s inequality bounds the probability that \(\sum_t v_t\ge n(q-\delta)\) by the first term in (7).

On the complementary event, \(S_n\ge nq\) requires
\[
\sum_t(W_t-v_t)\ge n\delta.
\]
Conditional Hoeffding gives
\[
\mathbb E[e^{\lambda(W_t-v_t)}\mid H_t]\le e^{\lambda^2/8},
\]
because each centered increment has conditional interval width one. Iteration and exponential Markov give the second term.

Now use the test
\[
\phi=\mathbf1\{S_n\ge\lceil n(w-\varepsilon)\rceil\}.
\]
Equation (7), with \(q=w-\varepsilon\) and \(\delta=\varepsilon\), bounds its host error. Ordinary Hoeffding bounds its alternative error by \(e^{-2n\varepsilon^2}\). This proves (5).

Take \(\varepsilon_n=n^{-1/4}\) for sufficiently large \(n\). Continuity of \(g\) gives the stated asymptotics. The same sandwich proves (6), including oscillating budget sequences. ∎

## Weak points

- **Conditioning is essential.** The proof uses complete hidden history. Uniform settings conditional only on observed history must not silently replace that hypothesis in the cost definition.
- **The budget is an expected total.** A small positive per-history budget is a different restriction and can permit exponentially accurate testing. The hidden initial mixture explains why a positive linear expected budget cannot.
- **The minimax quantifiers are horizonwise.** Equation (6) does not automatically apply to one infinite host required to satisfy every prefix budget simultaneously.
- **The observer sees a specified interface.** The mixture identity concerns \((X,Y,A,B)\). Observing the hidden flag or additional host information changes the problem.
- **The cost is realization-dependent.** These results constrain admissible realizations; they do not let observations certify the actual host’s dependence cost.
- **No computational restrictions are included.** Kernels may use arbitrary real probabilities. Efficient or uniformly computable attainment needs separate analysis.
- **Originality is limited by standard machinery.** Bellman duality, Jensen, concentration and mixture lower bounds are established tools. The substantial work is proving their exact applicability to this causal model.
- **Formal status remains open.** In particular, the endpoint duality and the translation from full hidden histories to count-dependent optimal policies deserve independent scrutiny.

## Formalization plan

The best first substantive Lean target is the finite estimate (7), followed by its instantiation for product-setting CHSH.

1. Define a finite filtered binary process, conditional win probabilities \(v_t\), predictable nonnegative costs \(c_t\), and a convex nondecreasing \(f\). Assume the local cost inequality \(c_t\ge f(v_t)\), not a tail bound.
2. Prove that centered Bernoulli increments have conditional sub-Gaussian parameter \(1/4\). The pinned Mathlib contains:
   - `ProbabilityTheory.hasSubgaussianMGF_of_mem_Icc_of_integral_eq_zero`;
   - `ProbabilityTheory.measure_sum_ge_le_of_hasCondSubgaussianMGF`.
3. Combine this with `ConvexOn.map_sum_le` and Markov’s inequality to prove (7), handling null histories explicitly.
4. Establish the CHSH instantiation separately. Reuse the parity obstruction in [C0001.lean](/lean/SimLab/Cycles/C0001.lean). Define bit entropy using `Real.binEntropy / Real.log 2`; the pinned library includes entropy continuity, symmetry and concavity lemmas.
5. Formalize the finite Bellman recursion and flow formulation afterward. Compactness, perspective convexity and constrained duality are likely the largest obligations.

The determinant obstruction in Claim 1 is a useful early algebraic lemma, but proving it alone would not formalize the sequential or testing claims.

No Lean implementation or successful gate run is claimed. Promotion requires [the verification gate](/scripts/check_lean.py) and the stipulated non-author fidelity audit.

## Literature & originality

| Verified source | Closest contribution | Remaining distinction |
|---|---|---|
| Hall–Branciard, *Physical Review A* **102**, 052228 (2020), [paper](https://arxiv.org/abs/2007.11903) | One-round causal measurement-dependence cost and causal/unrestricted separation | Does not provide the sequential expected-budget optimization or all-tests minimax characterization |
| Pope–Kay, *Physical Review A* **88**, 032110 (2013), [paper](https://arxiv.org/abs/1304.4904) | Correlated attacks over multiple Bell runs | Different dependence constraint and objective |
| Tan–Cai–Scarani, *Physical Review A* **94**, 032117 (2016), [paper](https://arxiv.org/abs/1605.09326) | Measurement-dependent locality beyond independent runs | Block-model constraints rather than this expected conditional-information budget |
| Elkouss–Wehner, *npj Quantum Information* **2**, 16026 (2016), [paper](https://arxiv.org/abs/1510.07233) | Memory-compatible Bell-test probability bounds | Supplies concentration precedents, not optimal aggregate-budget allocation |
| Bušić–Meyn, COLT/PMLR **75**, 1431–1444 (2018), [paper](https://proceedings.mlr.press/v75/busic18a.html) | Action-constrained control with KL costs | Establishes the broader control framework; the conditional-product CHSH reduction is problem-specific |

A relevant caution: Hall–Branciard’s appendix treats convexity of its high-violation branch partly numerically. The convex-hull definition of \(g\) avoids importing that numerical verification as a proved analytic premise. [Appendix A](https://arxiv.org/pdf/2007.11903).

**Originality estimate: LOW for the mathematical methods; priority of the complete specialized statements is UNVERIFIED.** The searches did not identify equations (3)–(6) in this precise model. That supports further investigation, not a claim of established novelty.

These candidates concern discrimination between operational model classes. They establish no general test of simulation ontology and no new result about algorithmic randomness, Chaitin incompleteness, cryptographic pseudorandomness or unrestricted internal inference.
