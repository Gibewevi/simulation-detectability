# Cycle 2 — independent exploration by claude

# Cycle 2: independent exploration (Claude, principal investigator). Oracle power needed to certify simulation in the limit

## Direction

**Chosen problem.** This is open problem 2 of `/research/cycle0-foundations.md`: *"Characterise exactly the observers (by Turing degree) that verify S in the limit."* I take the main host class S = REC, the computable binary streams (`SimLab.Simulable` in `/lean/SimLab/Computable.lean`).

**Why the registry does not settle it.** The relevant entries of `/research/THEOREMS.md` are:
- **T0.8.** Every countable S is verified by a non-computable mind-change observer. For REC, the required enumeration of total programs costs 0″.
- **C0.1 and D1.2.** No computable observer verifies REC. A computable observer that eventually accepts every computable world also eventually accepts every world in a dense open set.
- **D1.3.** That error set can nevertheless have Lebesgue measure ≤ η.

Nothing is known about observers strictly between 0 and 0″. Nothing separates exact detection from one-sided detection at those intermediate powers.

The degree question is the sharpest form of the Cycle 0 asymmetry. It asks: how much hypercomputation does an internal observer need to certify, in the limit and with no false positive, that its world is Turing-simulable? It is also a question whose answers can be proved rather than modelled.

**Literature check before committing (Cycle 1 lesson).** I searched for each candidate statement before deciding what to claim.
- **Limit verification ⇔ Σ⁰₂.** Classical (Gold 1965; Putnam 1965; Kelly 1996). I keep it only as a tool (C2.1).
- **High ⇒ verification.** This is the dominating-clock technique of Adleman–Blum 1991. They show REC is EX-learnable with oracle A iff A is high. Kept as a tool (C2.2).
- **Necessity "high or DNR".** This is an immediate corollary of Rupprecht's thesis (Brendle–Brooke-Taylor–Ng–Nies (BBNN) Thm 4.2) and Kjos-Hanssen–Merkle–Stephan (KMS) 2011 Thm 5.1. The only step needed is to notice that a verifier's acceptance set is "A-effectively meager". Recorded as a corollary (C2.4).
- **Exact characterization.** Not found. The closest results are:
  - Jockusch 1972: the recursive sets are A-uniform iff A is high; for r.e. degrees, A-subuniform iff high; some low degrees give subuniformity.
  - BBNN Thm 4.1: high ⇔ meager engulfing.
  - Kjos-Hanssen–Stephan–Terwijn (KST) 2017: covering REC by A-null sets.

I therefore commit to the statements I did not find in the literature:
- **C2.5.** For PA observers, exact limit detection of Turing-simulability is possible iff the observer is high. So for these observers, *certifying* that the world is simulable is exactly as hard as *learning its program*.
- **C2.7.** The oracles that allow exact detection form a Lebesgue-null class.
- **C2.8.** One-sided detectors split sharply by category, with an exact criterion for when they must falsely accept a comeager set.

The residual case (DNR, not PA, not c.e., not high) is stated as Conjecture C2.10.

**Directions dropped** (each failed the originality check or reduced to known results):
- **Sequential CHSH with factorized dependence:** reduces to measurement-dependence cost bounds (Hall 2010, PRL 105, 250404) plus convexity.
- **Finite-automaton subsystem observers:** folklore.
- **Space-bounded PRG arguments** (Nisan 1992, Combinatorica 12): the observer can store data outside its subsystem.
- **"Lazy host ⇔ no one-way functions":** a reframing of Impagliazzo–Levin (FOCS 1990).
- **Statistical limit verification:** a topological characterization exists (Genin–Kelly, TARK 2017; details UNVERIFIED).

## Definitions

**D1 (repository model).** `Obs = ℕ → Bool`, i.e. Cantor space 2^ℕ. `hist x n = x|n`, and `Observer = List Bool → Bool` (`/lean/SimLab/Basic.lean`).
- [σ] is the cylinder of streams extending σ.
- Acc(f) := {x : ∀^∞ n, f(x|n) = 1}.
- `VerifiesInLimit f T` holds iff Acc(f) = T (`/lean/SimLab/Detectability.lean`).

**D2 (oracle observers; verification spectrum).** f is *A-computable* if σ ↦ f(σ) is computable relative to A, under the standard coding of strings. Ver(T) := {A ⊆ ℕ : some A-computable observer verifies T in the limit}. Ver(T) is closed upward under ≤_T, so it is a set of Turing degrees.

**D3 (one-sided detectors).** REC := `Simulable`.
- f is *complete* if REC ⊆ Acc(f), i.e. every simulated world is eventually accepted.
- Its *false-acceptance set* is FA(f) := Acc(f) \ REC.
- A verifier is exactly a complete observer with FA = ∅.

**D4 (classes).**
- A *tree* is a prefix-closed set of strings; [T] is its set of infinite paths.
- A class is *Σ⁰₂(A)* if it equals ∪_N [T_N] for some uniformly A-computable sequence of trees.
- A class is *A-effectively meager* if it is contained in such a union with every [T_N] nowhere dense.
- A is *weakly meager engulfing* if some A-effectively meager class contains every computable real (BBNN §3.1.1).

**D5 (degree notions).**
- φ_e is the e-th partial computable function, and φ_{e,s} its s-step approximation (`Nat.Partrec.Code.evaln`).
- Tot := {e : φ_e total}. Tot is Π⁰₂-complete, so Tot ≡_T 0″.
- A is *high* if A′ ≥_T 0″.
- A is *DNR* if it computes some g with g(e) ≠ φ_e(e) whenever φ_e(e)↓.
- A is *PA* if it computes a member of every non-empty Π⁰₁ class.
- h *dominates* g if h(n) ≥ g(n) for almost all n.
- f is *eventually different* from g if f(n) ≠ g(n) for almost all n.

