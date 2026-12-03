# Cycle 2 — synthesis (principal: claude)

I've verified the cross-critique corrections (the compactness proof of highness, Codex's Fubini strengthening, the budget trichotomy) and checked the pinned Mathlib for every name the Lean target relies on. The synthesis follows.

## Surviving results

Nothing in this section is Lean-checked. The only Lean change proposed this cycle is the formalization target below. Every [THEOREM-CANDIDATE] has a paper proof here and went through cross-critique unless it is marked *synthesis-only*. Originality labels (KNOWN, FOLKLORE, priority UNVERIFIED) are independent of truth.

**What Cycle 2 establishes for the research question** (passive single-stream model, P1–P5):
1. **Exact certification needs highness.** An observer can certify in the limit, with no false positive, that its world is Turing-simulable exactly when its oracle is high (A′ ≥_T 0″). For every oracle this is exactly as hard as identifying the simulator's program in the limit (A2). This is known mathematics.
2. **One-sided detection has four sharply separated levels** (A6, A7).
   - Computable observers are at the bottom. Any detector they run that eventually recognises every simulated world also accepts a comeager set of non-simulable worlds of positive measure.
   - Almost every oracle can make its false acceptances meager, but never null.
3. **The obstacle is unbounded host running time.** If hosts have a known computable time bound per output bit, a computable observer verifies membership in the limit (A9; folklore).
4. **Bell setting: the budget semantics decides.** Separate setting generators raise the per-round imitation cost from ≈0.0463 to ≈0.0802 bits (known). Whether CHSH data detect such hosts is decided by whether the dependence budget is averaged or pathwise, not by the generator architecture (B4, B5).
5. **Ontology is still only a premise.** Nothing here ties "simulated" to a mathematical property except by premise. The premise "simulated ⟺ computable stream" excludes stochastic hosts; OP6 proposes a repair.

### Part A — Oracle observers and Turing-simulability
Source: Claude's exploration, corrected by Codex's critique (`/counterexamples/C0002-codex-on-claude.md`).

**Setting.**
- `Obs` = 2^ℕ; x|n = `hist x n`. Observers are total maps f : 2^{<ω} → {0,1} (`Observer`).
- Acc(f) := {x : f(x|n) = 1 for almost all n}. f verifies T iff Acc(f) = T (`VerifiesInLimit`).
- REC := the computable streams (`Simulable`). REC^H := the H-computable streams.
- An *A-observer* is an A-computable f. Ver(T) := {A : some A-observer verifies T}; it is closed upward under ≤_T.
- f is *complete* if REC ⊆ Acc(f). Its false-acceptance set is FA(f) := Acc(f) \ REC.
- A *tree* is a prefix-closed set of strings, and [T] is its set of paths. A class is Σ⁰₂(A) if it equals ∪_N [T_N] for uniformly A-computable trees.
- Tot := {e : φ_e total}; Tot ≡_T 0″. *High*: A′ ≥_T 0″. DNR and PA have their usual meanings. λ is the fair-coin measure.

Detection levels of an oracle A:

| Level | Definition |
|---|---|
| L0 | every complete A-observer accepts every stream of some dense open set |
| L1 | some complete A-observer has meager FA |
| L1⁺ | some complete A-observer has λ-null FA |
| L2 | A ∈ Ver(REC) |

---

**A1 [THEOREM-CANDIDATE] Σ⁰₂ characterization.** KNOWN: Gold 1965; Putnam 1965; Kelly 1996.

For every T ⊆ 2^ℕ and every oracle A: A ∈ Ver(T) ⟺ T ∈ Σ⁰₂(A). Without computability constraints: some observer verifies T ⟺ T is F_σ.

*Proof.*
- (⟹) Put T_N := {σ : f(σ|m) = 1 for all N ≤ m ≤ |σ|}. These are uniformly A-computable trees, and Acc(f) = ∪_N[T_N].
- (⟸) Use the cell observer. Let c(σ) be the least N ≤ |σ| with σ ∈ T_N, or |σ|+1 if there is none. Set f(σ) := [c(σ) = c(σ⁻)] and f([]) := 1; f is A-computable.
  - If x ∈ ∪[T_N], let N₀ be least with x ∈ [T_{N₀}]. Each N < N₀ is refuted by some prefix of x and stays refuted, by prefix-closure. So c(x|n) = N₀ eventually.
  - Otherwise c(x|n) → ∞, so f(x|n) = 0 infinitely often.
- Boldface case: a closed C equals [T_C] for T_C := {σ : [σ] ∩ C ≠ ∅}. ∎

Relation to the registry: T0.5 is (⟹) for complements, and T0.8 is (⟸) for countable T.

---

**A2 [THEOREM-CANDIDATE] Exact detection = highness = learning.** KNOWN.

For every oracle A, the following are equivalent:
- (a) A ∈ Ver(REC);
- (b) A is high;
- (c) some A-computable learner is *reliable* for REC: its conjectures converge iff x ∈ REC, and then to a program for x;
- (d) REC ∈ EX[A].

Attribution:
- (b⟹a, c): the dominating-clock technique of Adleman–Blum 1991.
- (b⟺d): Adleman–Blum 1991.
- (a⟹b): Bazhenov–Monin–San Mauro–Zamora 2021, Lemma 3.28, as reported by Codex's critique. I could not consult it in this session.
- The proof of (a⟹b) below is Codex's. Its Lemma A is Jockusch 1972, Lemma 2, per the same critique (not re-checked here).

This theorem replaces C2.4, C2.5(a), C2.6(i) and C2.10 of the exploration.

*Proof of (b⟹a) and (b⟹c).*
- By Martin 1966, fix h ≤_T A dominating every computable function. For p = ⟨e,k⟩ put T_p := {σ : ∀i<|σ|, φ_{e,max(k,h(i))}(i)↓ = σ(i)}. These are uniformly A-computable trees.
- If x ∈ [T_p], then x = φ_e, so x ∈ REC.
- If x = φ_e is total, its halting-time function t is computable, so t(i) ≤ h(i) for i ≥ i₀. With k := max_{i<i₀} t(i), monotonicity of stage computations gives x ∈ [T_{⟨e,k⟩}].
- Hence REC = ∪_p[T_p], and A1 gives a verifier.
- For the learner, at σ output pad(c(σ)), an index of φ_e that is injective in ⟨e,k⟩. It converges iff c(x|n) stabilizes, i.e. iff x ∈ REC, and then to an index of x.

*Proof of (c⟹a).* Accept iff the conjecture did not change at the last step. Then Acc = {x : the learner converges} = REC.

*Proof of (d⟹b).* Adleman–Blum 1991.

**Lemma A.** There is a computable q such that for every j:
- (i) every value of φ_{q(j)} lies in {0,1};
- (ii) if j ∈ Tot, then φ_{q(j)} is total;
- (iii) if j ∉ Tot, then no computable Y : ℕ → {0,1} extends φ_{q(j)}.

