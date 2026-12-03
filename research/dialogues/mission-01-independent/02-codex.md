<!-- codex · 2026-12-02 19:53:11 -->

**An internal observer can sometimes exclude a specified class of simulators. There is no general procedure for determining whether its world has an external implementation.** The distinction depends on the simulator’s resources, the observer’s access, and the meaning of “discover.”

**1. Formalization and hidden choices**

Let \(A\) and \(Y\) be finite alphabets of experimental actions and observation records. Longer descriptions can be transmitted over several rounds. A history is
\[
h_n=(a_1,y_1,\ldots,a_n,y_n).
\]

An operational world \(W\) is a family of causal probability kernels
\[
K_W(y\mid h,a).
\]
An observer is a controller \(\pi(a\mid h)\), together with a procedure for drawing conclusions from its records. An *effective observer* uses computable procedures. Its transcript law is
\[
P_W^\pi(h_n)
=\prod_{t=1}^{n}
\pi(a_t\mid h_{t-1})K_W(y_t\mid h_{t-1},a_t).
\]

Records include everything accessible internally: instrument readings, memories, clocks, and experimental results. Quantum apparatus can be included inside \(W\), with actions specifying its controls. This does **not** assume that every possible physical theory has computable kernels.

A simulation consists of an external implementation and an interpretation of its states as internal records. For a simulator class \(\mathcal S\), exact operational simulation means
\[
\exists S\in\mathcal S\quad
\forall\pi\quad\forall n:
\qquad P_S^{\pi,n}=P_W^{\pi,n}.
\tag{1}
\]
The order of quantifiers matters: one simulator must handle every permitted experiment.

“Fundamental” requires additional structure. I define an occurrence of a universe as fundamental when it has no parent implementation in a stipulated ontology of realizations. That is a property of its **realization**, not necessarily of its transition laws. The same laws could describe a primitive universe and a universe implemented elsewhere.

Consequently, “fundamental” and “computationally nonsimulable” are different definitions.

The main hidden choices are these:

| Choice | Mathematical consequence |
|---|---|
| Unlimited host time and growing memory, versus specified bounds | Resource obstructions require the bounds. |
| Fresh randomness, versus a deterministic program with a finite seed | These generate different classes of probability laws. |
| Finite records, versus access to an exact real or an infinite sequence | The latter can grant an information oracle. |
| Entirely internal clocks, versus a trusted external clock | Host computation can be arbitrarily slow without affecting internal clocks. |
| Matching one realized history, versus all permitted experiments | Matching a history is much weaker than (1). |
| Equality of probability laws, versus termination on every random tape | Almost-sure simulation permits exceptional null executions. |
| Finite certainty, statistical confidence, or eventual identification | These have different necessary conditions. |

Two definitions make the question nearly trivial. Allowing a simulator an oracle for the complete target process makes exact reproduction immediate. Defining “fundamental” to mean “outside the stipulated simulator class” turns the question into membership testing, while leaving the ontological issue unanswered.

There are precise operational criteria.

For two specified hypotheses, fix an observer policy and write their length-\(n\) transcript laws as \(P_n,Q_n\). With equal prior probabilities, the optimal unrestricted success probability is
\[
p_{\mathrm{success}}^*(n)
=\frac{1+\operatorname{TV}(P_n,Q_n)}2,
\qquad
\operatorname{TV}(P,Q)=\sup_E|P(E)-Q(E)|.
\tag{2}
\]
Indeed, choosing the first hypothesis on event \(E\) gives success
\[
\frac12P_n(E)+\frac12Q_n(E^c)
=\frac12+\frac12(P_n(E)-Q_n(E)).
\]
Maximizing proves (2).

Thus:

- **Any statistical advantage:** some permitted experiment produces unequal laws.
- **Zero error at a fixed finite horizon:** the two finite transcript laws have disjoint supports.
- **Almost-sure identification from the complete infinite transcript:** the infinite laws are mutually singular, meaning some measurable \(E\) satisfies \(P(E)=1,\ Q(E)=0\).
- **Effective identification:** the separating procedure must additionally be computable and physically implementable.

The infinite criterion does not automatically provide an effective procedure. For composite hypotheses, one procedure must work throughout both classes; merely distinguishing every pair using a different procedure is insufficient.

Logical certainty is stronger still. It requires specifying which realizations are *possible*, including null realizations. A finite certificate establishes the label only when every permitted world compatible with that certificate has the same label. Probability zero alone does not settle that question.