**D6 (completion list; my term).** A completion list is a U : ℕ² → {0,1} with U(e,n) = φ_e(n) whenever φ_e(n)↓ ∈ {0,1}. Write Z_e := U(e,·).
- Completion lists form a non-empty Π⁰₁ class, so every PA degree computes one.
- Every computable stream equals Z_e for every index e of it.

**D7 (detection levels; new).** For an oracle A:
- *Level 0 (category-blind):* every complete A-observer accepts every stream of some dense open set.
- *Level 1 (category-sound):* some complete A-observer has meager FA.
- *Level 1⁺:* some complete A-observer has FA both meager and Lebesgue-null (λ is the fair-coin measure).
- *Level 2 (exact):* A ∈ Ver(REC).

## Claims

None of these claims is Lean-checked. Every [THEOREM-CANDIDATE] has a paper proof in this document and nothing more.

| ID | Tag | Statement (short) | Status here | Originality |
|---|---|---|---|---|
| C2.1 | THEOREM-CANDIDATE | A ∈ Ver(T) ⇔ T ∈ Σ⁰₂(A) | full proof; classical | LOW |
| C2.2 | THEOREM-CANDIDATE | high ⇒ exact verifier and reliable learner | full proof | LOW |
| C2.3 | THEOREM-CANDIDATE | Ver(REC) has no least degree | proof from C2.2 + Cooper 1974 | LOW |
| C2.4 | THEOREM-CANDIDATE | Ver(REC) ⊆ high ∪ DNR | corollary of cited theorems | LOW |
| C2.5 | THEOREM-CANDIDATE | PA: verify ⇔ high | full proof | MEDIUM |
| C2.6 | THEOREM-CANDIDATE | c.e.: verify ⇔ high; non-high c.e. ⇒ Level 0 | two proofs | LOW |
| C2.7 | THEOREM-CANDIDATE | the verifying oracles form a null class | full proof | LOW–MEDIUM |
| C2.8 | THEOREM-CANDIDATE | Level 0 ⇔ neither high nor DNR; PA ⇒ Level 1⁺ | cited theorems + elementary | LOW–MEDIUM |
| C2.9 | THEOREM-CANDIDATE | relativization to a host oracle H | routine, sketched | LOW |
| C2.10 | CONJECTURE | Ver(REC) = high degrees | open | — |
| C2.11 | PHYSICAL-HYPOTHESIS | P14 (observer power) and its reading | interpretation only | — |

**Answer to open problem 2 so far.**
- high ⊆ Ver(REC) ⊆ high ∪ 𝒩, where 𝒩 is a Lebesgue-null class of DNR, non-PA, non-c.e. degrees (C2.2, C2.4–C2.7).
- Ver(REC) has no least element (C2.3).
- Conjecturally 𝒩 = ∅ (C2.10).

**C2.1 [THEOREM-CANDIDATE] (Σ⁰₂ characterization).** For every T ⊆ 2^ℕ and every oracle A: A ∈ Ver(T) iff T is Σ⁰₂(A).

Explicitly, let (T_N) be uniformly A-computable trees. Define:
- c(σ) := the least N ≤ |σ| with σ ∈ T_N, or |σ|+1 if there is none;
- σ⁻ := σ without its last bit;
- the *cell observer* f(σ) := [c(σ) = c(σ⁻)], with f([]) := 1.

Then f verifies ∪_N [T_N]. *This is trivial:* it is the effective form of "verifiable in the limit = Σ⁰₂". I state it because every other claim uses it.

**C2.2 [THEOREM-CANDIDATE] (high suffices).** If A is high, then A ∈ Ver(REC).
- The same construction gives an A-computable *reliable* EX-learner for REC: its conjectures converge iff x ∈ REC, and then they converge to a program for x.
- In particular 0′ suffices, improving the 0″ of T0.8.
- High incomplete c.e. degrees exist (Sacks 1963, Trans. AMS 108), so degrees strictly below 0′ also suffice.

**C2.3 [THEOREM-CANDIDATE] (no least verifying degree).** Ver(REC) contains two degrees whose only common lower bound is 0. So Ver(REC) has no least element. The "least sufficient Turing degree" in open problem 2 does not exist; the answer has to be a class of degrees.

**C2.4 [THEOREM-CANDIDATE] (necessity up to DNR).** If A ∈ Ver(REC), then A is high or DNR.

**C2.5 [THEOREM-CANDIDATE] (main result: PA observers).**
- **(a)** If A is PA, then A ∈ Ver(REC) ⇔ A is high.
- **(b)** If A is PA and not high, every complete A-observer falsely accepts some stream Y with these properties:
  - Y is A-computable and not computable;
  - beyond a finite prefix, Y(n) = 1 − φ_n(n) whenever φ_n(n)↓ ∈ {0,1}.

  So the world that fools the detector is diagonally non-computable.
- **(c)** Combined with Adleman–Blum 1991: for PA A, *certifying* simulability in the limit is possible iff *identifying the world's program* in the limit is possible.

In particular, no low PA degree and no hyperimmune-free PA degree verifies REC, even though these degrees reach Level 1⁺ (C2.8).

**C2.6 [THEOREM-CANDIDATE] (c.e. observers).** If A has c.e. degree, then A ∈ Ver(REC) ⇔ A is high ⇔ REC ∈ EX[A].
- If A is c.e. and not high, then A is at Level 0.
- This extends D1.2 from computable observers to every incomplete non-high c.e. oracle, including oracles that decide undecidable problems.

**C2.7 [THEOREM-CANDIDATE] (verifiers are rare).** For every Turing functional Φ, the set of oracles B such that Φ^B is total and verifies REC is Lebesgue-null. Hence the set of oracles A with A ∈ Ver(REC) is null.

Combined with C2.4–C2.6: every non-high verifying degree, if one exists, is DNR, not PA and not c.e. Together these degrees form a null class.

**C2.8 [THEOREM-CANDIDATE] (category dichotomy for one-sided detection).** For every oracle A exactly one of the following holds:
- **(a)** A is high or DNR, and A is at Level 1.
- **(b)** A is at Level 0. Then every complete A-observer has an FA that is comeager and has positive measure.

