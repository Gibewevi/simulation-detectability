# Cycle 1 — codex attacks claude's exploration

## Verdict

**FLAWED.**

The concern about a host learning the verifier’s secrets is valid. The sharp CHSH bound also survives. But the computational detection framework has a fatal quantifier error: its pointwise supremum over PPT machines permits a different machine to hard-code the answers at every input length.

Several further claims conflate acceptance with transcript simulation, marginal uniformity with independence, and uniform computation with absence of precomputation. The proposed characterization “detection ⇔ P8 ∨ P9” is not established. Some claimed novelty is already covered explicitly by existing work.

## Errors and counterexamples

**Foundational error: D4 eliminates the intended computational separations.**

Fix an input length \(n_0\). For every coin string \(r\), store an accepting response transcript whenever one exists. A single uniform machine can contain this entire finite table, use it at \(n_0\), and return a default response at every other length.

This machine is polynomial-time: its enormous description and its exceptional running time at \(n_0\) are constants belonging to that machine. Cryptographic hardness does not prohibit finitely many exceptional lengths.

Consequently, writing
\[
a_n=2^{-m(n)}
 \bigl|\{r:\exists\vec o,\ V_n(r,\vec o)=1\}\bigr|,
\]
we have
\[
\sup_{h\in H_1\cap\mathrm{PPT}}\operatorname{Pass}_h(E_n)
=a_n
\ge \operatorname{Pass}_F(E_n).
\]
Thus D4 gives nonpositive advantage against \(H_1\), and therefore against \(H_2\) and \(H_3\), at every length. For \(H_0\), hard-coded finite approximations to the honest response kernels produce the analogous problem.

The intended asymptotic condition needs the order
\[
\exists E\;\forall h\in\mathrm{PPT}\;\exists N_h\;
\forall n\ge N_h:\quad
\operatorname{Pass}_F(E_n)-\operatorname{Pass}_h(E_n)\ge\varepsilon(n).
\]
D4 instead requires a common threshold before quantifying over hosts.

Alternatively, use a concrete circuit-size or universal-machine resource budget that charges for descriptions and advice. Merely saying “PPT” does not supply such a budget.

**Claim 1 — Inclusions correct; strictness examples defective; unbounded collapse needs qualification.**

The inclusions follow as stated. However:

- \(H_0\subsetneq H_1\) as transcript-law classes requires no cryptography. Let the observer retain a secret uniform bit \(r\), send a constant action, and receive \(o\). An \(H_1\) host can ensure \(o=r\); an \(H_0\) host cannot. This remains true with unlimited computation.
- \(H_2(0)\subsetneq H_3\) likewise needs no assumption: \(H_3\) can output \(r=0^m\), whereas \(H_2(0)\) must preserve the uniform marginal.
- Therefore the *law classes* do not collapse for unbounded hosts. The narrower statement that computable quantum experiments can be reproduced by sufficiently powerful classical hosts is defensible.

The DLP planter does **not** produce exactly uniform coins as written. Set
\[
c_h=|\operatorname{enc}^{-1}(h)|.
\]
Sampling \(h\) uniformly and then sampling uniformly from its fiber gives
\[
\Pr[r]=\frac{1}{q\,c_{\operatorname{enc}(r)}},
\]
which equals \(2^{-m}\) only when all fibers have the required equal size.

There are additional concrete problems:

- \((r\bmod p)^2=0\) when \(p\mid r\), so the proposed encoding does not always land in \(QR_p\).
- An overhead of 128 bits gives a fixed statistical-error bound, not an asymptotically negligible one.
- Exact rejection sampling and expected polynomial time must be distinguished from strictly bounded PPT.

Kalai’s factoring sampler supports an expected-time planting result. Truncation can support an approximate bounded-time result, but the asserted exact \(H_2(0)\) conclusion needs separate justification.

**Claim 2 — Generic lemma correct; protocol-wide conclusions exceed the proof.**

The conditional-sampling lemma is immediate and valid: if \(C(r)\) samples the honest conditional transcript, an \(H_1\) host can run \(C\).

