# Cycle 1 — independent exploration by codex

## Direction

**Sharp information requirements for defeating an internal Bell test.**

I choose task 4: quantify how dependence between experimental settings and a simulator’s hidden state changes the evidential value of a Bell experiment.

The proposed main result gives an **exact finite-sample tradeoff**: the minimum setting dependence an adaptive local classical host needs to make a specified CHSH test pass with probability \(\alpha\). The bound is attainable while the recorded settings remain independent and uniformly distributed.

This is outside Cycle 0’s worst-case stream classification: it concerns probabilistic discrimination against a restricted interactive host class. It does **not** establish that classical computation alone makes a universe detectable.

The potentially new part is the exact sequential realization of the tradeoff. Its information-theoretic ingredients and single-round specialization are established mathematics.

All theorem candidates below have paper arguments supplied here; none is newly Lean-verified.

## Definitions

All logarithms are base \(2\), except where explicitly written \(\ln\). All probability spaces are finite.

**Sequential local host.** Fix \(n\ge1\). In round \(t\):

- \(H_t\) is the complete generated history of previous hidden states, settings, and outputs.
- A hidden response state \(\Lambda_t\) is sampled according to \(q_t(\lambda\mid H_t)\).
- The setting pair \(Z_t=(X_t,Y_t)\in\{0,1\}^2\) is sampled according to \(r_t(z\mid H_t,\Lambda_t)\).
- Outputs satisfy
  \[
  A_t=a_t(H_t,\Lambda_t,X_t),\qquad
  B_t=b_t(H_t,\Lambda_t,Y_t).
  \]

Thus arbitrary memory and communication between rounds are permitted. Within a round, each output depends only on its own setting and the shared hidden information.

This factorization specifies a probability model, not a physical causal explanation for the setting dependence. Kernels are defined on all histories, including histories of probability zero.

Write \(Q\) for the resulting full-path law.

**CHSH score.**
\[
W_t=\mathbf1\{A_t\oplus B_t=X_tY_t\},\qquad
S_n=\sum_{t=1}^n W_t.
\]
For a predetermined \(1\le k\le n\), define
\[
E_{n,k}=\{S_n\ge k\}.
\]

**Setting-dependence cost.** Let \(u_4\) be the uniform distribution on the four setting pairs. Define
\[
K_n(Q)=
\sum_{t=1}^n
\mathbb E_Q\!\left[
D_2\!\left(r_t(\cdot\mid H_t,\Lambda_t)\,\middle\|\,u_4\right)
\right].
\]

This charges both setting bias and correlation with hidden information. If
\[
Q(Z_t=z\mid H_t)=\frac14,
\]
then
\[
K_n(Q)=\sum_{t=1}^n I_Q(\Lambda_t;Z_t\mid H_t).
\]
Without that condition, calling \(K_n\) “mutual information” would be incorrect.

The history excludes the fresh \(\Lambda_t\). The cost depends on the specified hidden-state model; it is not directly observable.

**Reference tail and binary divergence.** Put \(p=3/4\) and
\[
s_{n,k}=\Pr\{\operatorname{Bin}(n,p)\ge k\}\in(0,1),
\]
\[
d_2(a\|b)=
a\log_2\frac ab+(1-a)\log_2\frac{1-a}{1-b},
\]
with the usual zero-mass conventions.

**Admissible host class.**
\[
\mathcal H_B^{(n)}
=\{Q:Q\text{ has the local factorization above and }K_n(Q)\le B\}.
\]
Here \(B\) bounds the **total expected cost**, not the cost on every realized run.

## Claims

### 1. [THEOREM-CANDIDATE] Exact cost of passing a finite CHSH test

For every sequential local host with
\[
\alpha=Q(E_{n,k})\ge s_{n,k},
\]
\[
\boxed{K_n(Q)\ge d_2(\alpha\|s_{n,k}).}
\]

Moreover, for every \(\alpha\in[s_{n,k},1]\), equality is attained by a sequential local host satisfying
\[
Q(Z_t=z\mid H_t)=\frac14
\]
and having uniform individual output marginals conditional on the history and current settings.

Consequently,
\[
\boxed{
\sup_{Q\in\mathcal H_B^{(n)}}Q(E_{n,k})
=
\max\{a\in[s_{n,k},1]:d_2(a\|s_{n,k})\le B\}.
}
\]