**2. Strongest theorem: exact operational simulation defeats every internal statistical test**

**Theorem.** Suppose:

1. \(A,Y\) are finite.
2. \(K_W(y\mid h,a)\) is uniformly computable: given \(h,a,y,m\), an algorithm returns a rational approximation with error at most \(2^{-m}\).
3. A simulator may use independent fair random bits, unbounded computation time, and memory that grows without a fixed bound.
4. Host execution time has no independently observable effect inside the simulated world.
5. Each response need only finish almost surely.

Then a single probabilistic program exactly reproduces \(W\)’s transcript law for every observer policy. Consequently, no internal statistical test—even one defined on the entire infinite transcript—can distinguish the two realizations.

**Proof.** Order the observation alphabet as \(Y=\{1,\ldots,r\}\). At history \(h\), after action \(a\), define
\[
c_0=0,\qquad
c_j=\sum_{i=1}^jK_W(i\mid h,a),\qquad c_r=1.
\]

Generate a uniform random real
\[
U=\sum_{k\ge1}B_k2^{-k}
\]
by revealing independent fair bits as needed. The program does not construct infinitely many bits at once.

At increasing precisions, maintain rational intervals enclosing \(U\) and the computable boundaries \(c_j\). Output \(j\) as soon as these intervals certify
\[
c_{j-1}<U<c_j.
\]

Unless \(U\) equals a boundary, some finite precision certifies the appropriate interval. There are finitely many boundaries, so this procedure terminates with probability one. Its output distribution is exactly
\[
\Pr(j)=c_j-c_{j-1}=K_W(j\mid h,a).
\]

Use fresh independent randomness at each round and retain the history. Induction now gives equality of the probabilities of every finite transcript, for every observer policy. Each round terminates almost surely; the countable union of round-failure events still has probability zero.

Cylinder events generate the sigma-algebra of infinite transcripts. Equality on all cylinders therefore gives equality of the infinite transcript measures. Every measurable decision procedure has the same output distribution under both realizations. \(\square\)