The displayed two-branch Hadamard calculation is also correct for the stated state. For the concrete LWE construction, classical sampling of the relevant noise distributions and trapdoor inversion provide a credible route to the proposed sampler.

Nevertheless:

- General NTCF definitions provide efficient *quantum* range-superposition preparation. That alone does not guarantee efficient classical sampling and evaluation of every density used in this proof.
- Protocol-specific approximation errors, repetition, postselection and reported outputs still require an audit.
- Possession of verifier coins does not generically make finding an accepting transcript easy. That is a search problem.
- The Mahadev argument needs an explicit attack against a specified verification protocol. Choosing favorable outcomes for a known local Hamiltonian term does not establish simulation of arbitrary decoded computation statistics.
- Even if acceptance can be forced, reproducing **exactly** \(\operatorname{Pass}_Q\) by deliberately failing requires an efficient way to sample that probability. None is supplied.

The defensible conclusion is protocol-specific loss of soundness under secret leakage, not a theorem covering every protocol “built on” trapdoor claw-free functions.

**Claim 3 — Definitional statements correct; the zero-knowledge characterization is overstated.**

Part (a) follows from the definition and marginalization of TV distance. Part (b) is the elementary characterization of a supremum, subject to fixing the asymptotic quantifiers.

But verdict-level undetectability is **not equivalent** to honest-transcript simulatability.

For example, let \(V\equiv1\) and let the honest output distribution be hard to sample classically. Every host passes, although an efficient honest-view simulator need not exist. A nonconstant verifier can exhibit the same problem by ignoring a hard-to-sample part of the transcript.

Thus:

- Efficient transcript simulation suffices for undetectability.
- Failure of transcript simulation does not establish an operational detector.
- “Failure of honest-verifier zero knowledge” is not the promised verdict-level characterization.

The factoring conclusion is reasonable for the specific experiment reporting a canonical factorization of a jointly sampled integer. It is not a statement about every factoring experiment or every quantum transcript.

Likewise, a central host can efficiently simulate the fixed CHSH correlations. Central access does not automatically make arbitrary quantum Bell experiments efficiently classically samplable.

**Claim 4 — Vacuous as written; a corrected, known implication survives.**

Under the pointwise supremum in the statement, its premise cannot hold: the \(H_1\) table construction already achieves the optimal acceptance attainable with uniform coins.

After replacing that premise with a per-algorithm eventual gap, the distributional-inversion argument is substantive and essentially correct. An inverter for the coin projection of the planter allows an \(H_1\) solver to recover a compatible planter seed and its witness.

The extensions require correction:

- Absence of OWFs supplies appropriate inversion on infinitely many lengths. It does not automatically give an eventual bound at every sufficiently large length.
- Therefore the stated “every average-case quantum advantage is an \(H_2\)-detector” conclusion needs precise a.e./i.o. quantifiers.
- Existence of OWFs does not imply that a particular relation is plantable. The claimed “exactly those” classification does not follow.
- The nonuniform version needs a separately defined security model; “an auxiliary-input OWF” is not an automatic conclusion.

This is an application of the Impagliazzo–Luby distributional-inversion theorem, not a new cryptographic dichotomy.

**Claim 5 — Stored-transcript argument correct; untestability claim too broad.**

Part (a) is correct provided the entire transcript has polynomial length. An accepted transcript can be stored as advice. This proves an acceptance-level impossibility and does not reproduce the honest transcript distribution.

Part (b) should say:

> No finite experiment in this model uniformly certifies the proposed restrictions against all unrestricted \(H_3\)-PPT/poly hosts.

It does not show that biased randomness is never statistically detectable, that restricted subclasses cannot be rejected, or that arbitrary infinite-history tests are impossible.

Part (c), after repairing D4, is essentially a reformulation as unary, polynomially balanced search. The relation version of the quantum/classical complexity classes must be defined. The padding remark should specify its resulting exponential-time classes.

Also, once the experiment is explicitly a uniform polynomial-size quantum computation, its QPT implementation follows from that model. A separate Church–Turing thesis is needed only when connecting the model to physical devices.