If A is PA, then A is at Level 1⁺. Consequences:
- **(i)** For computable observers the η > 0 of D1.3 cannot be lowered to 0. This is already implicit in D1.2.
- **(ii)** Level 1 is strictly weaker than Level 2 at every non-high PA degree (C2.5). The same holds at almost every oracle (C2.7 plus Kučera 1985: almost every oracle is ML-random, hence DNR).

How category and measure of FA behave at each level:

| Oracle | Category of FA | Measure of FA |
|---|---|---|
| Level 0 (e.g. computable) | comeager, forced | > 0 forced; ≤ η achievable (D1.3) |
| ML-random, non-high | meager achievable | natural construction gives 1; null: open |
| PA, non-high | meager achievable | null achievable |
| high | ∅ | 0 |

**C2.9 [THEOREM-CANDIDATE] (relativization to the host; routine).** Take the host class to be REC^H, the H-computable streams.
- **(i)** If A ≥_T H and A′ ≥_T H″, then A verifies REC^H.
- **(ii)** No A ≤_T H verifies REC^H. This is C0.1/D1.2 relativized.
- **(iii)** If A ≥_T H is PA relative to H and verifies REC^H, then A′ ≥_T H″.

So an observer whose power does not exceed the host's cannot exactly certify the host class.

**C2.10 [CONJECTURE] (exact detection = highness).** Ver(REC) is exactly the set of high degrees. By C2.4–C2.7 and the cited theorems, the conjecture is equivalent to each of the following:
- no DNR, non-PA, non-c.e., non-high degree verifies REC;
- REC ∈ Σ⁰₂(A) ⇔ REC is A-uniform (Jockusch 1972);
- for every A, A ∈ Ver(REC) ⇔ REC ∈ EX[A] (Adleman–Blum 1991).

The sharpest test case is a low ML-random degree. It is DNR (Kučera 1985) and not PA (Stephan 2006; details UNVERIFIED). C2.7 does not reach it because the low sets form a null class.

**C2.11 [PHYSICAL-HYPOTHESIS] (P14, observer power; proposed registry entry).**

*P14.* The observer's verdict at time n is f(x|n), where f is computable relative to a fixed oracle A that does not depend on the world-stream x. The oracle is therefore exogenous. "Physical Church–Turing for observers" is the special case where A is computable. P14 is distinct from P13 (computational quantifiers and resource accounting).

*Reading.* This reading assumes P1, P2 (Turing hosts), P3–P5 and P14, and the premise "simulated ⇔ x ∈ REC". That premise is only a premise; see the Cycle 1 ontology obstruction in `/research/cycles/C0001/direction.md`.
- **Level 0 observers.** Computable observers sit at Level 0, as does every observer whose power is neither high nor DNR. This includes every incomplete non-high c.e. oracle. Any detector that eventually recognises every simulated world also accepts a topologically generic, positive-measure set of non-simulable worlds.
- **PA and random oracles.** Observers with PA power, and almost every observer with a random oracle, can make their errors meager; PA observers can also make them null. Exact detection still fails: for PA provably (C2.5), for random oracles almost surely (C2.7).
- **Exact detection.** It is available to any observer that can dominate every computable running time (high power). For PA and c.e. observers it is available only then. For those observers, knowing in the limit that one is simulated is as hard as recovering the simulator's program in the limit.
- **Embedding caveat.** Suppose the oracle is a physical resource inside the world. Then in an H-simulated world it is H-computable. C2.9(ii) then puts such observers at the host's own level, where exact certification of REC^H is impossible. Exact detection would need the fundamental world to supply resources beyond any host of that class. In this embedded reading the test can only be informative in the fundamental branch. I have not formalized this two-world model (Weak point 6).

## Proofs

**Standard facts used.**
- **F1 (Post, relativized).** A set is Σ⁰₂(A) iff it is c.e. in A′.
- **F2 (Martin 1966).** A is high iff some A-computable function dominates every computable function.
- **F3.** Every PA degree computes a completion list (D6).
- **F4.** A is weakly meager engulfing ⇔ A computes a function eventually different from every computable function (Rupprecht; BBNN Thm 4.2) ⇔ A is high or DNR (KMS 2011 Thm 5.1, as cited in BBNN §3.2).
- **F5 (Arslanov).** Every c.e. DNR set is Turing complete.
- **F6.** The padding lemma and the s-m-n theorem.
- **F7 (Cooper 1974).** There is a minimal pair of high c.e. degrees.
- **F8 (Kučera 1985).** Every ML-random set computes a DNR function.

**Proof of C2.1.**

(⇒) Let f be A-computable with Acc(f) = T. Put T_N := {σ : f(σ|m) = 1 for every m with N ≤ m ≤ |σ|}. These are uniformly A-computable trees, and [T_N] = {x : ∀m ≥ N, f(x|m) = 1}. So T = Acc(f) = ∪_N [T_N].

(⇐) c and f are A-computable, since each value needs only finitely many membership queries.
- **x ∈ ∪[T_N].** Let N₀ be least with x ∈ [T_{N₀}]. For each N < N₀ some prefix x|n_N is not in T_N. By prefix-closure, x|n ∉ T_N for every n ≥ n_N. So c(x|n) = N₀ for all n ≥ max(N₀, n_0, …, n_{N₀−1}), and from then on f(x|n) = 1.
- **x ∉ ∪[T_N].** For every M and all large n, no N ≤ M has x|n ∈ T_N, so c(x|n) > M. Hence c(x|n) → ∞. Then c changes infinitely often, and f(x|n) = 0 infinitely often. ∎

This is `mindChangeObserver` from `/lean/SimLab/LimitVerifier.lean`, with "e_i extends σ" replaced by "σ ∈ T_N".

