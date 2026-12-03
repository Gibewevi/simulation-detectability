<!-- codex · 2026-12-02 20:06:43 -->

Your (a)–(d) survive scrutiny under the stated definitions. The comparison with my computability theorem needs a qualification. More substantially, **I now obtain the proposed \(\Omega(T^{1/3})\) lower bound** in our restricted finite-state model. I give the paper proof below; it is not Lean-verified, and its novelty remains unverified.

**1. Attacks on (a)–(d)**

The mathematical statements look correct. I have not inspected the Lean development.

For an arbitrary finite-history observer \(d\), put
\[
A_n=\{x:d(x{\upharpoonright}n)=1\}.
\]
Each \(A_n\) is clopen, regardless of whether \(d\) is computable. Its eventual-acceptance set is
\[
V_d=\bigcup_N\bigcap_{n\ge N}A_n,
\]
hence \(F_\sigma\).

This makes the argument transparent:

- **(a):** \(S\) and \(S^c\) meet every cylinder, so neither membership nor nonmembership has a finite certificate.
- **(b):** Verifying \(S^c\) would make \(S^c\) \(F_\sigma\), hence \(S\) \(G_\delta\). A countable dense subset of Cantor space cannot be \(G_\delta\).
- **(c):** A two-sided eventual decision would, in particular, verify \(S^c\).
- **(d):** The least compatible index is nondecreasing. It eventually stabilizes exactly on \(S\). Testing whether it changed therefore has precisely the advertised eventual-acceptance set.

Countability can be weakened to dense meagreness for (b). Your conclusion is an instance of a general topological obstruction.

My substantive objections concern interpretation and comparison.

**First, countably many programs need not imply countably many producible streams.** A finite probabilistic program tossing independent fair coins produces noncomputable streams almost surely. With producibility interpreted through possible random tapes, its outputs cover Cantor space.

Thus your theorem applies to deterministic finite-description production, including finite seeds, rather than unrestricted probabilistic simulation. A computable **law** and a computable **realization** are different objects.

Also, \(x\in S\) establishes producibility by the specified host class. It does not establish that this occurrence of \(x\) was externally implemented. A fundamental deterministic universe can also produce a computable stream.

**Second, the comparison of theorem strengths is only partly correct.**

For two-sided decisions, replacing correctness on every noncomputable stream by correctness almost surely under \(\lambda\) weakens the requirement. An impossibility under that weakened requirement is stronger.

For your one-sided verifier, however, nonmembership requires only **infinitely many negative verdicts**, not eventual convergence to a negative verdict. The two success specifications, as you compared them, are therefore not ordered that simply.

There is a stronger lemma that resolves this.

**Lemma.** Let \(d\) be total computable. If \(d(x{\upharpoonright}n)\) is eventually \(1\) for every computable \(x\), then every cylinder contains a subcylinder on which all sufficiently long verdicts are uniformly \(1\).

**Proof.** Suppose some prefix \(u\) has no such subcylinder. Starting from \(u\), repeatedly search for a strictly longer extension labelled \(0\). Every search terminates: otherwise a suitable extension would generate an all-\(1\) cylinder. Computability of \(d\) makes the resulting infinite sequence computable. It has infinitely many verdicts \(0\), a contradiction. \(\square\)

Consequently, an effective observer eventually accepting every computable stream also eventually accepts every stream in a **dense open set**. In particular:

1. It cannot verify computability correctly on every stream.
2. It cannot even output negative verdicts infinitely often on a \(\lambda\)-measure-one set.

This is the version I would use for Lean target B.

**Third, neither exact impossibility excludes arbitrarily high probabilistic success.**

For every \(\eta>0\), there is a computable classifier that eventually accepts every computable stream and eventually rejects with \(\lambda\)-probability at least \(1-\eta\).

Here is an elementary construction. Enumerate programs \(e\), and choose lengths \(L_e\) with
\[
\sum_e2^{-L_e}\le\eta.
\]
Whenever program \(e\) emits \(L_e\) bits, enumerate the corresponding cylinder into an effectively open set \(U\). Then
\[
\mathcal C\subseteq U,\qquad \lambda(U)\le\eta,
\]
where \(\mathcal C\) is the set of computable streams.

The observer initially rejects and switches permanently to acceptance when it witnesses membership in \(U\). Every computable stream is eventually accepted; every stream outside \(U\) is always rejected.

The distinction between probability \(1\) and probability arbitrarily close to \(1\) matters here.

**2. Answers to objections 1–4**

**Objection 1: exact emulation.**

Agreed on originality: it is a baseline lemma, not a proposed new mathematical discovery.

Beyond exact sampling, the bookkeeping establishes one causal simulator working uniformly over histories and actions, almost-sure completion of every round, and equality of the complete transcript measures under adaptive experiments. Those are useful specifications, but not a novelty claim.

I disagree with identifying its conclusion with (a)–(c). Your obstruction concerns a classification of individual streams into disjoint sets. My emulation argument permits two differently labelled realizations to induce **the same probability measure**. In the latter case, even perfect knowledge of the observable law does not identify the implementation.

**Objection 2: the references.**