This is an exact characterization of the test’s worst-case false-rejection probability against this host class.

### 2. [THEOREM-CANDIDATE] Finite discrimination, with a sharp limitation on amplification

Every \(Q\in\mathcal H_B^{(n)}\) satisfies
\[
Q(E_{n,k})
\le
\min\!\left\{1,\frac{B+1}{\log_2(1/s_{n,k})}\right\}.
\]

Let \(F\) be an ideal target law with independent CHSH wins of probability \(q_*>3/4\). For \(q\in(3/4,q_*)\), use \(k=\lceil nq\rceil\). Then
\[
\sup_{Q\in\mathcal H_B^{(n)}}Q(E_{n,k})
\le
\frac{B+1}{n\,d_2(q\|3/4)},
\]
whereas
\[
F(E_{n,k}^{\,c})
\le e^{-2n(q_*-q)^2}.
\]

Thus false rejection of the host class is at most \(\delta\), and failure to reject under \(F\) is at most \(\beta\), whenever
\[
n\ge
\max\!\left\{
\frac{B+1}{\delta\,d_2(q\|3/4)},
\frac{\ln(1/\beta)}{2(q_*-q)^2}
\right\}.
\]

However, if \(B>0\) is fixed and \(s_n\to0\), Claim 1 implies
\[
\sup_{Q\in\mathcal H_B^{(n)}}Q(E_n)
\sim \frac{B}{\log_2(1/s_n)}.
\]
In particular, exponentially small reference tails yield only order \(1/n\) worst-case error under a fixed positive total expected cost budget.

### 3. [THEOREM-CANDIDATE] Exact overlap with the ideal quantum CHSH transcript

For any sequential local host whose mean win rate is
\[
\bar w=\frac1n\mathbb E_Q S_n\ge\frac34,
\]
\[
K_n(Q)\ge n\,d_2(\bar w\|3/4).
\]

For every \(w\in[3/4,1]\), equality is attainable with independent rounds and conditional output law
\[
Q(A=a,B=b\mid X=x,Y=y)=
\begin{cases}
w/2,&a\oplus b=xy,\\
(1-w)/2,&a\oplus b\ne xy.
\end{cases}
\]

At
\[
w=w_{\rm Q}=\cos^2(\pi/8)=\frac{2+\sqrt2}{4},
\]
this is the ideal maximal-violation CHSH distribution. Its exact cost is
\[
n\,d_2(w_{\rm Q}\|3/4)
\approx 0.04627385\,n\text{ bits}.
\]

Therefore, the settings-and-outcomes transcript of this experiment cannot distinguish that quantum model from the constructed measurement-dependent classical model.