**Proof of C2.2.** By F2, fix h ≤_T A that dominates every computable function. For p = ⟨e,k⟩ let
T_p := {σ : ∀ i < |σ|, φ_{e,max(k,h(i))}(i)↓ = σ(i)}.
These are uniformly A-computable trees.
- **Each [T_p] ⊆ REC.** If x ∈ [T_p], then φ_e(i) = x(i) for every i, so x is computable.
- **REC ⊆ ∪_p [T_p].** Let x = φ_e with φ_e total. Its running time t(i) := min{s : φ_{e,s}(i)↓} is computable, so t(i) ≤ h(i) for all i ≥ i₀. Put k := max_{i<i₀} t(i). By monotonicity of step-bounded evaluation (`evaln_mono`), x ∈ [T_{⟨e,k⟩}].

So REC = ∪_p [T_p], and C2.1 gives the verifier.

*Learner.* At σ, with ⟨e,k⟩ = c(σ), output pad(e,k), an index of φ_e chosen injectively in (e,k). The output converges iff c(x|n) converges, i.e. iff x ∈ REC, and then it converges to an index of φ_e = x. ∎

**Proof of C2.3.** By F7, take high c.e. degrees a and b whose only common lower bound is 0. By C2.2 both lie in Ver(REC). A least element c of Ver(REC) would satisfy c ≤ a and c ≤ b, so c = 0. But 0 ∉ Ver(REC) by C0.1. ∎

**Proof of C2.4.** By C2.1, REC = ∪_N [T_N] for uniformly A-computable trees T_N. Each [T_N] ⊆ REC is closed and countable. Every non-empty open subset of 2^ℕ is uncountable, so each [T_N] is nowhere dense. Hence REC is A-effectively meager, A is weakly meager engulfing, and by F4 A is high or DNR.

*Transfer, in case F4 is stated in Baire space.* Let ψ(g) := 0^{g(0)} 1 0^{g(1)} 1 …. This is a computable homeomorphism from ℕ^ℕ onto the dense G_δ set of streams with infinitely many 1s. Under ψ, preimages of nowhere dense Π⁰₁(A) classes are nowhere dense Π⁰₁(A) classes. ψ also maps computable functions to computable streams. ∎

**Lemma A (Tot-reduction).** There is a computable q such that for every j:
- **(i)** if j ∈ Tot, then φ_{q(j)} is total and {0,1}-valued;
- **(ii)** if j ∉ Tot, then no computable Y : ℕ → {0,1} extends φ_{q(j)}.

*Proof.* Define:
- prog_j(s) := max{t ≤ s : φ_{j,s}(i)↓ for all i < t}, which is non-decreasing in s;
- d(n) := 1 − φ_n(n) if φ_n(n) ∈ {0,1}, and d(n) := 0 if φ_n(n)↓ ∉ {0,1}.

To compute φ_{q(j)}(n), search s = 0, 1, … for the first s such that φ_{n,s}(n)↓ or prog_j(s) > n. Check the first condition first: if it holds at that s, output d(n); otherwise output 0. By s-m-n, q is computable.

(i) If j ∈ Tot, then prog_j(s) → ∞. So the search halts for every n, with output in {0,1}.

(ii) If j ∉ Tot, let t* be least with φ_j(t*)↑. Then prog_j(s) ≤ t* for all s. So for every n ≥ t*, φ_{q(j)}(n) = d(n) if φ_n(n)↓, and φ_{q(j)}(n) is undefined otherwise.

Now suppose some computable {0,1}-valued Y extends φ_{q(j)}. By padding, pick an index m ≥ t* with φ_m = Y. Then φ_m(m) = Y(m) ∈ {0,1}. Hence φ_{q(j)}(m) = d(m) = 1 − Y(m) ≠ Y(m), contradicting that Y extends φ_{q(j)}. ∎

**Proof of C2.5.**

(a, ⇐) This is C2.2.

(a, ⇒) Let A be PA. By F3, let U ≤_T A be a completion list, with Z_e := U(e,·). Let f be an A-computable verifier, with trees (T_N) from C2.1. Put
G := {e : Z_e ∈ REC} = {e : ∃N ∀n, Z_e|n ∈ T_N}.
G is a Σ⁰₂(A) set.
- If j ∈ Tot, then Z_{q(j)} = φ_{q(j)}, which is computable by Lemma A(i). So q(j) ∈ G.
- If j ∉ Tot, then Z_{q(j)} is a total {0,1}-valued extension of φ_{q(j)}. By Lemma A(ii) it is not computable, so q(j) ∉ G.

Hence Tot = q⁻¹(G), so Tot ∈ Σ⁰₂(A). Also Tot ∈ Π⁰₂ ⊆ Π⁰₂(A). By F1, Tot and its complement are both c.e. in A′. So 0″ ≡_T Tot ≤_T A′, i.e. A is high.

(b) Let f be any complete A-observer. Then G_f := {e : Z_e ∈ Acc(f)} is Σ⁰₂(A), and q⁻¹(G_f) ⊇ Tot by completeness. If A is not high, q⁻¹(G_f) ≠ Tot; otherwise Tot would be Σ⁰₂(A). Pick j ∈ q⁻¹(G_f) \ Tot and set Y := Z_{q(j)}.
- Y is A-computable.
- Y is not computable, by Lemma A(ii).
- Y is accepted by f.
- By construction, Y(n) = d(n) for every n ≥ t* with φ_n(n)↓.

(c) Adleman–Blum 1991 show REC ∈ EX[A] ⇔ A is high.

Low PA degrees and hyperimmune-free PA degrees both exist, by the low and hyperimmune-free basis theorems (Jockusch–Soare 1972). Neither kind is high. ∎

**Proof of C2.6.**

*(i) Via the literature.* Let A be c.e. with A ∈ Ver(REC). By C2.4, A is high or DNR. By F5, a c.e. DNR set is complete, hence high. The converse direction is C2.2.

