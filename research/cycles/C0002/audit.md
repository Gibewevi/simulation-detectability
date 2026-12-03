# Cycle 2 — audit by claude

## Fidelity

**Definitions used.** All are unchanged library definitions from earlier cycles:
- `Obs`, `hist`, `Observer` and `Extends` are in `/lean/SimLab/Basic.lean`.
- `Simulable := {x | Computable x}` is in `/lean/SimLab/Computable.lean`.
- `VerifiesInLimit f T := ∀ x, x ∈ T ↔ ∀ᶠ n in atTop, f (hist x n) = true` is in `/lean/SimLab/Detectability.lean`.
- `Computable` is Mathlib's notion: `Partrec`, i.e. `Nat.Partrec` through `encode`/`decode`. It uses the default `Primcodable.list`, `Primcodable.bool` and `Primcodable.nat` instances. No `instance` is declared anywhere under `/lean/SimLab/`.
- The topology is the product topology over discrete `Bool`, the one `isOpen_setOf_hist` and `dense_of_extends` use.

| Informal claim | Lean | Match |
|---|---|---|
| f is a total computable observer | `f : Observer` (total), `hf : Computable f` | exact |
| f eventually accepts every computable stream | `hcomplete : ∀ x ∈ Simulable, ∀ᶠ n in atTop, f (hist x n) = true` | exact: covers all computable streams, with no enumeration, subclass or soundness assumption |
| Below every σ there is a cone on which f accepts at every longer history | `exists_accepting_cone`: `∃ τ, ∀ ρ ≠ [], f (σ ++ τ ++ ρ) = true` | exact. `++` is left-associative, and extending means appending, which agrees with `hist` |
| f eventually accepts every stream of some dense open set | `∃ U, IsOpen U ∧ Dense U ∧ ∀ x ∈ U, ∀ᶠ n, …` | exact. U is the union of *all* accepting cylinders, the largest version of the paper's U |
| C0.1 | `¬ VerifiesInLimit f Simulable` for every computable f | exact |
| False acceptances form a residual set | `∃ G, IsGδ G ∧ Dense G ∧ ∀ x ∈ G, x ∉ Simulable ∧ (f eventually accepts x)` | exact, because Cantor space is a Baire space |
| The T0.8 verifier must be non-computable | `∃ f, VerifiesInLimit f Simulable ∧ ¬ Computable f` | existence form. The "every verifier" part is C0.1 itself |

All six statements match the specification in `/research/cycles/C0002/synthesis.md` word for word; only line breaks differ.

**The proof follows the paper step by step.**
- `cand` is a computable surjection onto the nonempty strings.
- `idx`, the least rejecting extension, is proved computable with `Partrec.rfind` and `Partrec.of_eq_tot`. The search terminates because of the contradiction hypothesis `H`, exactly as in the paper.
- `chain` is built with `Computable.nat_rec`.
- The diagonal stream `x` is proved computable (`hx`) from Mathlib combinators. It is not assumed.
- `hext` and `hbad` show that f rejects at every length |σ ++ chain (k+1)|. Completeness at N then gives the contradiction.

All five items of the auditor checklist hold.

**Gate.** I did not re-run `python scripts/check_lean.py`, because this session has no shell. Two things support the reported PASS:
- The built `C0002.olean` is present.
- `/lean/AuditAxioms.lean` checks every theorem in `SimLab.*` modules, private ones included, so `checked=84 bad=0` covers this file.

**Documentation defects (they do not affect the formal content):**
1. **The modelling gap leaves out P4.** The docstring cites "P1–P3, P5 and P14". But the impossibility depends on `Simulable` having no uniform computable bound on host running time, which is P4.
   - Take any computable time bound T. The class S_T := ∪_e {x : ∀i, φ_{e,T(i)}(i)↓ = x(i)} is a union of uniformly *decidable* trees.
   - So the A1 cell observer is a computable verifier of S_T, and its acceptance set is S_T, which is countable. The analogue of D1.2 therefore fails.
   - This is a paper argument: A1 is known, and the point is synthesis A9.2. P4 is the hypothesis that gives the theorem its force, so it must be cited.
2. **P14 is cited but not registered.** `/research/HYPOTHESES.md` lists only P1–P8.

## Hidden strength or vacuity of hypotheses

- **Satisfiable.** `const_true_satisfies_hypotheses` shows the hypotheses hold together, so the theorem is not vacuous.
- **Both hypotheses are needed.**
  - Without `hcomplete`: `fun _ => false` is computable and accepts nothing, while a dense U is nonempty, so the conclusion fails.
  - Without `hf`: the T0.8 mind-change observer is complete and accepts exactly `Simulable`. That set is countable, so it contains no nonempty open set.
  - For C0.1, Lean witnesses the second point through `exists_verifier_not_computable`.