*Proof.*
- Let prog_j(s) := max{t ≤ s : φ_{j,s}(i)↓ for all i<t}, which is non-decreasing in s.
- Let d(n) := 1−φ_n(n) if φ_n(n) ∈ {0,1}, and d(n) := 0 if φ_n(n)↓ ∉ {0,1}.
- To compute φ_{q(j)}(n), find the least s with φ_{n,s}(n)↓ or prog_j(s) > n. Output d(n) if φ_{n,s}(n)↓, and 0 otherwise.
- (i) is immediate. (ii) holds because prog_j(s) → ∞ when j ∈ Tot.
- (iii): let t* be least with φ_j(t*)↑. Then prog_j ≤ t* forever, so for n ≥ t*, φ_{q(j)}(n) = d(n) if φ_n(n)↓ and is undefined otherwise. If a computable {0,1}-valued Y extended φ_{q(j)}, padding gives an index m ≥ t* of Y. Then φ_m(m) = Y(m) ∈ {0,1}, so φ_{q(j)}(m) = 1−Y(m) ≠ Y(m), a contradiction. ∎

*Proof of (a⟹b).*
- Let f verify REC, with T_N as in A1, so REC = ∪_N[T_N].
- Let R_j := {σ : ∀n<|σ| (φ_{q(j),|σ|}(n)↓ ⟹ σ(n) = φ_{q(j)}(n))}. This is uniformly computable and prefix-closed. By (i), [R_j] is exactly the set of total {0,1}-valued extensions of φ_{q(j)}.
- **Claim:** j ∈ Tot ⟺ ∃N ∀m ∃σ ∈ 2^m (σ ∈ R_j ∩ T_N).
  - (⟹) φ_{q(j)} is a computable path of R_j, so it lies in some [T_N].
  - (⟸) R_j ∩ T_N is a binary tree with nodes at every level. By König's lemma it has a path Y ∈ [R_j] ∩ REC. Y is a computable completion of φ_{q(j)}, so j ∈ Tot by (iii).
- The right-hand side is Σ⁰₂(A), and Tot is Π⁰₂. By relativized Post's theorem, Tot ≤_T A′, and 0″ ≤_T Tot. ∎

The argument uses only "REC ∈ Σ⁰₂(A)". No completion list is needed, so the PA hypothesis of C2.5 was superfluous.

---

**A3 [THEOREM-CANDIDATE] Relativization to a host oracle.** This corrects C2.9.
- For A ≥_T H: A verifies REC^H ⟺ H″ ≤_T A′.
- No A ≤_T H verifies REC^H.
- For arbitrary A, a necessary condition is H″ ≤_T (A⊕H)′.

*Proof.*
- (⟸) Relativized Martin: for A ≥_T H, A′ ≥_T H″ iff A computes a function dominating every H-computable function. Then run the clock with φ^H.
- (⟹) Lemma A relativizes uniformly, with the same computable q and with Tot^H, which is ≡_T H″. The trees R^H_j are H-computable, hence A-computable, so the Claim puts Tot^H in Σ⁰₂(A) ∩ Π⁰₂(H) ⊆ Δ⁰₂(A).
- Without A ≥_T H the same Claim gives Tot^H ∈ Σ⁰₂(A⊕H).
- For A ≤_T H, use the H-relativized D1.2 extension search. ∎

The PA restriction in C2.9(iii) is unnecessary.

---

**A4 [THEOREM-CANDIDATE] Worlds that fool an under-powered detector.** This generalizes C2.5(b). LOW; priority UNVERIFIED.

Let A be non-high and f a complete A-observer. Then FA(f) contains a stream Y such that:
- (i) Y is not computable;
- (ii) Y(n) ≠ φ_n(n) for every sufficiently large n with φ_n(n)↓, so Y has PA degree;
- (iii) (A⊕Y)′ ≡_T A′;
- (iv) if A is PA, Y can be chosen A-computable.

*Proof.*
- J_f := {j : ∃N ∀m ∃σ ∈ 2^m ∩ R_j ∩ T_N} is Σ⁰₂(A) and contains Tot. If J_f = Tot, then Tot ∈ Δ⁰₂(A) and A would be high; so pick j ∈ J_f \ Tot with a witness N.
- R_j ∩ T_N is infinite, so [R_j ∩ T_N] is a non-empty Π⁰₁(A) class. Every member is accepted by f and is non-computable, by Lemma A(iii).
- For n ≥ t* with φ_n(n)↓, Y(n) = d(n) ≠ φ_n(n). Fixing the finitely many values below t* gives a {0,1}-valued DNR function computable from Y, so Y has PA degree (Jockusch–Soare 1972). This proves (i) and (ii).
- The relativized low basis theorem gives (iii).
- For (iv), take a completion list Z ≤_T A. G_f := {e : Z_e ∈ Acc(f)} is Σ⁰₂(A) and contains q(Tot), so q⁻¹(G_f) ≠ Tot. For j ∈ q⁻¹(G_f) \ Tot, set Y := Z_{q(j)}, which lies in [R_j] by Lemma A(i). ∎

---

**A5 [THEOREM-CANDIDATE] Order structure.** This corrects C2.3.
- Ver(REC) is the upward-closed, λ-null class of high degrees.
- It has no least element: Cooper 1974 gives a minimal pair of high c.e. degrees, and 0 ∉ Ver.
- It does have minimal elements: any high minimal degree. Only 0 lies below a minimal degree. High minimal degrees exist because every degree ≥ 0′ is the jump of a minimal degree (Cooper 1973; bibliographic details UNVERIFIED).
- Nullness: A7 (L2 ⊆ L1⁺), or the standard nullness of the high sets.

So Cycle 0's open problem 2 asked for a "least sufficient degree" that does not exist.

---

**A6 [THEOREM-CANDIDATE] One-sided detection levels.** This corrects and completes C2.8. Parts (i) and (ii) were partly known per Codex's critique (weak meager engulfing; BBNN's PA construction); the framing as detection levels is new; priority UNVERIFIED.

For every oracle A:
- **(i)** L1 ⟺ A is high or DNR. Otherwise A is at L0, and then every complete A-observer has FA comeager and of positive measure.
- **(ii)** L1⁺ ⟺ REC ⊆ some λ-null Σ⁰₂(A) class. Call such A *null-engulfing*; Codex identifies this with BBNN's "weakly Kurtz engulfing", which I could not check. Every PA degree is L1⁺, and L1⁺ ⊆ L1.
- **(iii)** L2 ⟺ high, by A2.
- **(iv)** high ⊊ L1⁺ ⊊ L1.

*Cited theorem F4 (read second-hand through BBNN; theorem numbers UNVERIFIED).* The following are equivalent:
- A is weakly meager engulfing, i.e. REC lies in a union of uniformly A-computable trees whose path sets are nowhere dense;
- A computes a function eventually different from every computable function (Rupprecht; BBNN Thm 4.2);
- A is high or DNR (Kjos-Hanssen–Merkle–Stephan 2011, Thm 5.1).