*(ii) Direct proof, using only F2. It also gives Level 0.*
Let A be c.e. with enumeration (A_s), not high, and let f = Φ^A be complete. Let W := {τ : f(τ) = 0}.

Suppose, for a contradiction, that for some σ₀ every σ ⊇ σ₀ has a proper extension in W. Let D(σ) be the first such extension in length-lexicographic order. Define:
- L(n) := max{|D(σ)| : σ ⊇ σ₀, |σ| ≤ n};
- T(n) and U(n) := the maximal running time and maximal oracle use of Φ^A on strings of length ≤ L(n);
- M(n) := the least s with A_s|U(n) = A|U(n), which is A-computable because A is c.e.;
- F := the running maximum of max(n+1, L, T, M). F is A-computable.

Given a computable g, build a stream as follows. Start with σ_0 := σ₀. Let σ_{k+1} be the first τ ⊋ σ_k, in length-lexicographic order, with |τ| ≤ g(k) and Φ^{A_{g(k)}}_{g(k)}(τ)↓ = 0. If there is no such τ, let σ_{k+1} := σ_k 0. The stream x := ∪_k σ_k is computable.
- If g(k) ≥ F(|σ_k|), the stage-g(k) computations on strings of length ≤ L(|σ_k|) are correct. So σ_{k+1} = D(σ_k) ∈ W.
- In every case |σ_{k+1}| ≤ F(|σ_k|). Hence Φ̃(k) := F(F^{(k)}(|σ₀|)) bounds F(|σ_k|). Φ̃ is A-computable and does not depend on g.

Since A is not high, F2 gives a computable g with g(k) > Φ̃(k) for infinitely many k. For that g, x has infinitely many prefixes in W. So the computable stream x is not in Acc(f), contradicting completeness.

So below every σ₀ there is some σ with no proper extension in W, which means [σ] ⊆ Acc(f). Therefore Acc(f) contains a dense open set. ∎

**Proof of C2.7.** Fix Φ and let 𝒱 := {B : Φ^B is total and Acc(Φ^B) = REC}. 𝒱 is co-analytic, hence measurable; alternatively, run the argument with outer measure. Suppose λ(𝒱) > 0. By Lebesgue density there is a string α with λ(𝒱 ∩ [α]) > λ[α]/2.

For a stream x and a number M, let P_M(x) := {B ∈ [α] : ∀n ≥ M, ¬(Φ^B(x|n)↓ = 0)}.
- P_M(x) is a Π⁰₁ class of oracles, increasing in M.
- For B ∈ 𝒱: B ∈ ∪_M P_M(x) ⇔ x ∈ Acc(Φ^B).

Let R := {x : λ(∪_M P_M(x)) > λ[α]/2}.
- If x ∈ REC, then 𝒱 ∩ [α] ⊆ ∪_M P_M(x), so x ∈ R.
- If x ∉ REC, then ∪_M P_M(x) ⊆ [α] \ 𝒱, so x ∉ R.

So R = REC. R is lightface Σ⁰₂:
x ∈ R ⇔ ∃M ∃ rational r > λ[α]/2 ∀s, λ(P_{M,s}(x|s)) ≥ r.
Here P_{M,s} is the clopen stage-s approximation (n ≤ s only, s steps of computation). It decreases in s, its intersection is P_M, and its measure is computable from x|s.

By C2.1 with A = ∅, a computable observer would then verify REC. This contradicts C0.1. So λ(𝒱) = 0. Taking the countable union over all Φ proves the first claim. The second claim then follows from C2.4, C2.5 and C2.6. ∎

**Proof of C2.8.**

*Level ≥ 1 ⇔ weakly meager engulfing.*
- (⇐) Take an A-effectively meager class E = ∪[T_N] ⊇ REC. If F4 is read in Baire space, transfer it with ψ and add the countable Σ⁰₂ class of eventually-zero streams. The C2.1 observer for E is complete, and its FA ⊆ E is meager.
- (⇒) Let f be complete with FA(f) meager. Then Acc(f) = ∪[T_N] is meager. By Baire, a closed meager set is nowhere dense, so each [T_N] is nowhere dense. Hence Acc(f) is A-effectively meager and contains REC.

By F4, Level ≥ 1 ⇔ A is high or DNR.

*Neither high nor DNR ⇒ Level 0.* Let f be complete and σ any string.
- The shift π_σ : [σ] → 2^ℕ, σy ↦ y, is a computable homeomorphism. It maps the computable streams of [σ] onto REC.
- So π_σ(Acc(f) ∩ [σ]) is a Σ⁰₂(A) class containing REC. Since A is not weakly meager engulfing, some closed piece π_σ([T_N] ∩ [σ]) has non-empty interior.
- Hence some cylinder [τ] ⊆ [σ] satisfies [τ] ⊆ [T_N], i.e. f(x|n) = 1 for every x ⊇ τ and every n ≥ N.
- The union O of all such cylinders is dense and open, and O ⊆ Acc(f). Therefore FA(f) ⊇ O \ REC is comeager, and λ(FA(f)) ≥ λ(O) > 0.

The two cases exclude each other, since a meager set contains no dense open set.

*PA ⇒ Level 1⁺.* Let f_Z(σ) := 1 iff σ is a prefix of some Z_i with i ≤ |σ|.
- **f_Z is complete:** if x = Z_i, then x is accepted at every length ≥ i.
- **Acc(f_Z) is a countable union of closed sets:** Acc(f_Z) = ∪_N C_N with C_N := {x : ∀n ≥ N ∃i ≤ n, x|n = Z_i|n}, and each C_N is closed.
- **Each C_N is nowhere dense:** given σ, take n ≥ max(N, |σ|) with 2^{n−|σ|} > n+1. Some τ ⊇ σ of length n differs from every Z_i|n with i ≤ n, and then [τ] ∩ C_N = ∅.
- **Acc(f_Z) is null:** λ{x : x|n ∈ {Z_i|n : i ≤ n}} ≤ (n+1)2^{−n}, which is summable, so Borel–Cantelli applies.
- By C2.5, f_Z is not exact unless A is high.