**Claim 6 — Uniform ROM reduction survives; advice-resistant result is unproved; the biconditional fails.**

Part (i)’s embedding
\[
H(r_j)=h^\star g^{t_j}
\]
is a valid standard random-self-reduction for a fixed adversary with a bounded query/time budget. A successful queried output reveals \(\log_g h^\star\); an unqueried output succeeds with probability \(1/q\).

That is a random-oracle theorem. It is not a theorem about a fixed efficiently computable hash function.

Part (ii) has a serious conditioning gap. The inference
\[
\Pr[r\in T]\le |T|/2^m+\varepsilon_f
\]
is justified for a fixed set \(T\) under the stated marginal bound. It need not hold when \(T\), the advice and \(r\) are correlated.

If faithfulness is averaged over preprocessing randomness, a counterexample is immediate:

1. During unbounded preprocessing, choose \(r\) uniformly.
2. Compute \(x=\log_g H(r)\).
3. Store \((r,x)\) as advice.
4. Output it during the experiment.

The averaged marginal of \(r\) is uniform and acceptance is one. Conditional on the stored advice, \(r\) is a point mass.

If faithfulness instead means uniformity for each fixed oracle and advice string, this example is excluded—but that stronger interpretation must be explicit, and the presampling reduction must preserve it. The supplied proof does not establish this.