- **No smuggling.** `hcomplete` constrains f only on a countable, meager set. The conclusion concerns a comeager set made up mostly of non-computable streams. Moving from the first set to the second is the content, and it uses `hf` through the computability of the diagonal stream.
- **Totality is not a hidden restriction for sequential observers.**
  - Suppose a partial observer stalls for good at its first divergence. If it is complete, it must halt on every history, since every σ is a prefix of the computable stream `padZero σ`. So it is total, and the theorem applies.
  - Observers that may withhold a single verdict forever while carrying on, with silence counted as rejection, are a different model. Rejection is then only co-c.e., so the extension search breaks down. Their status is not addressed here.
- **Where `hcomplete` gets its strength.** It demands completeness for *all* computable streams, including those produced by arbitrarily slow hosts. That is where P4 enters (defect 1).
- **Oracle-free only.** Suppose private random bits are modelled as an oracle A.
  - A6(i) together with Kučera 1985 places almost every A at level L1: some complete A-observer accepts only a meager set of false streams. So the dense-open over-acceptance does not survive private randomness. This is a paper result, and A6 relies on F4, which I read second-hand with UNVERIFIED theorem numbers.
  - The C0.1 conclusion does survive: almost every A is non-high, and A2 (paper) rules out non-high verifiers.
  - Neither result is formalized, and the file claims neither.
- **Weak non-vacuity witness.** For the constant-true observer, every stream is accepted, so U = univ works. The conclusion's informativeness is shown instead by C0.1 together with `exists_verifier_not_computable`.

## Triviality assessment

- **Not trivial.** The result neither follows from unfolding definitions nor restates T0.1–T0.11.
  - The core, `exists_accepting_cone`, is an effective diagonal construction. Its crux, that the constructed stream is computable, is derived through `rfind` and `nat_rec`.
  - It is the first SimLab theorem where an observer's computability is essential. No other module places a `Computable` constraint on observers.
- **The corollaries are short and presented honestly.**
  - C0.1 takes five lines from D1.2 plus T0.10's countability.
  - Residuality takes four lines via the Baire category theorem.
  - `exists_verifier_not_computable` takes two lines.
  - The non-vacuity theorem is trivial by design.
- **Originality: none, as the file says.**
  - A computable observer accepts exactly ∪_N[T_N], where T_N := {σ : f(σ|m) = true for N ≤ m ≤ |σ|} are uniformly computable trees.
  - D1.2 says that if this union contains every computable stream, the interiors of its pieces have dense union. That is the lightface effective Baire category argument; for effective category see Mehlhorn 1973 (UNVERIFIED).
  - It is the same diagonalization as the classical proof that the computable functions cannot be identified in the limit (Gold 1967).
  - The value lies in the mechanization, and in the repository's first Lean-checked link between an observer's computational power and detectability.
- **Reading at model level.**
  - An observer obeying the Church–Turing thesis (P14 with A = ∅) cannot verify in the limit that its stream is Turing-computable.
  - Any complete detector such an observer runs also accepts a residual set of non-computable streams.
  - The result says nothing about time-bounded hosts, where the opposite holds on paper, and nothing about our Universe.

## Required changes (if any)

None to the Lean statements or proofs. Before the results are promoted in the registry, these documentation changes are needed. They do not change the formal content, and the file must still compile afterwards.
1. Add P4 to the modelling-gap sentence of `/lean/SimLab/Cycles/C0002.lean` and to the registry entries. Suggested wording: "`Simulable` places no uniform computable bound on host running time (P4); for any fixed computable bound the host class is lightface Σ⁰₂ and has a computable verifier (A1), so this impossibility is specific to unbounded hosts." Also add C0.1 and D1.2 to P4's "Used by" column in `/research/HYPOTHESES.md`.
2. Register P14 in `/research/HYPOTHESES.md`, using the wording of synthesis A9, or drop the citation.
3. Update `/research/THEOREMS.md`:
   - C0.1 becomes PROVED (Lean), as `SimLab.Cycle0002.not_verifiesInLimit_simulable_of_computable`.
   - D1.2 becomes PROVED (Lean) for its topological statement only: `SimLab.Cycle0002.computable_complete_accepts_dense_open`, `exists_accepting_cone` and `falseAcceptance_contains_dense_Gδ`.
   - The clause that false acceptances have positive measure stays PROVED (paper).
4. The module docstring of `/lean/SimLab/LimitVerifier.lean` still lists computable verification as an open task. Point it to this result.

Optional:
- Prove in Lean that some complete computable observer does not accept every stream. One example rejects exactly on the Π⁰₁ class of {0,1}-valued diagonally non-recursive functions, built with `Nat.Partrec.Code.evaln`. This would be a sharper non-triviality witness than the constant-true observer.
- Formalize the version of D1.2 relative to a host oracle H (A3, last clause). Mathlib's `Mathlib/Computability/RecursiveIn.lean` defines `rfind` and `prec` only as constructors of `Nat.RecursiveIn`. It has no typed `comp`, `nat_rec` or `rfind` lemmas for `ComputableIn`, so that interface would have to be built first.

VERDICT: ACCEPT