*Random oracle remark.* Let A be ML-random and b_A(n) its n-th block of length n+1. A Solovay test shows that b_A is eventually different from every computable function. The observer "accept iff the blocks of x eventually never equal those of A" is therefore complete with meager FA. But its FA has measure 1, again by Borel–Cantelli. This gives the "1" in the table under C2.8.

*Consequences.*
- (i) A = ∅ is neither high nor DNR, so computable observers are at Level 0.
- (ii) Non-high PA degrees witness the gap by C2.5. Almost every oracle is ML-random, hence DNR (F8), hence at Level 1, and is not in Ver(REC) by C2.7. ∎

**Proof of C2.9.** Relativize each argument:
- "computable" becomes "H-computable", φ_e becomes φ_e^H, and Tot becomes Tot^H, which is Π⁰₂(H)-complete and ≡_T H″;
- the extension-search proof of D1.2 relativizes verbatim;
- Martin's theorem relativizes to: for A ≥_T H, A′ ≥_T H″ ⇔ A computes a function dominating every H-computable function;
- Lemma A relativizes using H-padding.

(i)–(iii) do not need relativized F4 or F5. I have not written these relativizations out in detail. ∎

## Weak points

1. **What is trivial or already known.**
   - C2.1 is classical.
   - C2.2 is Adleman–Blum's clock argument.
   - C2.3 is immediate from Cooper 1974.
   - C2.4 and C2.6(i) are one-line corollaries of deep published theorems (Rupprecht, KMS, Arslanov).
   - C2.8 is mostly a repackaging of F4. The only additions are the localization to cylinders and the elementary PA observer.
   - C2.8(i) adds nothing to D1.2.
   - The non-trivial content is Lemma A, its use in C2.5, and the majority-vote argument of C2.7. Because both proofs are short, either result could be folklore to specialists. My search could not read Rupprecht's thesis, the full Jockusch 1972 paper, the full KST 2017 paper, or Fortnow et al. 1994.

2. **Where an error is most likely.**
   - (a) Lemma A(ii) rules out *every* computable extension by picking a padded index m ≥ t*. That needs infinitely many indices for each function, which holds in any acceptable numbering.
   - (b) I read F4 through BBNN's statements (Thm 4.2 and §3.2), not through the originals. The theorem numbers are second-hand, and I have not checked whether the cited results are stated in Cantor or Baire space. I supplied a transfer argument to cover both.
   - (c) C2.7 needs 𝒱 to be measurable. It is co-analytic; the outer-measure variant avoids the issue.
   - (d) C2.9 is asserted to relativize but not written out.

3. **The real gap.** C2.10 is open exactly for non-high DNR degrees that are neither PA nor c.e.
   - C2.5 needs A to *agree* with every convergent {0,1}-computation, which is what a completion list provides.
   - A DNR function only *disagrees* on the diagonal. With more than two values, disagreeing with one value does not pin down the output.
   - I found no DNR analogue of Lemma A.
   - Low ML-random degrees are the natural test case, and C2.7 says nothing about them because they form a null class.
   - Open question Q2: which DNR degrees reach Level 1⁺? PA degrees do. The natural random-oracle detector has FA of measure 1.

4. **Hidden assumptions.**
   - Observers are total, deterministic functions of the history and a fixed oracle (P14), and they are passive (P5).
   - The world is a single stream (P1), and the host is an unbounded Turing machine (P2–P4).
   - "Fundamental" means "any non-computable stream". If the physically relevant alternative class is narrower (for example, ML-random streams), the problem changes. Computable observers still fail in that case, because the dense open set they accept has positive measure and so contains randoms. I have not analysed the higher levels for narrower alternative classes.

5. **No finite-time content.** Limit verification produces no certificate. Even a high observer never knows that its verdict has stopped changing. Every result here concerns convergence, not the evidence available at any given time.

6. **Embedding (the most serious physical gap).** P14 makes the oracle exogenous. If instead the world produces the observer's oracle, the detector is a functional Φ applied to an oracle that *depends on the world*: H-computable in an H-simulated world, possibly non-computable in a fundamental one. The right requirement is then a pair of conditions:
   - Φ^B is complete for REC^H for every B ≤_T H;
   - Φ^A is sound for the fundamental oracle A.

   I have not analysed this model. An adversarial host can choose B, and I do not know whether some Φ can be exact at A while Φ^B is complete for every host-computable B.

7. **"High" has no known physical realization.** Physically, these results are upper and lower bounds on what any detector could achieve. They are not proposals for experiments.

## Formalization plan

**Location.** New results go in `/lean/SimLab/Cycles/C0002.lean` (namespace `SimLab.Cycle0002`), imported from `/lean/SimLab.lean`. Failed attempts go in `/lean/drafts/`. The signatures below are indicative and have not been compiled.

**Mathlib API, checked in the pinned Mathlib:**
- `Nat.Partrec.Code.evaln`, `evaln_mono`, `evaln_complete`, `evaln_sound`, `primrec_evaln`, `exists_code`;
- `curry`, `eval_curry`, `primrec₂_curry`;
- `eval_id` and `encode_lt_comp`, for padding: `comp Code.id c` has the same `eval` as c and a strictly larger encoding;
- `fixed_point`, `fixed_point₂`;
- `IsMeagre`, `IsNowhereDense`;
- the Borel–Cantelli lemmas under `MeasureTheory`.