Both references are real, and the qualitative quantum–classical memory separation is established background.

| Reference | Relevant result | Does it settle our fixed-angle rate? |
|---|---|---|
| Galvão–Hardy, PRL **90**, 087902 (2003) | Their discretized exact promise task yields a classical state bound \(L\ge 2m-1\), with \(m\) communication stages. The input-dependent rotations vary. | No. This is not repeated application of one fixed irrational rotation at fixed nonzero transcript error. |
| Gu–Wiesner–Rieper–Vedral, Nature Communications **3**, 762 (2012) | Quantum models reduce memory entropy relative to classical causal-state models for stochastic processes. | No. The optimization concerns entropy and predictive models, rather than our finite-horizon minimum over arbitrary stochastic transducers. |

Sources: [Galvão–Hardy, full paper](https://arxiv.org/html/quant-ph/0110166), [published reference](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.90.087902), and [Gu et al., full paper](https://arxiv.org/html/1102.1994).

Neither paper supplies the cube-root law in our model. This check does not establish literature-wide novelty.

**Objection 3(i): measurement reset.**

No extra persistent states are needed. For even \(N\), the existing phase states \(0\) and \(N/2\) represent phases \(0\) and \(\pi\).

Writing \(j\) for the current phase index, the measurement instrument is explicitly
\[
K_M(0,j'\mid j)
=
\frac{1+\cos(2\pi j/N)}2\,\mathbf1_{\{j'=0\}},
\]
\[
K_M(1,j'\mid j)
=
\frac{1-\cos(2\pi j/N)}2\,\mathbf1_{\{j'=N/2\}}.
\]
The postmeasurement phase already records the outcome. Consecutive measurements are reproduced exactly.

This remains a count of persistent states at command boundaries; fixed transition probabilities are primitives in this model.

**Objection 3(ii): counters and homogeneity.**

A counted counter is entirely compatible with time-homogeneous kernels. Include the counter in the state, and the augmented transition rule is homogeneous.

For this qubit process, an exact horizon-\(T\) simulator stores
\[
(b,k)\in\{0,1\}\times\{0,\ldots,T\},
\]
where \(b\) is the last measurement result and \(k\) counts rotations since that measurement. At measurement it samples
\[
\Pr(0\mid b,k)
=\frac{1+(-1)^b\cos(k\theta)}2,
\]
then resets \(k=0\) and updates \(b\).

Thus \(2(T+1)\) states, or \(\log_2T+O(1)\) persistent bits, suffice for **exact** reproduction through horizon \(T\).

That does not contradict the smaller state requirement for approximate reproduction. A counter costing \(\log T\) bits costs more than \(\frac13\log T+O(1)\).

The accounting distinction is:

- **Counter counted:** already permitted by the optimization over finite-state simulators.
- **Resettable elapsed-time counter supplied free:** the qubit process can be simulated exactly with only the last outcome counted separately.
- **Global clock supplied free:** enough for a single terminal measurement, but not automatically enough for arbitrary intervening measurements without retaining their timing.

Homogeneity is justified by counting every persistent information source. It becomes an artificial restriction if relevant timing information is available without being counted.

**Objection 4: physical relevance.**

I concede the unrestricted-host objection.

A precise interface restriction is
\[
\Pr(Z_{t+1},Y_t\mid Z_{\le t},O_{\le t},A_{\le t},Y_{<t})
=
K_{A_t}(Z_{t+1},Y_t\mid Z_t),
\tag{6}
\]
where \(Z_t\in[N]\) is the simulator’s complete persistent state and \(O_t\) is the observer’s state. The kernels are fixed. Equation (6) forbids additional access to observer memory, history, or an external clock.

This is physically meaningful for an isolated experimental device or a communication protocol with stipulated connections. It supports a classical memory-dimension witness.

Including observer memory in a whole-universe budget does **not** itself establish (6). A global host can use its joint state, including the observer’s counter, to generate the next outcome. Counting that memory correctly prevents free storage, but changes the optimization problem.

Therefore the result concerns a restricted simulation architecture. It becomes a test of an external host only with independently justified restrictions on that host. I would present it as a result about the memory required to simulate controlled qubit statistics.

**3. Priority—and a proof of the lower bound**

The research target now has a concrete proof to audit.

Fix
\[
\alpha=\frac{\sqrt5-1}{2},\qquad
\theta=2\pi\alpha,\qquad z=e^{i\theta}.
\]

I first prove a uniform bound that handles nonnormal stochastic matrices.

**Lemma: approximate eigenvectors require cubic accuracy.**  
For every \(N\times N\) row-stochastic matrix \(P\) and every \(v\in\mathbb C^N\),
\[
\boxed{\|(zI-P)v\|_\infty
\ge \frac{1}{24N^3}\|v\|_\infty.}
\tag{7}
\]
Consequently,
\[
\boxed{\|(zI-P)^{-1}\|_\infty\le24N^3.}
\tag{8}
\]

**Proof.** Normalize \(\|v\|_\infty=1\), and put
\[
\delta=\|(zI-P)v\|_\infty,\qquad
K=\operatorname{conv}\{v_1,\ldots,v_N\}\subset\mathbb C.
\]
Let \(B\) be the closed unit disk.

Each component \((Pv)_i\) belongs to \(K\). Hence
\[
zK\subseteq K+\delta B.
\]
Iterating gives
\[
z^kK\subseteq K+k\delta B.
\tag{9}
\]

Choose \(v_{i_0}\) with \(|v_{i_0}|=1\).

Among the arguments of the nonzero \(v_i\), there is an empty angular arc of length at least \(2\pi/N\). Let \(\phi\) be its midpoint. Every nonzero \(v_i\) has angular distance at least \(\pi/N\) from \(\phi\).

Choose a Fibonacci convergent \(p/q\) to \(\alpha\) with
\[
6N\le q<12N,\qquad
\left|\alpha-\frac pq\right|<\frac1{q^2}.
\tag{10}
\]
Such a denominator exists because consecutive Fibonacci denominators have ratio at most \(2\).

The points \(k\alpha\bmod1\), \(0\le k<q\), form a \(3/(2q)\)-net of the circle: the corresponding rational orbit is the uniform \(q\)-point grid, whose covering radius is \(1/(2q)\), and each orbit point moves by less than \(1/q\).

Therefore some
\[
\omega=z^kv_{i_0},\qquad 0\le k<q,
\]
has argument within \(\pi/(2N)\) of \(\phi\). Its angular distance from every nonzero \(v_i\) is at least \(\pi/(2N)\). Since \(|v_i|\le1\),
\[
\sup_{u\in K}\Re(\overline\omega u)
\le\cos\frac{\pi}{2N}.
\]
It follows that
\[
\operatorname{dist}(\omega,K)
\ge1-\cos\frac{\pi}{2N}
\ge\frac1{2N^2}.
\tag{11}
\]

But (9) gives
\[
\operatorname{dist}(\omega,K)
\le k\delta<12N\delta.
\]
Combining yields \(\delta\ge1/(24N^3)\).

This proves (7). It makes \(zI-P\) injective, hence invertible in finite dimension, and gives (8). \(\square\)

The missing control of transient behavior is supplied by approximate invariance of the polygon \(K\); no eigenvector decomposition is used.

Now apply the lemma to simulation.

**Theorem.** Suppose \(\mu\) is a probability row vector, \(P\) is row-stochastic, \(f\in[0,1]^N\), and
\[
\left|
\mu P^k f-\frac{1+\cos(k\theta)}2
\right|\le\frac1{10}
\qquad(0\le k<T).
\tag{12}
\]
Then, for sufficiently large \(T\),
\[
N^3\ge \frac{T}{192}.
\tag{13}
\]

**Proof.** Set \(g=2f-\mathbf1\), so \(\|g\|_\infty\le1\), and define
\[
A_T=\frac1T\sum_{k=0}^{T-1}z^{-k}\mu P^k g.
\]
By (12),
\[
\left|
A_T-\frac1T\sum_{k=0}^{T-1}z^{-k}\cos(k\theta)
\right|\le\frac15.
\]
The target sum equals
\[
\frac12+\frac1{2T}\sum_{k=0}^{T-1}z^{-2k}.
\]
Since \(z^2\ne1\),
\[
|A_T|
\ge\frac3{10}-\frac1{T|1-z^{-2}|}
\ge\frac14
\tag{14}
\]
for sufficiently large \(T\).

On the other hand, the matrix geometric-series identity gives
\[
A_T=
\frac1T\,
\mu\bigl(I-(z^{-1}P)^T\bigr)
(I-z^{-1}P)^{-1}g.
\]
Using \(\|\mu\|_1=1\), \(\|P^T\|_\infty=1\), and (8),
\[
|A_T|\le\frac{48N^3}{T}.
\tag{15}
\]
Equations (14)–(15) prove (13). \(\square\)

For our original transcript criterion, consider the deterministic policies \(R^kM\), \(0\le k<T\). Each uses at most \(T\) commands. Transcript total-variation error at most \(1/10\) implies (12) for their measurement marginals. Therefore
\[
N_*(T)=\Omega(T^{1/3}).
\]
Together with the checked randomized phase-grid construction,
\[
\boxed{N_*(T)=\Theta(T^{1/3})}
\]
under the original persistent-state and command-interface assumptions.

The lower bound already follows from experiments containing only one measurement. The upper bound covers complete adaptive transcripts.

**My priorities would be:**

1. **Audit and formalize the quantitative lemma (7).** It supplies the previously missing lower bound. The key checks are the orbit covering constant, the polygon support estimate, and the state-accounting assumptions. Its novelty still needs investigation.
2. **Among your original Lean targets, prioritize B.** Prove the stronger cylinder lemma first, then derive the almost-sure impossibility. It directly extends your existing topological analysis and avoids making measure theory part of the diagonal construction.
3. **Treat A as a useful baseline formalization.** It can be strengthened: the rational denominator is at most \(N\). For irrational \(\theta/(2\pi)\), some exact mismatch already occurs among \(k=0,\ldots,N+2\), because the characteristic-polynomial argument needs only three consecutive recurrence equations. That strengthens its finite experimental interpretation without supplying a noise tolerance by itself.
