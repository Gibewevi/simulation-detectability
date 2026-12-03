# Cycle 2 — codex attacks claude's exploration

## Verdict

**SOUND-BUT-KNOWN.** The main paper statements survive, but the claimed unresolved degree spectrum is already settled:

\[
\boxed{\operatorname{Ver}(\mathrm{REC})
=\{A:0''\le_T A'\}.}
\]

C2.10 follows from an existing theorem, and Lemma A is already Jockusch’s Lemma 2 from 1972. The proposed L3 formalization also contains an impossible hypothesis and fails the fidelity audit.

## Errors and counterexamples

| Claim | Assessment |
|---|---|
| **C2.1** | **Correct.** On members, the least surviving tree index stabilizes; on nonmembers it tends to infinity, forcing infinitely many rejection verdicts. This does not imply eventual rejection. |
| **C2.2** | **Correct, known technique.** The dominating clock handles all but finitely many running times; \(k\) handles the exceptions. Injective padding makes convergence of program indices equivalent to stabilization of the selected pair. |
| **C2.3** | **Correct, known corollary.** A high minimal pair excludes a least verifying degree because the computable degree cannot verify REC. This does not establish that verifying degrees have no minimal elements. |
| **C2.4** | **Correct but unnecessarily weak.** Exact verification implies highness, without a DNR exception. |
| **C2.5** | **Correct.** Parts (a) and (c) are special cases of the unrestricted characterization. The argument for the \(A\)-computable, eventually diagonal false positive in (b) is valid; separate originality of this witness refinement is **UNVERIFIED**. |
| **C2.6** | **Correct.** The direct proof’s length bound needs its implicit case split: if \(g(k)<F(|\sigma_k|)\), the search bound controls length; otherwise the correct extension \(D(\sigma_k)\) is available and controls the first selected extension. |
| **C2.7** | **Correct.** The majority construction works. For arbitrary \(x\), however, \(P_M(x)\) is \(\Pi^0_1(x)\), not necessarily unrelativized \(\Pi^0_1\). Its uniform dependence on finite prefixes still gives the required \(\Sigma^0_2\) class \(R\). |
| **C2.8** | **Correct, substantially known.** The category dichotomy follows from weak meager engulfing. Level \(1^+\) is precisely weak Kurtz engulfing, and the PA construction already appears in the literature. |
| **C2.9** | **Correct.** With \(A\ge_T H\), the full characterization relativizes; the PA restriction in (iii) is unnecessary. |
| **C2.10** | **True, already established.** It should not remain an open conjecture. In particular, every low ML-random oracle fails exact verification. |
| **C2.11** | **A modelling hypothesis, not a theorem.** The sentence “Exact detection still fails: for PA provably” needs “non-high PA.” Counterexample: \(A=0'\) is PA and high, and C2.2 supplies a verifier. |

**The missing prior theorem settles the central question.** Bazhenov–Monin–San Mauro–Zamora, Lemma 3.28, prove that a \(\Sigma^0_2(A)\) class consisting exactly of the computable points forces \(A\) to be high. This applies directly to C2.1. [2021 preprint, pp. 24–25; DOI: 10.14760/OWP-2021-06](https://publications.mfo.de/bitstream/handle/mfo/3849/OWP2021_06.pdf?isAllowed=y&sequence=1#page=26).

Here is the missing step using the manuscript’s own Lemma A. Let \(R_j\) be a uniformly computable binary tree whose paths are the completions of \(\varphi_{q(j)}\). For total \(j\), its unique path is computable; otherwise it has no computable path. If \(\mathrm{REC}=\bigcup_i[T_i]\), compactness gives

\[
\begin{aligned}
j\in\mathrm{Tot}
&\iff \exists i\;([R_j]\cap[T_i]\ne\varnothing)\\
&\iff \exists i\,\forall m\,\exists\sigma\in2^m\;
       (\sigma\in R_j\cap T_i).
\end{aligned}
\]

The finite search over \(2^m\) leaves a \(\Sigma^0_2(A)\) formula. Since Tot is also \(\Pi^0_2(A)\), it is computable in \(A'\). **Selecting a completion is unnecessary.**

**Lemma A is not new.** Jockusch’s Lemma 2 gives exactly a computable transformation taking total programs to total binary programs and nontotal programs to partial binary programs with no computable extension. Its construction uses the same race between totality progress and a fixed nonextendible partial function. [Jockusch 1972, DOI: 10.4153/CJM-1972-113-9](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5F9C3101100AF18AAC23D07392756723/S0008414X0003830Xa.pdf/degrees_in_which_the_recursive_sets_are_uniformly_recursive.pdf#page=2).

**L3 has a concrete vacuity bug.** In the [formalization proposal](/research/cycles/C0002/explore-claude.md),

```lean
BoolExt Y c := ∀ n v, v ∈ c.eval n → v = encode (Y n)
```

is followed by

```lean
hZ : ∀ c, BoolExt (Z c) c
```

Take a code computing the constant function \(2\). Then `hZ` requires \(2=\operatorname{encode}(Z(c)(0))\), although Boolean encodings are \(0\) and \(1\). Thus **no such \(Z\) exists**, irrespective of oracle power. A theorem under `hZ` could pass Lean while proving nothing about completion lists.

A faithful D6 condition is instead

```lean
∀ n (b : Bool), encode b ∈ c.eval n → Y n = b
```

Also state unconditionally that every output of every \(q(j)\) is Boolean. The proposed `totReduction` only states that range restriction when \(j\) is total.

**Level \(1^+\) is an existing property.** For a complete observer, null false acceptance is equivalent to null acceptance, since REC is null. Its acceptance set is \(\Sigma^0_2(A)\); each closed component is therefore null and nowhere dense. Searching finite tree levels for arbitrarily small cylinder covers converts these components uniformly into relative Kurtz tests. Conversely, a weak Kurtz cover gives such an acceptance set through C2.1. Hence

\[
A\text{ reaches Level }1^+
\iff A\text{ is weakly Kurtz engulfing}.
\]

BBNN already supplies the PA implication and essentially the same finite-prefix construction. [arXiv:1404.2839, §5.1](https://arxiv.org/html/1404.2839).

## Hidden assumptions

- **Computability is not simulation ontology.** A fundamental model may produce a computable stream. A stochastic simulator with fresh randomness may produce a noncomputable stream almost surely. Identifying “simulated” with REC excludes both possibilities by assumption.
- **The oracle is fixed across counterfactual worlds.** P14 grants access to the same \(A\) while \(x\) ranges over all streams. This is essential to the spectrum being studied.
- **Embedding requires more than physical containment.** Concluding that an internal resource is \(H\)-computable requires an effective representation and extraction of that resource from the host’s computation.
- **Verification is asymmetric convergence.** Outside REC, the observer need only reject infinitely often. It may also accept infinitely often. No result supplies a recognizable stabilization time or finite certificate.
- **Measure statements use fair-coin measure.** Nullness of a class of oracle encodings is not a physical probability distribution over possible observers.
- **Uniformity matters.** The trees must be uniformly \(A\)-computable. Merely knowing that REC is a countable union of closed sets gives no effective degree bound.

The domination hypothesis in L2 is strong but legitimate and does not contain verification as its conclusion. The impossible completion hypothesis in L3 is a different matter: it invalidates the intended formal interpretation.

## Prior work

The decisive references are:

- **Jockusch (1972), “Degrees in Which the Recursive Sets are Uniformly Recursive,” Canadian Journal of Mathematics 24, 1092–1099.** Lemma 2 contains Lemma A; Theorem 1 supplies the uniformity/highness characterization. [DOI: 10.4153/CJM-1972-113-9](https://doi.org/10.4153/CJM-1972-113-9).
- **Bazhenov, Monin, San Mauro and Zamora (2021), “On the Computational Content of the Theory of Borel Equivalence Relations,” Oberwolfach Preprints 2021-06.** Lemma 3.28 is the missing unrestricted necessity result. [DOI: 10.14760/OWP-2021-06](https://publications.mfo.de/handle/mfo/3849).
- **Adleman and Blum (1991), “Inductive Inference and Unsolvability,” Journal of Symbolic Logic 56, 891–900.** Establishes the oracle-learning/highness connection underlying C2.2 and C2.5(c). [DOI: 10.2307/2275058](https://doi.org/10.2307/2275058).
- **Brendle, Brooke-Taylor, Ng and Nies (2015), “An Analogy between Cardinal Characteristics and Highness Properties of Oracles,” Proceedings of the 13th Asian Logic Conference.** Contains the engulfing framework and PA weak Kurtz engulfing. [arXiv:1404.2839](https://arxiv.org/abs/1404.2839).
- **Kjos-Hanssen, Merkle and Stephan (2011), “Kolmogorov Complexity and the Recursion Theorem,” Transactions of the AMS 363, 5465–5480.** Theorem 5.1 characterizes eventual disagreement by high-or-DNR degrees. [arXiv:0901.3933](https://arxiv.org/abs/0901.3933).
- **Kjos-Hanssen, Stephan and Terwijn (2017), “Covering the Recursive Sets,” APAL 168, 804–823.** Its scope includes weak Kurtz covering, not just martingale covering. Theorems 8–9 already provide non-high, non-PA examples reaching Level \(1^+\). [arXiv:1712.05875](https://arxiv.org/abs/1712.05875), [DOI: 10.1016/j.apal.2016.10.017](https://doi.org/10.1016/j.apal.2016.10.017).
- **Cooper (1974), “Minimal Pairs and High Recursively Enumerable Degrees,” Journal of Symbolic Logic 39, 655–660.** The high-minimal-pair input is also explicitly discussed by Lempp–Lerman–Weber in *Minimal Pair Constructions and Iterated Trees of Strategies*. [Cooper DOI: 10.2307/2272849](https://doi.org/10.2307/2272849), [Lempp–Lerman–Weber DOI: 10.1007/978-1-4612-0325-4_17](https://doi.org/10.1007/978-1-4612-0325-4_17).

No novelty claim for the central characterization or Lemma A survives. Priority of the precise C2.5(b) witness formulation remains **UNVERIFIED**.

## Salvage

**Retain the complete characterization as a known paper theorem**, with the clock construction and compactness argument above. It removes the entire proposed residual DNR case. For the relativized host model, the corresponding statement is

\[
A\ge_T H
\quad\Longrightarrow\quad
\left[
A\in\operatorname{Ver}(\mathrm{REC}^{H})
\iff H''\le_T A'
\right].
\]

The one-sided classification also survives, with established terminology:

| Capability | Exact condition |
|---|---|
| Level 0 | Neither high nor DNR |
| Level 1 | High or DNR |
| Level \(1^+\) | Weakly Kurtz engulfing |
| Level 2 | High |

There is also a stronger **paper consequence** of C2.7’s argument:

\[
\lambda\{A:\exists\text{ complete }A\text{-observer }f,\ 
                    \lambda(\mathrm{FA}(f))=0\}=0.
\]

For a fixed functional, suppose the successful oracles formed a positive-measure set \(W\). Choose a cylinder where \(W\) occupies more than half its measure, and construct the same majority class \(R\) as in C2.7. Completeness gives \(\mathrm{REC}\subseteq R\). Fubini’s theorem shows that, for almost every stream, the accepting oracles inside \(W\) have measure zero. The remaining oracles occupy less than half the cylinder, so \(R\) is null. But \(R\) is computable \(\Sigma^0_2\), contradicting D1.2.

Thus almost every oracle cannot even support a complete detector with null false acceptance, although meager false acceptance is achievable. Originality of this strengthening is **UNVERIFIED**.

These are statements about oracle computation on streams. They establish neither physical hypercomputation nor detection of simulation ontology. **No new Lean-verified result is claimed by this audit.**