**L1 (C2.1, no computability; small).**
```lean
def SigmaTwo (t : ℕ → List Bool → Prop) : Set Obs := {x | ∃ N, ∀ n, t N (hist x n)}
def PrefixClosed (t : ℕ → List Bool → Prop) : Prop := ∀ N σ τ, τ <+: σ → t N σ → t N τ
noncomputable def cell (t : ℕ → List Bool → Prop) (σ : List Bool) : ℕ := by
  classical exact if h : ∃ N, N ≤ σ.length ∧ t N σ then Nat.find h else σ.length + 1
noncomputable def cellObserver (t : ℕ → List Bool → Prop) : Observer :=
  fun σ => decide (cell t σ = cell t σ.dropLast)
theorem cellObserver_verifies (t) (ht : PrefixClosed t) :
    VerifiesInLimit (cellObserver t) (SigmaTwo t)
theorem acceptSet_eq_sigmaTwo (f : Observer) :
    {x | ∀ᶠ n in atTop, f (hist x n) = true} =
      SigmaTwo (fun N σ => ∀ m, N ≤ m → m ≤ σ.length → f (σ.take m) = true)
```
Reuse `hist_succ_dropLast` and the `Nat.find` pattern from `/lean/SimLab/LimitVerifier.lean`. Add the lemma `hist_take : (hist x n).take m = hist x m` for m ≤ n.

**L2 (C2.2; medium).**
```lean
def clockTest (h : ℕ → ℕ) (p : ℕ) (σ : List Bool) : Prop :=
  ∀ i (hi : i < σ.length),
    Nat.Partrec.Code.evaln (max p.unpair.2 (h i)) (Denumerable.ofNat _ p.unpair.1) i
      = some (encode (σ.get ⟨i, hi⟩))
theorem clockObserver_verifies (h : ℕ → ℕ)
    (hdom : ∀ g : ℕ → ℕ, Computable g → ∀ᶠ i in atTop, g i ≤ h i) :
    VerifiesInLimit (cellObserver (clockTest h)) Simulable
```
Sub-lemmas:
- `PrefixClosed (clockTest h)`.
- Every path of `clockTest h p` is `Simulable`. This needs a bridge from `eval c i = some (encode (x i))` to `Computable x`, as in `simulable_countable` in `/lean/SimLab/Computable.lean`.
- For a total code c, the running-time function `fun i => Nat.find (…evaln_complete…)` is `Computable`, via `primrec_evaln` and `Partrec.rfind`. Then take a finite maximum and apply `evaln_mono`.

The hypothesis `hdom` is the faithful one: h dominates every computable function. The equivalence "such h is A-computable iff A is high" (Martin) is *not* formalized.

**L3 (core of C2.5; medium to large; this is the new mathematics).**
```lean
def TotalCode (c : Code) : Prop := ∀ n, (c.eval n).Dom
def BoolExt (Y : ℕ → Bool) (c : Code) : Prop := ∀ n v, v ∈ c.eval n → v = encode (Y n)
theorem totReduction : ∃ q : Code → Code, Computable q ∧ ∀ j,
    (TotalCode j → TotalCode (q j) ∧ ∀ n v, v ∈ (q j).eval n → v ≤ 1) ∧
    (¬ TotalCode j → ∀ Y : ℕ → Bool, BoolExt Y (q j) → ¬ Computable Y)
theorem tot_eq_preimage {t : ℕ → List Bool → Prop} (ht : SigmaTwo t = Simulable)
    {Z : Code → Obs} (hZ : ∀ c, BoolExt (Z c) c) {q : Code → Code} (hq : /- totReduction spec -/) :
    {j | TotalCode j} = {j | Z (q j) ∈ SigmaTwo t}
```
Construction steps:
1. Build θ(j,n) with `Nat.rfind` over a primitive-recursive stage predicate (`primrec_evaln`, `List.range`).
2. Prove `Partrec₂ θ` and take a code c by `exists_code`.
3. Set q j := `curry c (encode j)`.
4. For padding, use `encode_lt_comp` and `eval_id`.

**L4 (optional; the Level 1⁺ part of C2.8).** Define `listObserver Z σ := decide (∃ i ≤ σ.length, Extends (Z i) σ)` and prove:
- completeness under the hypothesis `Simulable ⊆ Set.range Z`;
- `IsMeagre` for its acceptance set;
- nullness for the fair-coin product measure on `ℕ → Bool`. First check whether the pinned Mathlib provides that measure; if it does not, postpone this part.

**Modelling gap (explicit).** A Lean proof establishes only these statements about the formal model:
- (L1) the Σ⁰₂ ⇔ limit-verification equivalence, for arbitrary predicates;
- (L2) any function dominating all computable functions yields a verifier of `Simulable`;
- (L3) a computable reduction q exists, and the preimage identity holds.

It does *not* establish:
- that the observers are A-computable (`ComputableIn` exists in Mathlib but is not connected to `Observer`);
- relativized Post, i.e. the step "Tot ∈ Σ⁰₂(A) ⇒ A high";
- Martin's theorem;
- "PA ⇒ completion list";
- the theorems of Rupprecht, KMS, Arslanov, Cooper or Kučera;
- the measure theory on oracles used in C2.7;
- any physical reading (P14).

**Procedure.** No axioms. Run `python scripts/check_lean.py` before claiming anything is proved. Fidelity audit: check `hdom` (L2) and `BoolExt` (L3) against D5 and D6.

**Registry proposals.**
- Register P14 in `/research/HYPOTHESES.md`.
- Record C2.1–C2.9 as paper candidates in `/research/THEOREMS.md`, pending Codex audit.
- Record C2.10 as open.

## Literature & originality

**Search performed this cycle, before committing.** I searched these topics:
- relativized limit verification and Σ⁰₂(A) classes of computable sets;
- weakly meager engulfing (BBNN; Rupprecht);
- uniform and subuniform listings of the recursive sets (Jockusch 1972; venue confirmed as Canad. J. Math. 24 (1972) 1092–1099);
- inductive inference with oracles (Adleman–Blum);
- covering the recursive sets (KST 2017; venue confirmed);
- recent work on the computability of inquiry (Leshem 2026);
- the simulation hypothesis (Wolpert 2024).