*Cantor/Baire transfer.* This corrects the exploration, which handled only one direction cleanly. Let ψ(g) := 0^{g(0)}10^{g(1)}1⋯. It is a computable homeomorphism of ℕ^ℕ onto the dense G_δ of streams with infinitely many 1s.
- **Cantor ⟹ Baire.** Preimages of nowhere dense Π⁰₁(A) classes are nowhere dense Π⁰₁(A) classes, because the image of ψ is dense. ψ maps computable functions to computable streams.
- **Baire ⟹ Cantor.** For an A-computable tree S, let T_S := {σ : the complete blocks of σ form a node of S}. T_S is an A-computable tree with [T_S] ⊆ ψ[S] ∪ Fin, where Fin is the set of eventually-zero streams.
  - [T_S] is nowhere dense: a cylinder inside it would put an open subset of ℕ^ℕ inside [S].
  - REC ⊆ ψ(computable functions) ∪ Fin, and Fin = ∪_m{x : x(n) = 0 for all n ≥ m} is a uniform union of nowhere dense Π⁰₁ classes.

*Proof of (i).*
- (⟸) By F4 plus the transfer, REC ⊆ E = ∪[T_N] with nowhere dense pieces. The A1 observer for E is complete, with FA ⊆ E meager.
- (⟹) If FA(f) is meager, so is Acc(f). Each closed piece of Acc(f) is then nowhere dense, by Baire, so A is weakly meager engulfing; apply F4.
- **L0 otherwise.** Let A be neither high nor DNR, f complete, and σ any string.
  - The shift π_σ : [σ] → 2^ℕ is a computable homeomorphism mapping REC∩[σ] onto REC.
  - So ∪_N π_σ([T_N]∩[σ]) is a Σ⁰₂(A) class containing REC. Some piece is not nowhere dense; being closed, it contains a cylinder. Hence [τ] ⊆ [T_N] for some τ ⊇ σ, i.e. f accepts every x ∈ [τ] at every n ≥ N.
  - The union O of such cylinders is dense open and O ⊆ Acc(f). So FA ⊇ O \ REC is comeager, and λ(FA) ≥ λ(O) > 0.
  - The two cases exclude each other, since a meager set contains no dense open set.

*Proof of (ii).*
- (⟹) Acc(f) = FA ∪ REC is a null Σ⁰₂(A) class.
- (⟸) Use the A1 observer.
- Null closed sets have empty interior, which gives L1⁺ ⊆ L1.
- **PA ⟹ L1⁺.** Let Z ≤_T A be a completion list: Z_e(n) = φ_e(n) whenever φ_e(n)↓ ∈ {0,1}. Put f_Z(σ) := 1 iff σ ⊑ Z_i for some i ≤ |σ|.
  - f_Z is complete: Z_e = φ_e for total e, so φ_e is accepted at every n ≥ e.
  - Acc(f_Z) = ∪_N{x : ∀n≥N ∃i≤n, x|n ⊑ Z_i}, a union of closed nowhere dense sets.
  - Acc(f_Z) is null by Borel–Cantelli, since Σ_n (n+1)2^{−n} < ∞.

*Proof of (iv).*
- Non-high PA degrees are L1⁺ but not L2. Low PA degrees exist by the low basis theorem.
- Almost every A is ML-random, hence DNR (Kučera 1985), hence L1, but not L1⁺ (A7).

---

**A7 [THEOREM-CANDIDATE] Almost no oracle reaches L1⁺.** This is Codex's strengthening of C2.7, verified here; priority UNVERIFIED.

λ{A : some complete A-observer has λ(FA) = 0} = 0. Consequently, for almost every A:
- A is L1;
- every complete A-observer has λ(FA) > 0;
- yet inf λ(FA) = 0 over complete A-observers, since the computable observers of D1.3 achieve λ(FA) ≤ η.

*Proof.*
- Fix a Turing functional Φ. Let W := {B : Φ^B is total and complete with λ(Acc(Φ^B)) = 0}. W is arithmetical, hence Borel; note that λ(FA) = λ(Acc) because REC is null.
- Suppose λ(W) > 0. Lebesgue density gives a string α with λ(W∩[α]) > λ[α]/2 =: c.
- For a stream x put P_M(x) := {B ∈ [α] : ∀n≥M, ¬(Φ^B(x|n)↓ = 0)}. For B ∈ W: B ∈ ∪_M P_M(x) ⟺ x ∈ Acc(Φ^B).
- Let R := {x : λ(∪_M P_M(x)) > c}.
  - **REC ⊆ R:** for x ∈ REC, W∩[α] ⊆ ∪_M P_M(x).
  - **R is lightface Σ⁰₂.** Let P_{M,s}(σ) be the clopen stage-s approximation (n ∈ [M, min(s,|σ|)], s steps). It decreases in s with intersection P_M(x), and its measure is a dyadic rational computable from (M, s, x|s). So x ∈ R ⟺ ∃M ∃ rational r > c ∀s, λ(P_{M,s}(x|s)) ≥ r. Codex correctly noted that P_M(x) is Π⁰₁(x), not lightface; R is still Σ⁰₂.
  - **R is null.** By Tonelli on [α]×2^ℕ, each B ∈ W has a null x-section, so for almost every x the set {B ∈ W∩[α] : x ∈ Acc(Φ^B)} is null. Then λ(∪_M P_M(x)) ≤ λ([α]\W) < c.
- The computable cell observer of R is complete, so by D1.2 R contains a dense open set, which has positive measure. This contradicts nullness. Hence λ(W) = 0; take the union over all Φ. ∎

---

**A8 [THEOREM-CANDIDATE] Non-high c.e. oracles are at L0 (direct proof).** LOW: this also follows from A6(i) and Arslanov's criterion that c.e. DNR sets are complete. The case A = ∅ is D1.2, the formalization target.

*Proof.* Let A be a c.e. set (enumeration A_s) that is not high, and f = Φ^A complete. Let W := f⁻¹(0).
- Suppose some σ₀ is such that every σ ⊇ σ₀ has a proper extension in W. Let D(σ) be the length-lex first such extension.
- Define the A-computable functions:
  - L(n) := max{|D(σ)| : σ ⊇ σ₀, |σ| ≤ n};
  - T(n), U(n) := the maximal running time and oracle use of Φ^A on strings of length ≤ L(n);
  - M(n) := the least s with A_s|U(n) = A|U(n);
  - F := the running maximum of max(n+1, L, T, M).
- For computable g, let σ_{k+1} be the length-lex first τ ⊋ σ_k with |τ| ≤ g(k) and Φ^{A_{g(k)}}_{g(k)}(τ)↓ = 0, or σ_k0 if there is none. The stream x_g = ∪σ_k is computable.
- **Case g(k) ≥ F(|σ_k|).** All stage computations on strings of length ≤ L(|σ_k|) are finished and use a correct oracle prefix. So σ_{k+1} = D(σ_k) ∈ W and |σ_{k+1}| ≤ F(|σ_k|).
- **Case g(k) < F(|σ_k|).** |σ_{k+1}| ≤ max(g(k), |σ_k|+1) ≤ F(|σ_k|). This is the case split Codex asked to make explicit.
- So G(k) := F(F^{(k)}(|σ₀|)) ≥ F(|σ_k|). G is A-computable and does not depend on g.
- Since A is not high, Martin's theorem gives a computable g with g(k) > G(k) infinitely often. Then x_g has infinitely many prefixes in W, contradicting completeness.
- Hence below every σ₀ there is σ with no proper extension in W, i.e. [σ] ⊆ Acc(f). ∎