The random-bit sampling ingredient is classical; see [Devroye, *Non-Uniform Random Variate Generation*, Chapter XV](https://luc.devroye.org/chapter_fifteen_1.pdf). I claim no novelty for this theorem.

Its conclusion is exact equality of laws, rather than merely high numerical accuracy. Its assumptions do not establish that our universe satisfies the computability condition.

There is also an elementary deterministic counterexample to any universal impossibility claim: a universe governed by a computable discrete evolution rule can be implemented by a host executing that rule, including the observer’s evolution. Nothing requires observable numerical errors or “glitches.”

Two supplementary results show why the qualifications matter.

**Effective identification can fail even when the classes are measure-theoretically separated.**

Let \(\lambda\) be the fair-coin measure, and let \(\mathcal C\) be all computable infinite binary sequences. There is no total computable classifier
\[
d:\{0,1\}^*\to\{S,F\}
\]
such that
\[
d(x_{1:n})\longrightarrow S
\quad\text{for every }x\in\mathcal C,
\]
while
\[
d(X_{1:n})\longrightarrow F
\quad\lambda\text{-almost surely}.
\]

**Proof.** Every finite string \(s\) has arbitrarily long extensions \(t\) with \(d(t)=F\). Otherwise, beyond some length every continuation of \(s\) would be labelled \(S\), contradicting almost-sure convergence to \(F\) on the positive-measure cylinder \([s]\).

Starting with the empty string, computably search for a strictly longer extension labelled \(F\), then repeat. Every search terminates. Their union is a computable infinite sequence on which the classifier outputs \(F\) infinitely often, contradicting the first requirement. \(\square\)

Randomization does not rescue a classifier whose finite-input output probabilities are uniformly computable. Replace \(d(s)\) by \(p(s)=\Pr(d(s)=F)\), and search for extensions with \(p(s)>1/2\). Almost-sure correctness under fair coins guarantees that such extensions exist in every cylinder; correctness on every computable sequence would require these probabilities to tend to zero.

Thus “almost every random sequence is noncomputable” does not supply an effective universal simulation detector. Related limitations on identifying computable probability laws are established by [Bienvenu, Figueira, Monin, and Shen](https://arxiv.org/abs/1405.5139).

**A finite classical memory really can be insufficient.**

Consider a qubit initially in \(\lvert0\rangle\), with two commands:

- \(R\): apply \(U_\theta=\exp(-i\theta\sigma_y/2)\);
- \(M\): measure in the computational basis, with the usual state update.

Assume \(\theta/(2\pi)\) is irrational.

A classical simulator has \(N\) persistent states, fixed stochastic command kernels, and no additional clock or readable history. Grant it arbitrary real transition probabilities and fresh randomness. After \(k\) rotation commands, its probability of measurement outcome \(0\) must have the form
\[
s_k=\mu P^k f,
\]
where \(P\) is an \(N\times N\) stochastic matrix and \(0\le f_i\le1\).

**Claim.** No finite \(N\) reproduces all the qubit’s probabilities
\[
p_k=\frac{1+\cos(k\theta)}2.
\tag{3}
\]

**Proof.** Let \(q\) be the characteristic polynomial of \(P\). Cayley–Hamilton implies that \(s_k\) satisfies the recurrence associated with \(q\). If \(s_k=p_k\), writing \(z=e^{i\theta}\) gives
\[
0=\frac12q(1)+\frac14z^kq(z)+\frac14z^{-k}q(z^{-1})
\]
for every \(k\). The sequences \(1,z^k,z^{-k}\) are linearly independent, so \(q(z)=0\). Thus \(z\) is an eigenvalue of \(P\).

Every unit-modulus eigenvalue of a finite stochastic matrix is a root of unity. To see this directly, take \(Pv=zv\) and choose a component of maximum nonzero modulus. Equality in the triangle inequality forces every positive-probability successor to have the same modulus and its value multiplied by \(z\). Following successors eventually produces a directed cycle of length \(\ell\), giving \(z^\ell=1\).

This contradicts irrationality of \(\theta/(2\pi)\). \(\square\)

This proves failure of exact reproduction under a specific memory restriction. It does not itself give a finite, uniform detector against every unknown memory size.

**3. A concrete research conjecture**

Here is the conjecture I regard as potentially new. **Its novelty is UNVERIFIED.** I can distinguish it from nearby published results; I cannot establish priority through a limited literature search.

Fix the qubit process above with
\[
\theta=2\pi\alpha,\qquad
\alpha=\frac{\sqrt5-1}{2}.
\]
Fix transcript error \(\varepsilon=1/10\).

Let \(N_*(T)\) be the smallest number of persistent classical states for which a simulator satisfies
\[
\sup_\pi
\operatorname{TV}\!\left(
P_{Q_\theta}^{\pi,T},P_S^{\pi,T}
\right)\le\varepsilon.
\tag{4}
\]

The simulator may depend on \(T\), but one simulator must satisfy (4) for all adaptive policies using at most \(T\) commands. Its command kernels are time homogeneous. All persistent information available to it is counted; it receives only the next command, with no external clock or access to the observer’s stored transcript. Stochastic transitions are primitives, so this measures persistent memory dimension rather than bit-level implementation cost.

**Conjecture.**
\[
\boxed{N_*(T)=\Theta(T^{1/3}).}
\tag{5}
\]

Equivalently, the required worst-case persistent memory is
\[
\log_2N_*(T)=\tfrac13\log_2T+O(1)
\]
bits.

There is a constructive reason to believe the upper bound.

Choose an even phase-grid size \(N=2q\), where \(q\) is a Fibonacci denominator approximating \(\alpha\). The grid spacing is \(h=2\pi/N\). The angle \(\theta\) lies within \(O(N^{-2})\) of a grid increment.

Randomly choose between the two neighboring grid increments, with probabilities chosen so that their mean complex phase equals
\[
r_Ne^{i\theta}.
\]
If \(d\in[0,h]\) is the offset of \(\theta\) between those increments, elementary chord geometry gives
\[
r_N=\frac{\cos(h/2)}{\cos(d-h/2)}.
\]
Here \(\min(d,h-d)=O(N^{-2})\), hence
\[
1-r_N=O(N^{-3}).
\]

The simulator stores the current grid phase. At measurement, it outputs \(0\) with probability \((1+\cos\phi)/2\), then resets its phase to \(0\) or \(\pi\) according to the outcome.

After \(k\) rotations following a measurement, its measurement probability differs from the ideal probability by at most
\[
\frac{1-r_N^k}{2}
\le\frac{k(1-r_N)}2.
\]
A sequential coupling, valid for adaptive policies, bounds the total transcript error by
\[
\frac{T(1-r_N)}2=O(T/N^3).
\]
Fibonacci denominators have bounded successive ratios, yielding
\[
N_*(T)=O(T^{1/3}).
\]

**The conjectural part is the matching lower bound against every classical stochastic simulator.** The exact eigenvalue argument above does not prove it: finite-horizon approximation may exploit transient behavior and nonnormal matrices.

Existing work already establishes quantum processes with no finite classical realization and lower bounds for some noisy variants. Claiming that qualitative separation as new would be wrong; see [Fanizza, Lumbreras, and Winter, *Quantum theory in finite dimension cannot explain every general process with finite memory*](https://arxiv.org/abs/2209.11225). Recent work also studies dimension–word-length tradeoffs for bounded Hankel tables, with a different optimization objective; see [Zhao’s preprint](https://arxiv.org/abs/2610.21797).

The proposed addition is the sharp growth rate for **one fixed controlled qubit process**, measured by the distance between complete adaptive transcript laws. Neither cited result supplies that statement. Whether another result already implies it remains unverified.

**4. Verdict on the founders’ conjecture**

As stated, it is **ill-posed**: “certain constraints” and “perfectly reproduce” carry almost all its mathematical content.

More precisely:

| Interpretation | Verdict |
|---|---|
| Every simulated universe must differ observably from every fundamental universe | **False.** Exact deterministic implementations already provide counterexamples. |
| Computable observation kernels, fresh random bits, unrestricted host time and growing memory, equality in law | **False.** The emulation theorem applies. |
| Fixed finite classical persistent memory, restricted interface, ideal irrational qubit rotation | **True.** The finite-state theorem applies. |
| Fixed deterministic generator with at most \(b\) seed bits, reproducing \(n\) independent fair bits | **True as a distributional obstruction.** Its output support has at most \(2^b\) elements. |
| Every deterministic computable generator, with no resource bound, versus fair randomness | **Measure-theoretically separated, but no universal effective eventual classifier of the stated kind exists.** |
| A restricted simulator cannot match a target, therefore the target is fundamental | **Invalid inference** unless the restricted class exhausts all possible external implementations. |

For the finite-seed example, if \(Q_n\) is the generator’s output law and \(U_n\) is uniform on \(n\)-bit strings,
\[
\operatorname{TV}(Q_n,U_n)\ge 1-2^{b-n}.
\]
Take the event consisting of the generator’s support. Turning this bound into an implementable test requires that the observer can recognize that support.

Likewise, a known probability discrepancy becomes statistically detectable under independently repeatable preparations. If two hypotheses predict Bernoulli probabilities separated by \(\delta>0\), thresholding the empirical mean from \(m\) independent trials gives each error probability at most
\[
e^{-m\delta^2/2}.
\]
Neither independent resets nor knowledge of the hypotheses comes for free.

Three frequently suggested arguments need qualification:

**Quantum randomness.** Bell-based randomness certification operates under physical assumptions about the devices, inputs, and adversary. It does not establish that an external implementation cannot exist. A host can itself use randomness, and the certification assumptions need not constrain a coordinator outside the simulated physical model. The relevant certification framework is exemplified by [Pironio et al., *Random Numbers Certified by Bell’s Theorem*](https://arxiv.org/abs/0911.3427).

**Computational complexity.** A lower bound on simulation time matters only when host computation is constrained relative to something observable. Exponential host computation per internal second is compatible with an internally normal clock.

**Self-reference and incomputability.** An impossibility of universally predicting a system’s future is not an impossibility of executing its evolution. A noncomputable observable rule would exclude ordinary computable implementations of that rule, but identifying such a rule from observations requires a separate argument. No finite binary record establishes its own infinite continuation’s noncomputability.

The founders’ most defensible reformulation is therefore:
\[
\text{Some operational processes lie outside specified implementation classes.}
\]
That is true, and can be mathematically substantive. Whether an observer can discover the exclusion is a further question about testing and effective access.

**5. Weakest point of my analysis**

The weakest bridge is from a formally specified simulator class to justified claims about an unknown external host.

For example, the qubit memory result assumes that the simulator cannot consult the observer’s memory. A host implementing the entire universe might read the observer’s counter or experimental plan and use it as storage. The bound then applies to the wrong architecture. Similarly, nothing here establishes that a possible host must obey our internal resource bounds or physical laws.

The operational formalization also deliberately leaves “has no external implementation” outside the observation kernels. That is appropriate if implementation is an ontological property, but it means mathematics alone cannot select the intended ontology.

Within the mathematics, the least secure claim is the conjectured \(\Omega(T^{1/3})\) lower bound. Its proof and its novelty remain unresolved here; neither is needed for the exact-emulation theorem or the conditional verdict.