The cited presampling theorem also has an error parameter:
\[
\varepsilon_{\mathrm{AI}}\le2\varepsilon_{\mathrm{BF}}+\eta,
\qquad
P\ge(S+\log(1/\eta))T_{\mathrm{combined}}.
\]
It does not automatically preserve a restriction on the adversary’s output marginal. See Coretti–Dodis–Guo–Steinberger, [Theorem 6](https://cs.nyu.edu/~dodis/ps/presampling.pdf).

The title “detection ⇔ P8 ∨ P9” is therefore unsupported. Even beyond this gap, these two postulates do not exhaust possible restrictions. For example, under EDL, \(E_{\mathrm{expl}}\) remains hard against hosts with arbitrary \(O(\log n)\)-bit advice: a uniform solver could enumerate every advice string and verify the resulting candidate answers. This permits both coin control and some unrestricted preprocessing.

EDL itself is a strong additional assumption. Average-case DLP hardness does not establish hardness of the chosen explicit target.

**Claim 7 — Main bound and tightness correct; information-theoretic novelty claim refuted.**

Parts (a)–(c) are correct. The stated strategy loses exactly at its designated setting, and the mass-transfer construction gives the claimed TV distance and score.

Three qualifications matter:

- “Exactly” describes the threshold for a **worst-case class constrained by \(\delta_\nu\le d\)**. It does not characterize every individual host: a host with large setting dependence may still score poorly.
- The Pinsker consequence is correct but not sharp.
- The claimed open gap concerning mutual information is already settled for D7’s unrestricted measurement-dependent model.

For uniform settings and CHSH winning probability \(p\in[3/4,1]\), the sharp minimum is
\[
I_{\min}(p)=2-h_2(p)-p\log_2 3
\quad\text{bits}.
\]
At the quantum value this is approximately \(0.046274\) bits, compared with the proposed Pinsker bound of \(0.030941\) bits. This is covered by Hall–Branciard, [*Measurement-dependence cost for Bell nonlocality*, Physical Review A 102, 052228 (2020)](https://arxiv.org/abs/2007.11903).

The finite-sample statement also needs conditionally uniform settings and appropriate conditional mean bounds under **both** hypotheses. Unconditional means are insufficient. For example, choose one uniform setting pair and reuse it forever, with \(A=B=0\). Each round has uniform marginal settings and a setting-blind hidden variable, but the empirical winning rate equals one with probability \(3/4\), independently of the number of rounds.

The proposed Lean statements need a fidelity correction: `exact_reproduction` presently accepts arbitrary signed \(P\) and does not assert that its constructed \(\mu\) is a probability distribution. It proves a coordinate identity. Add normalization and nonnegativity assumptions and conclusions.

**Claim 8 — Correct obstruction; interpretive conclusion needs narrower wording.**

An overlapping fundamental/host transcript law indeed precludes the stated uniform positive gap. This is elementary statistical non-identifiability.

Moreover, a large value of the defined advantage supports rejection of the specified host class. It does not identify the world as simulated.

The warning about T0.8 is appropriate, but the repository already explicitly defines “simulated” as membership in a chosen stream class and notes the observer’s noncomputability. This is a limitation of the interpretation, not a refutation of T0.8.

**Claim 9 — Finite approximation reasonable; polynomial-class and limit claims need repair.**

For uniformly described circuits over a fixed finite algebraic gate set, classical approximation to any prescribed finite accuracy is standard.

However,
\[
2^{cL}=T^{cL/\log_2T}
\]
does not establish a polynomial-time simulation family when \(L=L(T)\) grows. The exponent then depends on \(T\).

The finite-evidence conclusion is better justified by hard-coding. It also undermines the claim that fixing only a degree \(k\) makes finite refutation possible: \(O(n^k)\) still permits arbitrary constants and finite exceptional behavior. Concrete bounds must charge relevant constants, descriptions and preprocessing.

The proposed probabilistic limit conjecture does not follow from Cycle 0. A single randomized polynomial-time host can generate fair independent bits and hence produce noncomputable streams almost surely. Counting host programs does not make their possible output streams countable. A theorem about stochastic laws requires its own definitions and proof.

**Claim 10 — Genuine questions mixed with restated assumptions.**

Part (a) is essentially a direct hardness assumption about the desired planting task. That is legitimate as a conjecture, but it supplies no independent explanation of why detection should hold.

Additional specifications are needed:

- A uniform infinite group family and its generation cost.
- The exact hash-to-group algorithm.
- Quantification over circuit size and advice.
- The corrected asymptotic security order.

RFC-style finite lists of safe-prime groups do not establish an efficiently generated asymptotic family.

Part (b) is protocol-dependent. If the honest view includes outputs of arbitrary requested BQP computations, statistical classical simulation would entail substantial quantum-sampling consequences. If only verification messages are included, a separate analysis is needed. “No efficient test distinguishes” and “efficient TV simulation exists” are different claims.

**Claim 11 — Physical hypotheses, with a repository conflict.**

These should remain modelling assumptions, not consequences of the preceding arguments.

The proposed P8 identifier is already assigned to the bounded-memory command-interface assumption in [HYPOTHESES.md](/research/HYPOTHESES.md:15). It must not be silently repurposed.

Uniform PPT does not mean “no dry run, no pause, no precomputation.” It permits polynomial computation allocated in any fashion. PPT/poly permits arbitrary advice, including advice with no computable generating procedure. These are complexity classes, not literal scheduling postulates.

## Hidden assumptions

- **Polynomial total transcript size.** Polynomial-time action and verdict functions alone do not bound the number of rounds or all response lengths. Claim 5 needs this explicitly.
- **A single asymptotic experiment family.** The observer, host and group descriptions need uniformity conditions. Separate length-indexed transcripts need not describe one consistent growing universe.
- **Faithfulness conditional on public setup.** The oracle, advice, preprocessing randomness and observer coins require an explicit joint distribution. Marginal uniformity cannot substitute for every required independence condition.
- **Efficient classical cognition and trusted records.** MC1 is a modelling choice. Its necessity does not establish that physical observers satisfy it.
- **Quantum resources.** State preparation, gate accuracy, fault tolerance and the cost of producing requested instances belong in the experiment model.
- **Resource accounting.** Pauses being internally invisible does not imply that external computation is physically free. Conversely, forbidding pauses does not itself establish a polynomial resource bound.
- **Host architecture.** Simulated spacelike separation does not imply separation of the host’s computations.
- **Exhaustive alternatives.** Rejecting a classical host model identifies neither simulation nor fundamental reality unless the alternative physical-law class is independently justified.

## Prior work

- **Yamakawa and Zhandry, FOCS 2022**, [*Verifiable Quantum Advantage without Structure*](https://arxiv.org/html/2204.02063v3). Particularly relevant: their Remark 1 explicitly explains why a nonuniform adversary can hard-code a noninteractive proof, while a public random challenge permits a two-message construction. This substantially overlaps the proposed advice/randomness design principle.
- **Impagliazzo and Luby, FOCS 1989**, [*One-way Functions Are Essential for Complexity Based Cryptography*](https://doi.org/10.1109/SFCS.1989.63483). The distributional-inversion theorem supplies Claim 4’s mathematical mechanism.
- **Kalai, Journal of Cryptology 16, 2003**, [*Generating Random Factored Numbers, Easily*](https://www.cs.cmu.edu/afs/cs/user/akalai/genfactor/web/factor/factor.html). Already provides the joint integer/factorization sampling phenomenon.
- **Bell (1964), CHSH (1969), and Hall–Branciard (2020).** The locality obstruction is established Bell theory; Hall–Branciard gives the sharper information tradeoff above. Originality of the particular average-TV presentation remains unestablished.
- **Brakerski–Christiano–Mahadev–Vazirani–Vidick, FOCS 2018**, [*A Cryptographic Test of Quantumness and Certifiable Randomness from a Single Quantum Device*](https://arxiv.org/abs/1804.00640), and **Kahanamoku-Meyer–Choi–Vazirani–Yao, Nature Physics 18, 2022**, [*Classically verifiable quantum advantage from a computational Bell test*](https://arxiv.org/abs/2104.00687). Their security models must be checked before transferring conclusions to a host with verifier access.
- **Goldwasser–Micali–Rackoff, SIAM Journal on Computing 18, 1989**, [*The Knowledge Complexity of Interactive Proof Systems*](https://doi.org/10.1137/0218012). The simulation paradigm is established; redefining honest-view sampling does not establish a new equivalence with verdict-level detection.
- **Canetti–Goldreich–Halevi, STOC 1998; JACM 2004**, [*The Random Oracle Methodology, Revisited*](https://arxiv.org/abs/cs/0010019). Random-oracle security does not generally survive replacement by an explicit hash function.

There is a useful synthesis here, but no demonstrated basis for assigning medium mathematical originality to the claimed characterization.

## Salvage

**A sharp finite Bell theorem survives.**

For normalized finite distributions and deterministic local responses, define
\[
d=\frac14\sum_{x,y}\operatorname{TV}(\mu_{xy},\nu).
\]
Then
\[
p_{\mathrm{win}}\le\min\{1,\tfrac34+d\}.
\]
For every \(d\in[0,1/4]\), equality is attainable with four hidden-variable states.

The proof is the proposed one: each deterministic local strategy wins at most three settings; changing a distribution changes the expectation of a \([0,1]\)-valued function by at most its TV distance. The supplied construction proves sharpness.

There is also a valid finite-sample extension. Assume that, conditional on every past history:

1. settings are uniform;
2. the host’s dependence bound is at most \(d\);
3. the honest quantum experiment’s winning probability is at least \(p_Q>3/4+d\).

With threshold halfway between these means, each error probability is at most
\[
\exp\!\left[-\frac{N}{2}
  \left(p_Q-\tfrac34-d\right)^2\right].
\]
These are explicit probabilistic assumptions, not consequences of a one-round expectation bound.

**A corrected planting theorem also survives.**

Let a uniform PPT planter \(P_n\) output \((r,w)\), with coin marginal within \(\varepsilon_f(n)\) of uniform, and acceptance probability \(p_P(n)\). Suppose a polynomial \(q\) exists such that every uniform PPT solver \(A\) eventually satisfies
\[
\Pr_{r\sim U}[R_n(r,A(1^n,r))]
\le p_P(n)-\varepsilon_f(n)-1/q(n).
\]
Then one-way functions exist.

Indeed, distributionally inverting the planter’s coin projection with error below \(1/(2q(n))\) would yield a solver contradicting that gap. Impagliazzo–Luby supplies the conversion to ordinary one-way functions. This is a meaningful application of known mathematics.

Both results concern explicitly restricted formal models. Neither proves that our Universe is simulated, that its randomness has the required independence, or that a possible host obeys the assumed architecture or budget. No result in this audit is claimed as Lean-verified.