---

**A9 [PHYSICAL-HYPOTHESIS] P14 (observer power) and the reading of A2–A8.**

*P14 (proposed for `/research/HYPOTHESES.md`).* The verdict at time n is f(x|n), with f computable relative to a fixed oracle A that does not depend on the world x. A = ∅ is "physical Church–Turing for observers". P14 is distinct from P13.

*Reading.* This assumes P1–P5, P14 and the premise "simulated ⟺ x ∈ REC". Codex's critique shows that premise is not ontology: a fundamental world may emit a computable stream, and a stochastic simulator emits a non-computable one almost surely.
1. **Certification = learning.** Certifying in the limit that one is simulated is equivalent to learning the simulator's program in the limit. Both need the power to dominate every computable running time.
2. **Bounded hosts are easy.** For a fixed computable per-bit time bound T, or a uniformly computable family of bounds (e.g. all polynomials), the host stream class ∪_e{x : ∀i φ_{e,T(i)}(i)↓ = x(i)} is lightface Σ⁰₂. So a computable observer verifies it in the limit (A1 with A = ∅; identification by enumeration, Gold 1967; folklore, *synthesis-only remark*). Refuting membership stays impossible for every observer (T0.6). The highness barrier is a barrier about unbounded host running time.
3. **Low-power detectors over-accept.** For computable, non-high c.e., and generally neither-high-nor-DNR observers, any detector that eventually recognises every simulated world also accepts a comeager set of non-simulable worlds of positive measure.
4. **Almost every oracle** gives detectors with meager but non-null false acceptance. PA oracles can make it null; only high oracles make it empty.
5. **The fooling worlds are structured.** Non-high detectors are fooled by worlds of PA degree that diagonalize against all programs (A4).
6. **Embedding caveat.** If the observer's oracle is a resource of an H-simulated world and the host's representation allows effective extraction (Codex's point), the oracle is H-computable. A3 then forbids exact certification of REC^H (OP5).
7. **What the measure statements mean.** They concern fair-coin measure on oracle codes, not a physical distribution over observers. Verification never yields a stabilization time or a finite certificate (T0.3, T0.4).

### Part B — Sequential CHSH with separate setting generators
Source: Codex's exploration, deflated by Claude's critique (`/counterexamples/C0002-claude-on-codex.md`).

**Model.** Round t has:
- a full history H_t, which includes past hidden states, and a finite hidden variable Λ_t;
- settings Z_t = (X_t, Y_t) ~ r_t(·|H_t,Λ_t) = r^A(·|H_t,Λ_t) ⊗ r^B(·|H_t,Λ_t), with Q(Z_t = z | H_t) = 1/4;
- local outputs A_t(H_t,Λ_t,X_t) and B_t(H_t,Λ_t,Y_t).

Define:
- W_t := 1{A_t⊕B_t = X_tY_t} and S_n := Σ_t W_t;
- K_n := Σ_t E D(r_t(·|H_t,Λ_t)‖u₄), in bits; this equals Σ_t I(Λ_t;Z_t|H_t);
- Γ := {(1−uv, 2−h₂(u)−h₂(v)) : u,v ∈ [0,½]}; g(q) := min{c : (q,c) ∈ conv Γ} on [¾,1]; and f(v) := g(max{v,¾});
- R_w := the isotropic law with P(a,b|x,y) = w/2 if a⊕b = xy and (1−w)/2 otherwise; w_Q := (2+√2)/4.

**B1 [THEOREM-CANDIDATE] One-round causal cost and exact isotropic attainment.** KNOWN core: Hall–Branciard 2020, PRA 102, 052228, §III, with g(q) = I_C(8q−4) in their notation. Attainment and the bound in (d) are elementary additions.
- **(a)** g is convex, continuous and nondecreasing, with g(¾) = 0 and g(1) = 1.
- **(b)** Every one-round model with win probability v costs at least f(v). Uniform settings are not needed for this bound.
- **(c)** R_q is attainable at cost exactly g(q) with at most 16 hidden states.
- **(d)** g(q) ≥ d(q‖¾) + β(q−¾)², with β = 8/(81 ln 2). This is valid but loose: at w_Q it certifies ≈0.0015 of the ≈0.0339-bit causal surcharge.
- **(e)** g(w_Q) = 2−2h₂(sin(π/8)) ≈ 0.0802, versus the unrestricted d(w_Q‖¾) ≈ 0.0463.
- **(f)** Exactly reproducing R_w^{⊗n} costs n·g(w).

*Proof.*
- **Per-state cap.** Fix a hidden state with smaller setting-bit probabilities u, v ≤ ½. The least likely setting pair has mass uv. A local deterministic strategy loses somewhere (`SimLab.Cycle0001.chsh_no_perfect_local`), so it wins with probability ≤ 1−uv. Losing only at that pair attains this, at cost 2−h₂(u)−h₂(v).
- **(b)** Averaging over states yields a point of conv Γ with first coordinate ≥ max(v, ¾); monotonicity of g finishes.
- **(c)** Draw a uniform losing label L. Bias X toward L_x with probability u and Y toward L_y with probability v, independently. Play the strategy that loses only at L, then flip both outputs with a shared fair bit.
  - Settings are then uniform and independent, every pair loses with probability uv, and the observed law is R_{1−uv}.
  - Mixtures realize R_q at cost g(q). A lower-boundary point of a planar hull needs at most 2 points of Γ, giving 2·4·2 = 16 states; Codex's 24 was slack.
- **(d)** This is Codex's determinant argument, re-checked in the critique.
  - Product form ⟺ r(00)r(11) = r(01)r(10). Relabel so the least likely cell is 00, with mass t = 1−q, and write the other masses as q·w_i.
  - Product form then forces ‖w−u₃‖₁ ≥ 4(q−¾)/(9q).
  - The chain rule D(r‖u₄) = d(q‖¾) + q·D(w‖u₃) plus Pinsker's inequality give the bound. It survives mixing because the right side is convex.
- **(e)** Tangent argument from the critique. The minimal unmixed cost c* is nondecreasing, and equals the analytic equal-bias branch I₁ up to q₀ ≈ 0.9525 (Hall–Branciard). The tangent to I₁ at w_Q reaches only ≈0.344 at q = 1, which is below I₁(q₀) ≈ 0.488 ≤ c*(q) for q ≥ q₀. So the tangent minorizes c*, and g(w_Q) = I₁(w_Q) without Hall–Branciard's numerical convexity check.
- **(f)** Jensen over histories and rounds; i.i.d. repetition of (c) attains it. ∎

**B2 [THEOREM-CANDIDATE] Finite-horizon optimum.** FOLKLORE: the Lagrangian treatment of a constrained MDP (Altman 1999).

Let C_{n,k}(α) := inf{K_n : Q(S_n ≥ k) ≥ α}, and define the value recursion
- V^η_0(s) := −η·1{s≥k};
- V^η_{m+1}(s) := min_{q∈[¾,1]} [g(q) + (1−q)V^η_m(s) + q·V^η_m(s+1)].

Then:
- C_{n,k}(α) = sup_{η≥0} [ηα + V^η_n(0)], attained by a count-dependent policy.
- For α > s_{n,k} := Pr{Bin(n,¾) ≥ k}: C_{n,k}(α) ≥ d(α‖s_{n,k}) + (β/n)(α−s_{n,k})².

*Proof (corrected).*
1. **Markovization.** Put q_{t,s} := Q(W_t = 1 | S_{t−1} = s). Jensen over full histories with the same count gives E c_t ≥ Σ_s Q(S_{t−1} = s)·f(q_{t,s}). The canonical policy that plays B1(c) at q_{t,s} has the same one-step count transitions, hence the same law of S_n, at no greater cost.
2. **Raising controls.** Replacing q by max(q, ¾) is free, because f = 0 on [0, ¾]. It also raises S_n pathwise under a shared-uniform coupling, by a skip-free argument: equal counts move together or the raised chain gains, and a chain that is ahead stays weakly ahead. This closes the gap in Codex's flow program, which imposed z ≥ ¾m without justification.
3. **Duality.** The flow program is compact and convex (it is the perspective of g). Slater's condition holds for α < 1, since q ≡ 1 is strictly feasible; α = 1 follows by closedness, though the multiplier can be infinite. Example: at n = k = 1, (g(1)−g(q))/(1−q) ≥ h₂(2(1−q))/(1−q) → ∞.
4. **The second bound.** Chain rule, event data processing, the coupling W_t ≥ Z_t and Cauchy–Schwarz (Codex's argument).

This second bound is asymptotically very weak: B4 shows the true surcharge is Θ(n). ∎

**B3 [THEOREM-CANDIDATE] Minimax testing under an averaged budget.** FOLKLORE: Cycle 1 Result 3 with d(·‖¾) replaced by g. The lower bound is Huber contamination.

Let H_n(B) be the set of transcript laws realizable with K_n ≤ B. For 0 < 2ε < w−¾:

  min{1, B/(n·g(w))} ≤ ρ_n(B;w) ≤ min{1, B/(n·g(w−2ε)) + 2e^{−2nε²}}.

Consequences:
- ρ_n(B_n) → 0 ⟺ B_n = o(n).
- If B_n/n → κ, then ρ_n → min(1, κ/g(w)).
- If B ≥ n·g(w), then ρ_n = 1.
- **Evidence cap.** R_w^{⊗n}/Q_θ ≤ 1/θ on every transcript. So no data give more than log₂(n·g(w)/B) bits of evidence against H_n(B).

*Proof.*
- **Lower bound.** Q_θ := θR_w^{⊗n} + (1−θ)R_{3/4}^{⊗n} with θ = min{1, B/(n·g(w))} lies in H_n(B), via a hidden initial flag. Every test then has total error ≥ θ.
- **Upper bound.** For 0 < δ < q−¾: Q(S_n ≥ nq) ≤ B/(n·g(q−δ)) + e^{−2nδ²}. This follows from Jensen on each path, Markov's inequality on Σ_t c_t, and Azuma–Hoeffding on Σ_t(W_t − v_t). Then use the threshold test at n(w−ε). ∎

**B4 [THEOREM-CANDIDATE] The causal surcharge grows linearly.** Source: Claude's critique, S1. FOLKLORE.

For q ∈ (¾, 1), α ∈ (0, 1) and k_n = ⌈qn⌉:
- C_{n,k_n}(α) = αn·g(q) + O(n^{3/4});
- the unrestricted cost is αn·d(q‖¾) + O(log n).

At w_Q the ratio of the two rates is ≈1.73.

*Proof.*
- **Lower bound.** The tail estimate of B3 with δ = n^{−1/4}, plus Lipschitz continuity of g on [¾, q].
- **Upper bound.** A lottery: with probability α/(1−e^{−2√n}), run the i.i.d. host at q + n^{−1/4}; otherwise play at zero cost.
- **Unrestricted rate.** log₂(1/s_n) = n·d(q‖¾) + O(log n). ∎

**B5 [THEOREM-CANDIDATE] The budget semantics decides detectability.** Source: Claude's critique, S2. FOLKLORE.

Let c_t(H_t) be the conditional expected setting cost, and w_κ := max{q : g(q) ≤ κ}.
- **(a) Averaged budget B_n.** B3 applies: if B_n/n → κ, then ρ_n → min{1, κ/g(w)}.
- **(b) Pathwise budget, Σ_{t≤n} c_t ≤ κn almost surely.**
  - If κ < g(w): ρ_n ≤ 2e^{−n(w−w_κ)²/2}.
  - If κ ≥ g(w): ρ_n = 1.
  - At w_Q the threshold is κ* = g(w_Q) ≈ 0.0802 bits per round, versus 0.0463 with joint setting kernels.
- **(c) A single infinite host with E Σ_{t≥1} c_t ≤ B < ∞.** The threshold test errs only finitely often, almost surely, under both hypotheses.

*Proof.*
- **(b)** Jensen on every path gives Σ_t v_t ≤ n·w_κ. Azuma–Hoeffding bounds the host's tail; Hoeffding bounds the alternative's. Put the threshold at the midpoint between w_κ and w.
- **(c)** Q(φ_n = 1) ≤ Q(C_∞ ≥ n·g(w−2ε)) + e^{−2nε²}. This is summable, because Σ_n Pr(X ≥ na) ≤ E X / a. Apply Borel–Cantelli. ∎

**B6 [PHYSICAL-HYPOTHESIS] Premises of any Bell reading of B1–B5.**
- P9: local responses.
- P10: faithful records with no postselection.
- P12: the specified alternative law.
- **P11-type, now split by semantics:** averaged, pathwise, or per-history. H1 from the critique: an averaged budget has no clear meaning for a single universe, and it alone permits the lottery host.
- **P11-prod, the architecture premise** (H2 from the critique): Λ-conditional product settings require two private, mutually independent random sources inside the host. A shared PRNG state is a common cause, so it must be included in Λ, and then K_n = 2n. The gap between 0.0802 and 0.0463 bits measures this architectural assumption, not "simulation".

### Status summary and sources

| ID | Exploration ID | Status | Originality |
|---|---|---|---|
| A1 | C2.1 | THEOREM-CANDIDATE | KNOWN |
| A2 | C2.2, C2.4, C2.5(a,c), C2.6(i), C2.10 | THEOREM-CANDIDATE | KNOWN (BMSZ 2021; Adleman–Blum 1991; Jockusch 1972) |
| A3 | C2.9 | THEOREM-CANDIDATE | relativization of A2 |
| A4 | C2.5(b) | THEOREM-CANDIDATE | LOW; priority UNVERIFIED |
| A5 | C2.3 | THEOREM-CANDIDATE | KNOWN corollaries |
| A6 | C2.8 | THEOREM-CANDIDATE (relies on cited F4) | mostly KNOWN; framing new |
| A7 | C2.7 + Codex | THEOREM-CANDIDATE | priority UNVERIFIED |
| A8 | C2.6(ii) | THEOREM-CANDIDATE | LOW |
| A9 | C2.11 | PHYSICAL-HYPOTHESIS | — |
| B1–B5 | Codex Claims 1–3; Claude S1–S2 | THEOREM-CANDIDATE | KNOWN / FOLKLORE |
| B6 | Codex Claim 4 + H1, H2 | PHYSICAL-HYPOTHESIS | — |

Citations used here, beyond those already verified in Cycle 1:
- **Second-hand (reported by Codex, not consulted in this session):** Bazhenov–Monin–San Mauro–Zamora, Oberwolfach Preprint OWP-2021-06, DOI 10.14760/OWP-2021-06; the content of Jockusch 1972, Lemma 2.
- **Verified in the exploration phase:** Jockusch 1972, Canad. J. Math. 24, 1092–1099; Adleman–Blum 1991, JSL 56, 891–900; BBNN, arXiv:1404.2839; Kjos-Hanssen–Stephan–Terwijn 2017, APAL 168(4); Kjos-Hanssen–Merkle–Stephan 2011, Trans. AMS 363.
- **Standard:** Martin 1966; Jockusch–Soare 1972, Trans. AMS 173; Kučera 1985, LNM 1141; Cooper 1974, JSL 39; Gold 1967, Information and Control 10; Altman 1999; Huber 1965, Ann. Math. Statist. 36; Hall–Branciard 2020, PRA 102, 052228.
- **Details UNVERIFIED:** Cooper 1973 (jump of minimal degrees); Arslanov 1981; Stephan 2006.

## Refuted or abandoned

| Item | Fate | Reason |
|---|---|---|
| C2.10 as an open conjecture; "settling it would be a non-trivial result in degree theory" | **Resolved: true and known** | A ten-line compactness argument plus Jockusch's Lemma 2 (A2); BMSZ 2021, Lemma 3.28 |
| The residual class 𝒩 of hypothetical non-high verifiers (DNR, non-PA, non-c.e.) | **Empty** | A2 |
| C2.4 "Ver ⊆ high ∪ DNR" as the best necessity result | **Superseded** | A2 |
| MEDIUM originality of C2.5; novelty of Lemma A | **Withdrawn** | Lemma A is Jockusch 1972, Lemma 2; C2.5(a) is a special case of A2 |
| The PA hypothesis in C2.5(a) and C2.9(iii) | **Unnecessary** | A2's proof needs no completion list |
| C2.7 as an independent result | **Downgraded** | Its first claim follows from A2 plus nullness of the high sets; its method survives in A7 |
| "P_M(x) is a Π⁰₁ class" (C2.7) | **Imprecise, harmless** | It is Π⁰₁(x); R is still Σ⁰₂ |
| C2.11: "exact detection fails for PA provably" | **False as stated** | 0′ is PA and high, and A2 gives it a verifier; correct to "non-high PA" |
| Cycle 0 open problem 2: "least sufficient Turing degree" | **Ill-posed** | There is no least verifying degree; minimal ones exist (A5) |
| C2.8 table entry "ML-random non-high: null FA open" | **Resolved for almost every oracle** | Null FA is impossible (A7); still open for specific oracles (OP1) |
| Lean plan L3 (`hZ : ∀ c, BoolExt (Z c) c`) | **Refuted as a specification** | A code computing the constant 2 makes `hZ` unsatisfiable for every oracle, so any theorem under it is vacuous. Lesson: check satisfiability of every hypothesis of a formal spec, not only its plausibility. |
| Novelty of Codex's Claim 1 | **KNOWN** | Hall–Branciard 2020 §III: same causal model, cost and optimum |
| "Separate generators ⟹ a positive linear expected budget prevents consistent discrimination" | **Misattributed** | This is a property of averaged budgets (H1), already present in the unrestricted model (Cycle 1 Result 3). Pathwise budgets give exponential detection (B5) |
| Codex's bound d(α‖s) + (β/n)(α−s)² as evidence of an obstruction | **Valid but asymptotically vacuous** | It certifies only β/n, while the true surcharge is Θ(n) (B4) |
| "24 hidden states suffice" | **Slack** | 16 suffice |
| Flow-program constraint z ≥ ¾m | **Gap, repaired** | B2 step 2 |
| The "all tests" lower bound of Claim 3 as substantive content | **Trivial** | Huber contamination, or Le Cam's mixture method |
| Codex's first Lean target (budget-tail estimate) | **Deprioritized** | All Bell content sits in the hypothesis c_t ≥ f(v_t). Mathlib has no conditional Hoeffding bound for predictable intervals |
| Process | **Failure recorded** | Third consecutive cycle in which both main claims were known. The pre-commit searches missed Jockusch's Lemma 2 / BMSZ and the exact model of Hall–Branciard §III |

## Formalization target

**Statement (registry D1.2, with C0.1 as corollary; the A = ∅ case of A2's necessity, of A6(i)'s L0 and of A8).**

Let f be a total computable observer that eventually accepts every Turing-computable stream. Then f eventually accepts every stream of some dense open subset of Cantor space. Consequently no computable observer verifies `Simulable` in the limit.

*Informal proof.* Fix a string σ and suppose every extension σ ++ τ has a proper extension σ ++ τ ++ ρ (ρ ≠ []) with f(σ ++ τ ++ ρ) = false.
- Because f is computable, searching for the first such ρ, in a computable enumeration of nonempty strings, is a total computable function of τ.
- Iterating from τ₀ = [] gives computable τ₀ ⊏ τ₁ ⊏ ⋯. The stream x extending every σ ++ τ_k is computable, so x ∈ `Simulable`.
- But f(x | |σ ++ τ_{k+1}|) = false for every k, contradicting completeness.
- So some τ has f(σ ++ τ ++ ρ) = true for all nonempty ρ: f accepts every stream of [σ ++ τ] at every length greater than |σ ++ τ|.
- The union U of these cylinders is open, meets every cylinder (dense), and lies inside the acceptance set.
- C0.1: a verifier would give U ⊆ `Simulable`. But `Simulable` is countable, so its complement is dense and meets the nonempty open U. ∎

**File and imports.**
- File: `lean/SimLab/Cycles/C0002.lean`, namespace `SimLab.Cycle0002`.
- The first line must be `import SimLab.Computable` (it transitively imports Mathlib and the whole existing library).
- Do **not** write `import SimLab`. The gate appends `import SimLab.Cycles.C0002` to `lean/SimLab.lean`, so importing the root would create an import cycle and `lake build` would fail.
- Do not add `Primcodable` instances or modify existing files.

**Lean statements.** The proofs are to be supplied. The file must contain the target and the two required companions; the three optional items are short corollaries and sanity checks.

```lean
import SimLab.Computable

namespace SimLab.Cycle0002

open SimLab Filter Topology Set

/-- Combinatorial core (required). -/
theorem exists_accepting_cone (f : Observer) (hf : Computable f)
    (hcomplete : ∀ x ∈ Simulable, ∀ᶠ n in atTop, f (hist x n) = true)
    (σ : List Bool) :
    ∃ τ : List Bool, ∀ ρ : List Bool, ρ ≠ [] → f (σ ++ τ ++ ρ) = true

/-- **Target (registry D1.2).** -/
theorem computable_complete_accepts_dense_open (f : Observer) (hf : Computable f)
    (hcomplete : ∀ x ∈ Simulable, ∀ᶠ n in atTop, f (hist x n) = true) :
    ∃ U : Set Obs, IsOpen U ∧ Dense U ∧ ∀ x ∈ U, ∀ᶠ n in atTop, f (hist x n) = true

/-- **Required corollary (registry C0.1).** -/
theorem not_verifiesInLimit_simulable_of_computable (f : Observer) (hf : Computable f) :
    ¬ VerifiesInLimit f Simulable

/-- Optional: the false-acceptance set contains a dense Gδ set. -/
theorem falseAcceptance_contains_dense_Gδ (f : Observer) (hf : Computable f)
    (hcomplete : ∀ x ∈ Simulable, ∀ᶠ n in atTop, f (hist x n) = true) :
    ∃ G : Set Obs, IsGδ G ∧ Dense G ∧
      ∀ x ∈ G, x ∉ Simulable ∧ ∀ᶠ n in atTop, f (hist x n) = true

/-- Optional: the T0.8 verifier is necessarily non-computable. -/
theorem exists_verifier_not_computable :
    ∃ f : Observer, VerifiesInLimit f Simulable ∧ ¬ Computable f

/-- Optional non-vacuity: the hypotheses are jointly satisfiable. -/
theorem const_true_satisfies_hypotheses :
    Computable (fun _ : List Bool => true) ∧
      ∀ x ∈ Simulable, ∀ᶠ n in atTop, (fun _ : List Bool => true) (hist x n) = true

end SimLab.Cycle0002
```

**Proof plan.** Every Mathlib name below was checked in the pinned Mathlib (Lean v4.36.0).

1. **Candidates.**
   - Define `cand n := ((Encodable.decode n : Option (Bool × List Bool)).map (fun p => p.1 :: p.2)).getD [false]`.
   - Prove `cand n ≠ []`.
   - Prove every nonempty list equals `cand (Encodable.encode (b, ρ'))`, using `List.exists_cons_of_ne_nil` and `Encodable.encodek`.
   - Prove `Computable cand` from `Computable.option_getD`, `Computable.option_map`, `Computable.decode`, `Primrec.list_cons.to_comp`, `Computable.fst`, `Computable.snd` and `Computable.const`.
2. **`exists_accepting_cone`, by contradiction.**
   - After `push_neg`, convert the negation to `H : ∀ τ, ∃ n, f (σ ++ τ ++ cand n) = false`.
   - Define `idx τ := Nat.find (H τ)` and `step τ := τ ++ cand (idx τ)`.
   - Define `chain 0 := []` and `chain (k+1) := step (chain k)`.
   - Define the stream `x n := (σ ++ chain (n+1)).getD n false`.
3. **Computability.**
   - `idx`: apply `Partrec.rfind` to `fun τ n => !(f (σ ++ τ ++ cand n))`, a `Computable₂` turned into a `Partrec₂` by `Computable₂.partrec₂`. Then use `Partrec.of_eq_tot`, discharging membership with `Nat.mem_rfind`, `Nat.find_spec`, `Nat.find_min` and `Part.mem_some_iff`.
   - `chain`: `Computable.nat_rec` followed by `Computable.of_eq`.
   - `x`: `(Primrec.list_getD false).to_comp`, `Primrec.list_append.to_comp` and `Computable.succ`.
   - Hence `x ∈ Simulable`, because `Simulable = {x | Computable x}`.
4. **Chain combinatorics.**
   - `chain k <+: chain m` for `k ≤ m`, and `k ≤ (chain k).length`.
   - `hist x (σ ++ chain k).length = σ ++ chain k`, via `List.ext_getElem`, `List.getD_append` and `List.getD_eq_getElem`.
   - `f (σ ++ chain (k+1)) = false`, via `Nat.find_spec` and `List.append_assoc`.
   - Take N₀ from `(hcomplete x _).exists_forall_of_atTop` (or `eventually_atTop`) and evaluate at length `(σ ++ chain (N₀+1)).length ≥ N₀ + 1` for the contradiction.
5. **Target.**
   - Let `Good τ := ∀ ρ, ρ ≠ [] → f (τ ++ ρ) = true` and `U := ⋃ m, {x | Good (hist x m)}`.
   - Openness: `isOpen_iUnion` and `SimLab.isOpen_setOf_hist`.
   - Acceptance: for `m < n`, `hist x n = hist x m ++ (hist x n).drop m`, with a nonempty drop. Prove `(hist x n).take m = hist x m` for `m ≤ n` by `List.ext_getElem` and `List.getElem_take`, then use `List.take_append_drop`.
   - Density: `SimLab.dense_of_extends`, with witness `padZero (σ ++ τ)` (`SimLab.padZero_extends`) and `Extends x (σ ++ τ) → Extends x σ`.
6. **Corollaries.**
   - C0.1: `Dense.inter_open_nonempty` applied to `dense_compl_of_countable simulable_countable`, together with `Dense.nonempty`.
   - Dense Gδ: `IsOpen.isGδ`, `simulable_countable.isGδ_compl` and `Dense.inter_of_Gδ`.
   - Non-computable verifier: `turing_asymmetry.1`.
   - Non-vacuity: `Computable.const`.

Expected size is 170–230 lines. The axioms should be only `propext`, `Classical.choice` and `Quot.sound`.

**Informal-to-formal correspondence.**

| Lean | Meaning |
|---|---|
| `Obs`, `hist x n`, `Observer` (`SimLab.Basic`) | Worlds 2^ℕ; the first n observations; total deterministic observers on finite histories (P1, P5) |
| `Simulable = {x \| Computable x}` (`SimLab.Computable`) | "Simulated" = Turing-computable stream (premises P2–P3, not theorems) |
| `hf : Computable f` | The observer is a total computable map on histories, under Mathlib's standard `Primcodable (List Bool)` encoding: P14 with A = ∅ |
| `hcomplete` | Completeness only: f eventually accepts every computable world. No soundness is assumed |
| `IsOpen U ∧ Dense U` | The product topology on `ℕ → Bool` (Mathlib instances) |
| `∀ x ∈ U, ∀ᶠ n in atTop, …` | f eventually accepts every world in U (the formal content of "Level 0") |
| `exists_accepting_cone` | Below every history there is a cone on which f accepts at every longer history |
| `not_verifiesInLimit_simulable_of_computable` | C0.1 |
| `falseAcceptance_contains_dense_Gδ` | The false acceptances of a complete computable observer form a residual set |
| `exists_verifier_not_computable` | T0.8 needs non-computability; the hypothesis `hf` cannot be dropped |

**Why the target is non-trivial and correctly scoped.**
- It would be the first SimLab theorem in which an observer's computability is an essential hypothesis. T0.8's mind-change observer satisfies `hcomplete`, and its acceptance set (`Simulable`) contains no nonempty open set.
- It moves C0.1 and D1.2 from "PROVED (paper)" to Lean, as NEXT_TASKS item 9 requested, without assuming an effective enumeration of total programs.
- Its content is a diagonal construction producing a provably computable stream; it is not a restatement of T0.1–T0.11.
- Originality: none. It is a classical extension-search argument; the value is mechanization.

**Auditor checklist.**
- `hcomplete` quantifies over all of `Simulable`, with no enumeration or subclass.
- `Computable` is Mathlib's notion with default instances.
- No extra hypothesis such as decidability of `Simulable` or an index set appears.
- U is dense and open in the standard topology.
- Computability of the constructed stream is proved through Mathlib's combinators, not assumed.

**Not captured.**
- Oracles: A2, A3, A6, A7 and A8 for A ≠ ∅, together with Martin's theorem, Post's theorem, F4 and highness.
- Measure: that λ(FA) > 0 is not formalized, although dense open sets have positive measure.
- The lightface Σ⁰₂ characterization A1.
- Stochastic or interactive hosts, and non-passive observers.
- The speed of acceptance and any finite-time evidence.
- Whether physical observers are Turing-computable (P14) and whether simulated worlds are Turing-computable streams (P2–P3).
- Any statement about our Universe.

## Open problems

**OP1. Null-engulfing random oracles.**
- Question: is there an ML-random A with A ≱_T 0′ that reaches L1⁺?
- Background: by Stephan 2006 (details UNVERIFIED), an ML-random A is PA iff A ≥_T 0′. A negative answer would say that L1⁺ coincides with PA on random oracles.
- Known: PA ⟹ L1⁺, and λ(L1⁺) = 0 (A7).

**OP2. Effective version of A7.**
- The proof of A7 is non-effective: it applies Lebesgue density to an arithmetical class W_Φ.
- Question: find the weakest randomness notion R (weak 2-randomness, 2-randomness, density randomness, …) such that every R-random A fails L1⁺.

**OP3. Classify L1⁺.**
- Characterize the null-engulfing degrees.
- Reconcile them with BBNN's "weakly Kurtz engulfing" and with Kjos-Hanssen–Stephan–Terwijn 2017, Thms 8–9. Codex reports these give non-high, non-PA L1⁺ examples; this is UNVERIFIED.
- Test case: hyperimmune-free DNR degrees that are not PA. Computably traceable degrees are not DNR, hence L0.

**OP4. Observers not above the host oracle.**
- Question: characterize {A : A verifies REC^H} without assuming A ≥_T H.
- Necessary: H″ ≤_T (A⊕H)′ (A3).
- Test case H = 0′: does some A ≱_T 0′ verify the Δ⁰₂ streams? The unique path of an A-computable binary tree is A-computable, so 0′ would have to be a non-isolated point of some closed piece of the acceptance set.

**OP5. Embedded resources.**
- If the observer's oracle is part of its own observed stream, the model collapses to a computable observer of a joint stream, and the passive results apply.
- The non-trivial case is an *interactive* device whose answers the host produces H-computably from the queries.
- Question: define this two-world game precisely, and determine whether any query strategy verifies in the limit that the device is not H-computable.

**OP6. Stochastic hosts (proposed repair of the REC premise).** These facts are *synthesis-only sketches, not cross-audited; do not register before audit.*
- Let Proper := {x : x is ML-random for some computable probability measure}. A host with computable kernels, fresh randomness and almost-sure termination (as in D1.1) outputs an element of Proper almost surely.
- **Fact 1 (sketch).** Proper is a dense, meager F_σ set.
  - F_σ: it is a countable union of MLR_μ, and each MLR_μ is a union of complements of universal-test levels.
  - Each closed piece is nowhere dense. Otherwise every computable stream in some cylinder would be μ-random. Computable non-atoms of μ are not μ-random, so every computable stream in that cylinder would be an atom of μ. The atoms form a countable lightface Σ⁰₂ class, ∪_k{y : ∀n μ[y|n] ≥ 2^{−k}}, and after a shift this contradicts D1.2.
  - Hence non-Proper is a dense G_δ.
- **Fact 2.** No observer verifies non-Proper in the limit (the T0.6 argument), but 0″ verifies Proper (the index set of computable measures is Π⁰₂).
- **Fact 3.** By D1.2, no computable observer verifies Proper: its dense open acceptance region meets the comeager non-Proper set.
- **Questions.** Is Ver(Proper) the set of high degrees? What are the detection levels for Proper?
- **Interpretive point to audit.** A fundamental world whose outcomes are typical for a computable law (e.g. ideal quantum statistics) is itself in Proper. Under stochastic hosts, the separation therefore moves entirely to non-Proper worlds, which are never verifiable.

**OP7. Non-isotropic causal cost (H5).**
- For an observed law with uniform settings, compute min K_n over product-setting realizations.
- Question: is there a causal analogue of Cycle 1 Result 4, i.e. a KL distance to sequential local laws? The Grudka-type lifting produces non-product kernels, so it does not apply directly.

**OP8. Single-run budget semantics (H1).** Find a dependence constraint, defined on one realized run, that:
- (i) follows from an explicit host-architecture premise, such as a capacity-limited channel between the setting generators and Λ;
- (ii) excludes the lottery host;
- (iii) yields exponential discrimination below κ* ≈ 0.0802 bits per round.

Compare with the worst-case constraint of Pope–Kay 2013 and the Santha–Vazirani sources of Colbeck–Renner 2012.

**OP9. Lean pipeline.**
- After D1.2, formalize the sufficiency half of A2 in oracle-free form: if h dominates every computable function, then the clock-tree cell observer verifies `Simulable`. This uses `Nat.Partrec.Code.evaln`, `evaln_mono`, `evaln_complete` and `evaln_sound`, plus a computable running-time function obtained via `Partrec.rfind`.
- Then NEXT_TASKS item 4 (conditional binomial domination).

**OP10. Literature to settle (LIT).**
- Consult BMSZ 2021, Lemma 3.28 and Jockusch 1972, Lemma 2 directly.
- Check BBNN §5 and KST 2017 for the priority of A6(ii) and A7.
- Check Fortnow et al. 1994 (APAL 66) for oracle verification and refutation of REC.
