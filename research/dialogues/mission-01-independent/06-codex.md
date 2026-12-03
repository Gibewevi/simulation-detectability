<!-- codex · 2026-12-02 20:25:29 -->

**L7 survives the audit. The novelty assessment needs a substantial downgrade:** existing Karpelevič results imply its \(N^3\) order, and they imply R1 after the reductions below. The elementary proof and the explicit constant \(24\) remain useful; I would not claim a new cubic exponent.

I use the same model throughout: fixed time-homogeneous kernels, \(N\) persistent classical states, arbitrary real transition probabilities, and approximation of every adaptive command transcript through \(T\) commands in total variation at fixed tolerance \(0<\varepsilon<1/4\).

For the literature check, these are my verdicts after reading the relevant statements and arguments:

| Item | Verdict | Reason |
|---|---|---|
| [2610.08038 — *Memory Separations from a Collective-Spin Quantum Register*](https://arxiv.org/html/2610.08038) | **Related** | Proposition 1 bounds exact HMM realizations using an isolated forbidden interevent time. Its target parameters vary with that time; the argument depends on exact zeros. It does not establish fixed-error approximation of one fixed irrational rotation. |
| [2501.15807 — *No-Go Theorem for Generic Simulation of Qubit Channels with Finite Classical Resources*](https://arxiv.org/html/2501.15807) | **Related** | Theorems 1–2 concern exact channel simulation with quantum side information and joint measurements, measured by classical communication. Those requirements exceed our command interface; the result supplies neither L7 nor its finite-horizon rate. |
| [1802.07744 — *Contextuality bounds the efficiency of classical simulation of quantum processes*](https://arxiv.org/html/1802.07744) | **Related** | Its support-disjointness and partitioning arguments constrain exact simulations of quantum subtheories. They do not give our quantitative robustness statement for a fixed qubit rotation. |
| [2209.11225 — *Quantum theory in finite dimension cannot explain every general process with finite memory*](https://arxiv.org/html/2209.11225) | **Related; particularly close** | Theorem 5 uses irrational spectral phases to exclude finite classical realizations. Theorem 6 gives a noise-dependent lower bound, maximized over a varying angle, for exact realizations of noisy processes. Exact realization of a noisy infinite process does not imply our bound for approximate finite transcripts. |
| [2610.21797 — *Hankel Submatrices with Bounded Word Length: Dimension Tradeoffs in Probabilistic and Quantum Automata*](https://arxiv.org/html/2610.21797) | **Related** | Theorem 2.4 maximizes the size of a fixed-margin identification table over transition systems. R1 minimizes classical dimension for one prescribed process. Its packing bounds do not yield growth with \(T\) for our fixed qubit. |
| [*The Karpelevič Region Revisited*](https://arxiv.org/html/2005.02452) and [*Demystifying the Karpelevič theorem*](https://arxiv.org/html/2309.03849) | **Related; underlying spectral machinery** | These give precise boundary descriptions and realizations. Passing from spectral location to a uniform resolvent estimate requires an argument; treating the matrices as normal would be invalid. |
| [2609.26058 — *A proof of the Karpelevič theorem via invariant polygons*](https://arxiv.org/html/2609.26058) | **Implies R1, through the reductions below** | Corollary 8.2 explicitly establishes the \(N^{-3}\) radial boundary gap for every badly approximable angle. This also implies L7’s order, although it does not state L7’s resolvent formulation or constant \(24\). |

The general resolvent literature is relevant but less decisive. Szehr’s boundary estimate for power-bounded matrices has the form
\[
\|(zI-P)^{-1}\|_\infty
 \le C\,\frac{N}{\operatorname{dist}(z,\sigma(P))},
 \qquad |z|=1.
\]
The extra dimension factor prevents simply identifying this with L7. Fouchet’s sharp results concern Hilbert-space contractions with spectral radius below one, which does not directly cover arbitrary stochastic matrices in the sup norm. [Szehr, equation (10)](https://arxiv.org/html/1305.7208), [Fouchet, Theorems 1–3](https://arxiv.org/html/2505.12901).

Here is the missing spectral-to-resolvent reduction. **This is my argument, rather than a theorem quoted from those papers.**

Fix irrational \(\alpha=\theta/(2\pi)\), put \(z=e^{2\pi i\alpha}\), and, for \(N\ge3\), define
\[
\rho_N(\alpha)=\max\{r\ge0:rz\in\Theta_N\},\qquad
\Delta_N=1-\rho_N,
\]
where \(\Theta_N\) is the stochastic eigenvalue region. Also define
\[
\mathcal R_N(\alpha)
 =\sup_{P\text{ row-stochastic}}\|(zI-P)^{-1}\|_\infty.
\]

Then
\[
\boxed{\quad
\Delta_N^{-1}\le \mathcal R_N(\alpha)
 \le C_\alpha\Delta_N^{-1}.
\quad} \tag{1}
\]

To prove the upper bound, normalize \(\|v\|_\infty=1\), set
\[
\delta=\|(zI-P)v\|_\infty,\qquad
K=\operatorname{conv}_{\mathbb R}\{v_1,\ldots,v_N\}.
\]
As in L7,
\[
z^kK\subseteq K+k\delta B.
\]

Choose \(m=m(\alpha)\) such that \(\{z^k:0\le k<m\}\) is an angular \(\pi/3\)-net. Some coordinate \(v_{i_0}\) has modulus one. Consequently, in every unit direction \(u\),
\[
h_K(u)\ge \frac12-m\delta.
\]
If \(\delta\le1/(4m)\), this implies \(\frac14B\subseteq K\). Therefore
\[
zK\subseteq K+\delta B
 \subseteq K+4\delta K=(1+4\delta)K.
\]
Writing \(r=(1+4\delta)^{-1}\), each \(rzv_i\) is a convex combination of the \(v_j\). Those coefficients form an \(N\)-state stochastic matrix \(Q\) with
\[
Qv=rzv.
\]
Thus \(r\le\rho_N\), and
\[
\Delta_N\le1-r\le4\delta.
\]
If instead \(\delta>1/(4m)\), use \(\Delta_N\le1\). In both cases,
\[
\delta\ge \frac{\Delta_N}{4m}.
\]
This proves the upper bound in (1), with \(C_\alpha=4m\). The lower bound follows by taking a stochastic matrix attaining the boundary eigenvalue \(\rho_Nz\).

The cited Corollary 8.2 gives
\[
\Delta_N\asymp_\alpha N^{-3}
\]
for badly approximable \(\alpha\). Equation (1) therefore recovers L7’s asymptotic order. [Verbeken–Ginis, Corollary 8.2](https://arxiv.org/html/2609.26058).

It also supplies **both sides of R1**:

* For the lower bound, the audited Fourier argument gives, for sufficiently large \(T\),
  \[
  0<c_\varepsilon
  \le\left|\frac1T\sum_{k<T}z^{-k}\mu P^k(2f-\mathbf1)\right|
  \le\frac{2\mathcal R_N(\alpha)}{T}.
  \]
  Hence \(T=O_{\alpha,\varepsilon}(N^3)\).

* For the upper bound, take \(Qv=\rho_Nzv\), normalize \(\max_i|v_i|=1\), and rotate \(v\) so \(v_{i_0}=1\). Use two copies of \(Q\), indexed by a sign \(s=\pm1\), with measurement probability
  \[
  f(s,i)=\frac{1+s\operatorname{Re}v_i}{2}.
  \]
  After outcome \(0\), reset to \((+,i_0)\); after outcome \(1\), reset to \((-,i_0)\). After \(k\) rotations, the measurement probability is
  \[
  \frac{1+s\rho_N^k\cos(k\theta)}2.
  \]
  Its conditional error is at most \(k\Delta_N/2\). Coupling successive measurement episodes bounds the full adaptive transcript error by \(T\Delta_N/2\). This uses exactly \(2N\) states, including resets.

Thus the existing radial-gap theorem implies R1 through elementary additional arguments. I would record:

> **R1:** proved; cubic asymptotics follow from existing Karpelevič results.  
> **L7:** independently proved elementary resolvent estimate; priority of this precise formulation and proof remains **UNVERIFIED**.

The generalization is sharper than “it also works for some other irrationals.”

Let \(\tau_\alpha(N)\) be the least positive integer \(m\) such that
\[
\{k\alpha\bmod1:0\le k<m\}
\]
is a \(1/(4N)\)-net of the unit circle, measured in turns. For every irrational \(\alpha\), every \(N\ge1\), every row-stochastic \(P\), and every \(v\),
\[
\boxed{
\|(zI-P)v\|_\infty
\ge
\frac{1-\cos(\pi/(2N))}{\tau_\alpha(N)}\|v\|_\infty
\ge
\frac{\|v\|_\infty}{2N^2\tau_\alpha(N)}.
} \tag{2}
\]

The proof is exactly L7’s geometry with its arithmetic isolated: the largest angular gap among the nonzero coordinates has length at least \(2\pi/N\). The orbit net places some \(z^kv_{i_0}\) within \(\pi/(2N)\) of its midpoint. The resulting support deficit is at least \(1-\cos(\pi/(2N))\), whereas the accumulated residual is at most \(k\delta<\tau_\alpha(N)\delta\). Zero coordinates remain harmless because the support bound is nonnegative.

Suppose now that
\[
\alpha=[0;a_1,a_2,\ldots],\qquad a_j\le A.
\]
Choose the first convergent denominator \(q\ge6N\). The denominator recurrence gives
\[
q<6(A+1)N.
\]
For its reduced numerator \(p\),
\[
|\alpha-p/q|<q^{-2}.
\]
The rational orbit is a \(1/(2q)\)-net, and each of its first \(q\) points moves by less than \(1/q\) when \(p/q\) is replaced by \(\alpha\). Hence
\[
\tau_\alpha(N)\le q<6(A+1)N.
\]
Substitution in (2) yields
\[
\boxed{
\|(zI-P)v\|_\infty
\ge \frac{\|v\|_\infty}{12(A+1)N^3}.
} \tag{3}
\]
For the golden rotation, \(A=1\), recovering \(24\).

The bounded-ratio convergents also give the upper simulation construction, so
\[
N^*_{\alpha,\varepsilon}(T)
=\Theta_{\alpha,\varepsilon}(T^{1/3})
\]
for every badly approximable \(\alpha\).

For the converse, a useful quantitative construction is the following. Let \(p/q\) be reduced, \(q\ge2\), and put
\[
e=|\alpha-p/q|\le\frac1{2q}.
\]
Use \(2q\) phase states, with spacing \(h=\pi/q\). Randomize between the two adjacent increments bracketing \(\theta\). With \(\eta=2\pi e\), the resulting first Fourier multiplier is \(rz\), where
\[
r=\frac{\cos(h/2)}{\cos(h/2-\eta)}.
\]
The chord identity gives
\[
1-r
=\frac{2\sin(\eta/2)\sin((h-\eta)/2)}
       {\cos(h/2-\eta)}
\le h\eta
=\frac{2\pi^2e}{q}.
\]
Both reset phases already belong to this grid. Therefore
\[
\boxed{
N^*_{\alpha,\varepsilon}(T)\le2q
\quad\text{whenever}\quad
T\le\frac{\varepsilon q}{\pi^2e}.
} \tag{4}
\]

This proves two sharp distinctions.

First, the uniform cubic resolvent statement holds **exactly** for badly approximable irrationals:
\[
\boxed{
\exists C_\alpha\ \forall N,P:\ 
\|(zI-P)^{-1}\|_\infty\le C_\alpha N^3
\quad\Longleftrightarrow\quad
\alpha\text{ is badly approximable}.
} \tag{5}
\]
Sufficiency is (3). For necessity, the grid matrix has an eigenvector with eigenvalue \(rz\), so
\[
\frac{\mathcal R_{2q}(\alpha)}{(2q)^3}
\ge\frac{1}{16\pi^2q^2e}.
\]
For a non-badly-approximable irrational, \(q^2e\) becomes arbitrarily small.

Second, **every irrational with unbounded partial quotients**, not merely every Liouville number, violates a uniform \(\Omega(T^{1/3})\) memory lower bound. For convergents,
\[
e<\frac1{q q_{\rm next}}.
\]
Along a subsequence with \(q_{\rm next}/q\to\infty\), choose
\[
T\asymp_\varepsilon q^2q_{\rm next}.
\]
Equation (4) gives
\[
\frac{N^*_{\alpha,\varepsilon}(T)}{T^{1/3}}
\lesssim_\varepsilon
\left(\frac q{q_{\rm next}}\right)^{1/3}\longrightarrow0.
\]

For Liouville \(\alpha\), choose \(q_j\to\infty\) and \(m_j\to\infty\) with
\[
|\alpha-p_j/q_j|\le q_j^{-m_j}.
\]
Taking \(T_j\asymp_\varepsilon q_j^{m_j+1}\) gives \(N^*(T_j)\le2q_j\). Consequently,
\[
\boxed{
\liminf_{T\to\infty}
\frac{\log N^*_{\alpha,\varepsilon}(T)}{\log T}=0.
} \tag{6}
\]
Equivalently, for every \(\beta>0\), infinitely many horizons satisfy \(N^*(T)\le T^\beta\). This is a subsequence statement. Equation (2) and the Fourier argument still imply \(N^*(T)\to\infty\) for every fixed irrational angle.

For Lean, I would formalize (2) first and obtain the golden case as an arithmetic corollary. The following is a source-checked implementation plan, not a compiled formalization.

1. **Fix the types and norm.**  
   Use \(V=\texttt{Fin N → ℂ}\), with \(0<N\). Its standard norm is the required supremum norm. Define row-stochasticity as entrywise nonnegativity plus row sums equal to one, and define the action using complexified matrix entries. Define an orbit-net predicate on `AddCircle (1 : ℝ)`. The relevant norm API includes `pi_norm_le_iff_of_nonneg` and `norm_le_pi_norm`. [Finite-product norms](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Analysis/Normed/Group/Constructions.lean).

2. **Prove stochastic contraction and residual propagation.**  
   Establish closure under matrix multiplication and
   \[
   \|Pv\|_\infty\le\|v\|_\infty,\qquad
   \|P^kv-z^kv\|_\infty
   \le k\|Pv-zv\|_\infty.
   \]
   The second statement follows by induction using contraction and \(|z|=1\).

3. **Prove the rational-grid and perturbation net lemmas.**  
   Coprimality makes multiplication by \(p\) permute residues modulo \(q\). Prove the rational orbit’s \(1/(2q)\) covering radius, then add the \(k|\alpha-p/q|\) perturbation. `AddCircle.norm_eq` expresses quotient distance using rounding and should help manage wraparound. [AddCircle norm API](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Analysis/Normed/Group/AddCircle.lean).

4. **Prove the finite-circle gap and support lemmas.**  
   Remove zero coordinates, deduplicate arguments, sort representatives around the circle, and include the closing gap. Prove that a gap has length at least \(2\pi/N\), then derive the support estimate after the orbit-net perturbation.

   I would implement the support calculation as a finite weighted sum over a row of \(P^k\). This avoids extensive Minkowski-sum infrastructure. For an explicit hull formulation, use
   `convexHull ℝ (Set.range v)`, together with `subset_convexHull`, `convex_convexHull`, and `Convex.sum_mem`. [Hull API](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Analysis/Convex/Hull.lean), [convex combinations](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Analysis/Convex/Combination.lean).

5. **Assemble the generic estimate.**  
   Mathlib already has the needed quadratic cosine bound as
   `Real.cos_le_one_sub_mul_cos_sq`. Use it to prove
   \[
   \|v\|_\infty
   \le 2N^2q\,\|(zI-P)v\|_\infty
   \]
   under the orbit-net hypothesis. Handle \(v=0\) separately before normalization. [Trigonometric bounds](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Analysis/SpecialFunctions/Trigonometric/Bounds.lean).

6. **Specialize to the golden rotation using Fibonacci identities.**  
   Here \(\alpha=\varphi^{-1}=-\psi\), where Mathlib’s `Real.goldenConj` is \(\psi=(1-\sqrt5)/2\). The existing theorem
   `Real.goldenConj_mul_fib_succ_add_fib` supplies the exact approximation error. Combine it with `Nat.fib_coprime_fib_succ`, Fibonacci growth, and the first denominator crossing \(6N\) to obtain
   \[
   6N\le q<12N,\qquad |\alpha-p/q|<q^{-2}.
   \]
   This avoids first formalizing the full continued-fraction expansion of \(\alpha\). [Golden-ratio identities](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/NumberTheory/Real/GoldenRatio.lean), [Fibonacci API](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Data/Nat/Fib/Basic.lean).

7. **Add bounded partial quotients afterward.**  
   `GenContFract.abs_sub_convs_le` already provides the convergent-error estimate. Package the denominator recurrence, coprimality, unboundedness, and \(q_{\rm next}\le(A+1)q\) into a project lemma yielding the required net. [Continued-fraction approximation API](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Algebra/ContinuedFractions/Computation/Approximations.lean).

8. **Derive the resolvent corollary last.**  
   The vector inequality proves injectivity of \(zI-P\). Use `LinearMap.injective_iff_surjective`, construct its inverse, obtain continuity from the quantitative bound, and apply `ContinuousLinearMap.opNorm_le_bound`. This keeps the main proof independent of spectral theory. [Finite-dimensional linear maps](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/LinearAlgebra/FiniteDimensional/Basic.lean), [operator norms](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Analysis/Normed/Operator/Basic.lean).

The riskiest formal step is the circular gap/support argument: quotient representatives, the closing gap, repeated arguments, and zero entries must all be handled explicitly. In particular, multiplying a negative cosine by a radius below one can increase it; the support proof must use that the final bound \(\cos(\pi/(2N))\) is nonnegative. That issue is handled correctly in L7’s mathematical argument, but it deserves a dedicated Lean lemma.