**Closest known results, and how this work relates to them.**
- **Limit verification ⇔ Σ⁰₂.** Gold 1965 (*J. Symbolic Logic* 30); Putnam 1965 (*J. Symbolic Logic* 30); Kelly 1996 (*The Logic of Reliable Inquiry*, OUP). C2.1 is this result relativized. LOW.
- **Oracle learning.** Adleman & Blum 1991 (*J. Symbolic Logic* 56(3) 891–900): REC ∈ EX[A] ⇔ A is high. C2.2 reuses their clock technique. Reliability in the sense of Blum & Blum 1975 (*Information and Control* 28) and Minicozzi 1976 (*TCS* 2). LOW.
- **Highness.** Martin 1966 (*Z. Math. Logik Grundlagen Math.* 12): highness is characterized by dominant functions.
- **Uniformity.** Jockusch 1972:
  - REC is A-uniform ⇔ A is high;
  - for r.e. degrees, REC is A-subuniform ⇔ A is high;
  - some low degrees make REC A-subuniform (PA completions give this).

  The condition "REC ∈ Σ⁰₂(A)" lies between being A-uniform (which trivially implies it) and being weakly meager engulfing. C2.5 places the PA degrees on the uniform side. I did not find this result: MEDIUM.
- **Engulfing.**
  - Rupprecht, PhD thesis, University of Michigan, 2010 (title UNVERIFIED), Cor. VI.12 and Cor. V.46, as cited in Brendle–Brooke-Taylor–Ng–Nies, arXiv:1404.2839 (published venue UNVERIFIED). BBNN Thm 4.1: high ⇔ meager engulfing. BBNN Thm 4.2: weakly meager engulfing ⇔ computes an eventually-different function.
  - Kjos-Hanssen–Merkle–Stephan 2011 (*Trans. AMS* 363), Thm 5.1: eventually different ⇔ high or DNR.

  Together these give C2.4 and the core of C2.8. LOW–MEDIUM, for the localization step and the detection-level reading.
- **Covering REC.** Kjos-Hanssen–Stephan–Terwijn 2017 (*APAL* 168(4) 804–823, arXiv:1712.05875) cover REC by A-computable null sets in the martingale sense:
  - every hyperimmune degree can do this;
  - some hyperimmune-free degrees can and some cannot.

  That smallness notion differs from our Σ⁰₂(A) acceptance sets. I could not read the full text, so any overlap with Level 1⁺ is UNVERIFIED.
- **Other tools cited.**
  - Arslanov 1981, completeness criterion (venue details UNVERIFIED).
  - Cooper 1974 (*J. Symbolic Logic* 39; pages UNVERIFIED).
  - Kučera 1985 (Lecture Notes in Mathematics 1141; pages UNVERIFIED).
  - Stephan 2006 (Lecture Notes in Logic 27; details UNVERIFIED).
  - Jockusch–Soare 1972 (*Trans. AMS* 173), basis theorems.
  - Sacks 1963 (*Trans. AMS* 108).
  - Majority-vote technique: de Leeuw–Moore–Shannon–Shapiro 1956; Sacks 1963.
- **Degrees of inferability.** Fortnow, Gasarch, Jain, Kinber, Kummer, Kurtz, Pleszkovich, Slaman, Solovay, Stephan 1994 (*APAL* 66); Kummer & Stephan 1996 (*JCSS* 52). I could not check whether they treat oracle *verification* or *refutation* of REC (UNVERIFIED). This is the most likely place where C2.5 or C2.10 might already be known.
- **Physics and simulation.**
  - Wolpert 2008 (*Physica D* 237) and Wolpert 2024 (arXiv:2404.16050) give Rice-theorem impossibility results for simulation and self-simulation. Neither analyses observer degrees.
  - Leshem 2026 (arXiv:2605.02501) characterizes computable sequential membership tests with finitely many errors (Cover-type results). It concerns computable observers and statistical data, with no oracle hierarchy.
  - Our C0.1 and D1.2 are the computable special case of the present problem.

**Honest originality estimate: LOW–MEDIUM overall.**
- C2.1–C2.4, C2.6 and C2.9 are known results or corollaries of them. Their value is in placing the simulation-detection question exactly on a known map: Martin highness, Jockusch uniformity, Rupprecht–KMS engulfing.
- C2.5 (with Lemma A) and C2.7 are new statements as far as my search reached. Their proofs are short, so they may be folklore. Estimates: MEDIUM for C2.5 and LOW–MEDIUM for C2.7.
- The detection levels (D7, C2.8) are a new framing with LOW–MEDIUM mathematical novelty.
- C2.10 is the genuinely open target. Settling it either way would be a non-trivial result in degree theory. It has a direct reading for the simulation question: is certifying simulation exactly as hard as learning the simulator?

Sources:
- [Leshem, Computability Limits of Sequential Hypothesis Testing (arXiv:2605.02501)](https://arxiv.org/abs/2605.02501)
- [Brendle, Brooke-Taylor, Ng, Nies, An analogy between cardinal characteristics and highness properties of oracles (arXiv:1404.2839)](https://arxiv.org/abs/1404.2839)
- [ar5iv HTML version of arXiv:1404.2839](https://ar5iv.labs.arxiv.org/html/1404.2839)
- [Kjos-Hanssen, Stephan, Terwijn, Covering the recursive sets (arXiv:1712.05875)](https://arxiv.org/abs/1712.05875)
- [Wolpert, Implications of computer science theory for the simulation hypothesis (arXiv:2404.16050)](https://arxiv.org/abs/2404.16050)
- [Jockusch, Degrees in which the recursive sets are uniformly recursive (Cambridge Core)](https://resolve.cambridge.org/core/journals/canadian-journal-of-mathematics/article/degrees-in-which-the-recursive-sets-are-uniformly-recursive/5F9C3101100AF18AAC23D07392756723)
- [Maximal Eventually Different Families of Computable Functions (arXiv:2607.17512)](https://arxiv.org/pdf/2607.17512)
- [Computable analogs of cardinal characteristics: Prediction and Rearrangement (arXiv:1706.07987)](https://arxiv.org/pdf/1706.07987)