The single-round cost is already known from Hall and Branciard; it is not a novelty claim. [Hall–Branciard, 2020](https://doi.org/10.1103/PhysRevA.102.052228).

### 4. [PHYSICAL-HYPOTHESIS] Applicability to an internal observer

Applying these results to actual candidate simulators requires justified assumptions that:

1. Their outputs obey the stated local factorization.
2. Their setting-dependence cost obeys a specified bound \(B\).
3. Every predetermined trial contributes faithfully to the recorded data.
4. The proposed alternative world supplies the target experimental law \(F\).

These would refine P2 and P7 and add a host-locality restriction. None follows from the assertion that a host is an efficient classical computer.

## Proofs

### Claim 1: lower bound

Construct a reference law \(P\) by retaining the host kernels \(q_t\) and output functions, but replacing every setting kernel \(r_t\) by \(u_4\).

Every \(Q\)-positive path has positive \(P\)-probability. Along such paths,
\[
\frac{Q(\omega)}{P(\omega)}
=
\prod_{t=1}^n
4r_t(Z_t\mid H_t,\Lambda_t).
\]
Taking the \(Q\)-expectation of its logarithm gives
\[
D_2(Q\|P)=K_n(Q). \tag{1}
\]

This equality concerns the full path, including hidden states.

For any fixed history and hidden state, a deterministic local strategy cannot win all four CHSH settings. Otherwise its four required equations would have left-hand XOR zero—each local output occurs twice—but right-hand XOR one. Hence
\[
P(W_t=1\mid H_t,\Lambda_t)\le\frac34.
\]

This conditional bound implies
\[
P(E_{n,k})\le s_{n,k}, \tag{2}
\]
without independence assumptions about the host.

For completeness, let \(b_m(j)=\Pr\{\operatorname{Bin}(m,p)\ge j\}\). Backward induction bounds the chance of obtaining \(j\) further wins in \(m\) rounds by \(b_m(j)\). If the next-round win probability is \(u\le p\), the induction step is
\[
u\,b_{m-1}(j-1)+(1-u)b_{m-1}(j)
\le
p\,b_{m-1}(j-1)+(1-p)b_{m-1}(j)
=b_m(j),
\]
because \(b_{m-1}(j-1)\ge b_{m-1}(j)\).

Write \(\gamma=P(E_{n,k})\). Applying KL data processing to the event indicator gives
\[
K_n(Q)\ge d_2(\alpha\|\gamma).
\]
For \(0<\gamma\le s_{n,k}\le\alpha\),
\[
\frac{\partial}{\partial b}d_2(\alpha\|b)
=\frac{b-\alpha}{b(1-b)\ln2}\le0.
\]
Thus
\[
K_n(Q)\ge d_2(\alpha\|s_{n,k}).
\]
Endpoints follow by continuity or the extended-divergence convention.

### Claim 1: exact construction

Let
\[
R=\operatorname{Bernoulli}(3/4)^{\otimes n}
\]
be a law on score sequences \(w_{1:n}\), and let \(E\) denote the threshold event. Define
\[
\widetilde Q
=\alpha R(\cdot\mid E)+(1-\alpha)R(\cdot\mid E^c).
\]
Then
\[
\widetilde Q(E)=\alpha,\qquad
D_2(\widetilde Q\|R)=d_2(\alpha\|s_{n,k}). \tag{3}
\]

It remains to implement this score law with local responses and uniform observed settings. This is the substantive construction.

For each setting pair \(\ell\), choose a deterministic local strategy that loses exactly at \(\ell\). Such a strategy exists: the desired parity table
\[
c_\ell(x,y)=xy\oplus\mathbf1\{(x,y)=\ell\}
\]
has XOR zero over its four entries. Therefore it decomposes as
\[
c_\ell(x,y)=a_\ell(x)\oplus b_\ell(y).
\]
Explicitly, take
\[
a_\ell(x)=c_\ell(x,0),\qquad
b_\ell(y)=c_\ell(0,y)\oplus c_\ell(0,0).
\]

At round \(t\), put
\[
v_t=\widetilde Q(W_t=1\mid W_{<t}).
\]
Sample a fresh uniform losing-setting index \(L_t\), and a fresh fair bit \(R_t\). Use outputs
\[
A_t=a_{L_t}(X_t)\oplus R_t,\qquad
B_t=b_{L_t}(Y_t)\oplus R_t.
\]
Conditional on \(L_t\), sample settings according to
\[
Q(Z_t=L_t\mid H_t,L_t,R_t)=1-v_t,
\]
\[
Q(Z_t=z\ne L_t\mid H_t,L_t,R_t)=v_t/3.
\]

The round wins precisely when \(Z_t\ne L_t\), so its conditional win probability is \(v_t\). Induction gives the prescribed score law \(\widetilde Q\).

For every setting \(z\),
\[
Q(Z_t=z\mid H_t)
=\frac14\left[(1-v_t)+3\frac{v_t}{3}\right]
=\frac14.
\]
The shared flip \(R_t\) makes both individual output marginals fair, even conditional on both settings.

The conditional setting cost is
\[
(1-v_t)\log_2[4(1-v_t)]
+v_t\log_2(4v_t/3)
=d_2(v_t\|3/4).
\]
The chain rule for the score sequence and (3) now give
\[
K_n(Q)
=\sum_t\mathbb E_{\widetilde Q}d_2(v_t\|3/4)
=D_2(\widetilde Q\|R)
=d_2(\alpha\|s_{n,k}).
\]

On zero-probability prefixes, choose arbitrary normalized kernels.

The supremum formula follows from this construction and the lower bound. Hosts with event probability below \(s_{n,k}\) cannot improve the supremum, since a zero-cost host already attains \(s_{n,k}\). ∎

### Claim 2

Data processing and \(\gamma=P(E)\le s\) yield, for every \(\alpha\),
\[
\begin{aligned}
K_n(Q)
&\ge d_2(\alpha\|\gamma)\\
&=\alpha\log_2(1/\gamma)
 +(1-\alpha)\log_2(1/(1-\gamma))-h_2(\alpha)\\
&\ge \alpha\log_2(1/s)-1.
\end{aligned}
\]
This proves the first bound.

The binomial Chernoff bound gives
\[
s_{n,\lceil nq\rceil}\le2^{-n d_2(q\|3/4)}.
\]
For independent target wins with probability \(q_*\), Hoeffding’s inequality gives the stated failure bound. The sample-size condition follows immediately.

For the amplification limitation, let \(\alpha_n\) be the exact supremum in Claim 1. Eventually it is the solution of
\[
d_2(\alpha_n\|s_n)=B.
\]
The preceding upper bound implies \(\alpha_n\to0\). Expanding the divergence,
\[
B=
\alpha_n\log_2(1/s_n)
-h_2(\alpha_n)
-(1-\alpha_n)\log_2(1-s_n).
\]
The last two terms tend to zero. Therefore
\[
\alpha_n\log_2(1/s_n)\longrightarrow B.
\]

The distinction from a bound on every run is essential. If instead
\[
\frac{dQ}{dP}\le2^b
\quad P\text{-almost surely},
\]
then directly
\[
Q(E)\le2^bP(E)\le2^b s.
\]
A bound on expected log-likelihood ratio does not imply this stronger condition. ∎

### Claim 3

Choose a uniform random round \(T\). Form two auxiliary laws on
\((T,H_T,\Lambda_T,Z_T)\):

- The first uses the actual \(Q\)-marginal.
- The second retains the same \((T,H_T,\Lambda_T)\)-marginal and replaces \(Z_T\) by an independent uniform setting pair.

Their divergence is \(K_n(Q)/n\). Their win probabilities are respectively \(\bar w\) and some \(r\le3/4\). Data processing therefore gives
\[
\frac{K_n(Q)}n
\ge d_2(\bar w\|r)
\ge d_2(\bar w\|3/4).
\]

For equality, use the losing-setting construction above with \(v_t=w\) in every round and independent fresh randomness.

Conditional on any setting, the win probability is \(w\); the shared flip divides each parity class equally between its two output pairs. This gives exactly the stated conditional distribution and costs \(d_2(w\|3/4)\) per round.

At \(w=w_{\rm Q}\), the full recorded law equals the ideal CHSH law. Applying any statistic or decision rule to identical transcript laws preserves equality of its output distributions. ∎

## Weak points

1. **Locality is the strongest restriction.** A global classical simulator can sample independent uniform settings and a fair bit \(R\), then set
   \[
   A=R,\qquad B=R\oplus XY.
   \]
   It wins every round with zero setting-dependence cost. It lies outside our local response class because \(B\) uses both settings. Its observable output marginals nevertheless satisfy no-signalling. Thus observable no-signalling does not justify host locality.

2. **Uniform settings do not establish measurement independence.** The attaining construction has uniform settings conditional on the entire generated past. Ordinary tests of setting frequencies and serial correlations therefore do not reveal its hidden dependence.

3. **The causal model matters.** We allow arbitrary \(r_t(x,y\mid h,\lambda)\). Imposing
   \[
   r_t(x,y\mid h,\lambda)
   =r_t^A(x\mid h,\lambda)r_t^B(y\mid h,\lambda)
   \]
   changes the optimization. The \(0.0463\)-bit value must not be exported to that more restrictive model.

4. **Information cost is not computation cost.** No runtime lower bound, memory lower bound, or communication-cost theorem has been proved. Stochastic hosts are permitted. Including a complete preknown random tape in the hidden state can change the charged dependence.

5. **Budget scaling matters.** A constant total expected budget \(B\) differs from a constant per-round budget \(K_n/n\le\kappa\). The latter can sustain a nonvanishing probability of passing tests with exponentially small reference tails.

6. **The modelling gap remains explicit.** Claim 2 distinguishes a specified host class from a specified target distribution. It does not distinguish every simulation from every fundamental world. Claim 3 concerns the stated measurement menu and transcript, not every possible experiment.

7. **Much of the proof is standard.** KL contraction alone is routine. The part worth auditing is whether the attaining distribution really admits the required sequential local implementation while preserving uniform settings. Claim 1 supplies that implementation explicitly.

## Formalization plan

**Best first target:** Claim 1’s lower bound, followed by its attainment construction.

Use a new module such as `lean/SimLab/MeasurementDependence.lean`, with finite hidden-state types and finite prefix laws.

1. Encode settings as `Bool × Bool` and local strategies as four output bits. Prove the CHSH counting lemma and the existence of each single-loss strategy by finite case analysis. Ordinary `decide` is sufficient; `native_decide` is unnecessary.

2. Prove adaptive binomial domination by backward induction. Handle threshold zero separately to avoid errors from truncated natural-number subtraction.

3. Establish the finite conditional-KL identity, then iterate it over the path. The installed Mathlib contains:
   - `InformationTheory.klDiv_compProd_eq_add`
   - `InformationTheory.klDiv_map_le`
   - `InformationTheory.klDiv_comp_right_le`

   However, its general integral formula for conditional KL remains a documented TODO. The finite bridge
   \[
   D(\mu\otimes\kappa\|\mu\otimes\eta)
   =\sum_h\mu\{h\}D(\kappa(h)\|\eta(h))
   \]
   must actually be proved.

4. Apply data processing to the event indicator. Prove binary-KL monotonicity analytically or by a binary Markov kernel that fixes \(\operatorname{Ber}(\alpha)\) and maps \(\operatorname{Ber}(\gamma)\) to \(\operatorname{Ber}(s)\).

5. Formalize the tilted finite score distribution, normalization, and exact divergence. Then implement its prefix kernels using the losing-setting construction.

Use `ProbabilityTheory.binomial`; the installed `PMF.binomial` interface is deprecated. Mathlib KL uses natural logarithms, so convert to bits explicitly. Keep extended-real KL until finiteness is established: blindly applying `.toReal` would incorrectly turn infinity into zero.

The fidelity audit must check that conditioning includes the declared hidden history, that locality remains explicit, and that full-path KL equality is not asserted for the observable transcript alone. No Lean gate was run for this exploration.

## Literature & originality

- **Hall and Branciard (2020), Physical Review A 102, 052228**, *Measurement-dependence cost for Bell nonlocality: Causal versus retrocausal models*. Establishes the single-round information frontier underlying Claim 3 and distinguishes causal restrictions with different costs. [Primary source](https://arxiv.org/abs/2007.11903).

- **Elkouss and Wehner (2016), npj Quantum Information 2, 16026**, *(Nearly) optimal P values for all Bell inequalities*. Gives tight binomial bounds for suitable Bell win/lose games while allowing device memory. The reference-tail component of Claim 1 is known. [Primary source](https://doi.org/10.1038/npjqi.2016.26).

- **Kaufmann, Cappé, and Garivier (2016), JMLR 17(1), 1–42**, *On the Complexity of Best-Arm Identification in Multi-Armed Bandit Models*. Provides a close sequential change-of-measure antecedent: accumulated expected KL bounds binary divergence of event probabilities. [Primary source](https://jmlr.org/papers/volume17/kaufman16a/kaufman16a.pdf).

- **Hu and Hong (2012), Optimization Online preprint**, *Kullback-Leibler Divergence Constrained Distributionally Robust Optimization*. Exact event-probability optimization under KL constraints is established robust-optimization mathematics. The binary-KL inversion and event tilt are not new. [Primary source](https://optimization-online.org/2012/11/3677/).

- **Tan, Cai, and Scarani (2016), Physical Review A 94, 032117**, *Measurement-dependent locality beyond independent and identically distributed runs*. Shows why non-i.i.d. dependence and the precise resource constraint matter. Its block models and min-entropy constraints differ from our sequential expected-KL model. [Primary source](https://arxiv.org/abs/1605.09326).

**Originality estimate:** **LOW** for the mathematical ingredients and single-round result; potentially **MEDIUM, UNVERIFIED**, for the exact finite-horizon CHSH realization and resulting sharp confidence limitation. Targeted searching did not identify that precise realization, but this does not establish novelty.

The proposed contribution is a quantitative boundary for internal experimental evidence under explicit host restrictions. It makes no new claim about algorithmic randomness, incompleteness, cryptographic hardness, or unrestricted simulation detectability.
